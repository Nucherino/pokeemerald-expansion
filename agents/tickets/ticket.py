"""The tickets, one small file each: those still to do in open/, those complete or rejected in archive/.

    python3 agents/tickets/ticket.py new TEAM "Title" [--seen N] [--owner] [--size hard] [--priority high] [--by WHO]
    python3 agents/tickets/ticket.py propose FILE          (files every proposal of one team's proposals file)
    python3 agents/tickets/ticket.py set ID FIELD VALUE    (any field but id, team, status, resume, owner_yes; under a
                                                            recorded yes not title or tests, and paths only lose entries)
    python3 agents/tickets/ticket.py yes ID DATE "WORDS"   (the owner's yes: its day and its words)
    python3 agents/tickets/ticket.py unyes ID --why TEXT [--by WHO]   (takes a yes back: of a proposed or approved ticket,
                                                            which is proposed afterwards; the Log keeps the yes)
    python3 agents/tickets/ticket.py move ID STATE [--by WHO] [--why TEXT] [--commit SHA]   (--commit: review, complete)
    python3 agents/tickets/ticket.py log ID "TEXT" [--by WHO]   (one line in the ticket's Log: a builder's or a reviewer's report)
                                     [--verdict accept|fix|reject|ready|not-ready --commit SHA]   (a reviewer's or QA's word)
    python3 agents/tickets/ticket.py section ID NAME "TEXT" [--by WHO]   (What, Expected outcome, Proposed change or
                                                            Accepted when of a ticket that is not yet approved;
                                                            refused under a recorded yes of the owner)
    python3 agents/tickets/ticket.py check [--base COMMIT]   (tickets against the rules, board and closed list; changes nothing)
    python3 agents/tickets/ticket.py board                 (check, then BOARD.md and CLOSED.md again)

README.md in this folder says what the fields and states mean, which moves are legal and what each one needs. A move
to complete asks for QA's verdict `ready` unless every path of the ticket is a document or a record. The QA seat
(`qa-release`, with or without a number) is never a ticket's builder or reviewer. This tool knows names, not agents:
it cannot prove that QA was a third agent, which the orchestrator's records do.

Only the orchestrator runs the words that write, and only in the main checkout: this tool gives out the numbers. It
refuses to write in a linked worktree and holds a lock while it writes. It cannot see a second clone of the
repository: there, the rule is what holds. A ticket is a file: whoever can write files can write into one without
this tool. `check` reads every ticket again and says what is not as the tool would have left it.

`set ID paths`, `propose` and `check` print a `warning:` line for a ticket whose paths cover a file that
tests/evidence_check.py holds to its bytes: a warning is no fault. Such a ticket moves to approved only with
needs_owner `yes`.
"""
import argparse
import ast
import datetime
import fcntl
import os
import re
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
TEAMS = {"balance": "BAL", "bugs": "BUG", "ui": "UI", "text": "TXT", "animation": "ANI", "sprites": "SPR", "story": "STY",
         "maps": "MAP", "docs": "DOC", "tools": "TLS", "release": "REL"}
# Who owns a ticket: the four teams, and the two specialists. LENS is where a ticket of one of the lenses goes
# when nobody says otherwise; `set ID owner_team TEAM` changes it.
OWNER_TEAMS = ["balance", "player-experience", "art", "engineering", "documentation", "qa"]
LENS = {"balance": "balance", "bugs": "engineering", "ui": "art", "text": "player-experience", "animation": "art",
        "sprites": "art", "story": "player-experience", "maps": "art", "docs": "documentation", "tools": "engineering",
        "release": "qa"}
ORDER = ["discovered", "analyzed", "proposed", "approved", "implementing", "testing", "review", "complete"]
HELD = ["blocked", "deferred"]  # set aside for now; `resume` says which state they go back to
CLOSED = ["complete", "rejected"]  # these live in archive/
STATES = ORDER + ["rejected"] + HELD
BOARD = ["review", "testing", "implementing", "approved", "proposed", "analyzed", "discovered", "blocked", "deferred",
         "complete", "rejected"]  # the board's order: what needs someone first
MOVES = {  # state: the states it may move to. A held ticket goes back to its `resume`; a closed one can be reopened.
    "discovered": ["analyzed", "rejected", *HELD],
    "analyzed": ["proposed", "rejected", *HELD],
    "proposed": ["approved", "rejected", *HELD],
    "approved": ["implementing", "rejected", *HELD],
    "implementing": ["testing", "approved", "rejected", *HELD],
    "testing": ["review", "implementing", *HELD],
    "review": ["complete", "implementing", "rejected", *HELD],
    "complete": ["discovered"],
    "rejected": ["discovered"],
    "blocked": ["rejected"],  # only where its `resume` state could be rejected
    "deferred": ["rejected"],
}
NEEDS_WHY = ["rejected", "complete", "discovered", *HELD]  # a move there says why
SIZES = ["small", "normal", "hard"]
PRIORITIES = ["blocker", "high", "normal", "low"]
FIELDS = ["id", "team", "owner_team", "title", "status", "resume", "priority", "needs_owner", "owner_yes", "size", "seen",
          "found_by", "evidence", "depends_on", "paths", "assignee", "reviewer", "tests", "tokens"]
SETTABLE = ["title", "owner_team", "priority", "needs_owner", "size", "seen", "found_by", "evidence", "depends_on", "paths",
            "assignee", "reviewer", "tests", "tokens"]
QUIET = ["tokens", "seen"]  # a change of these leaves no line in the Log
NONE = "-"  # nothing yet
UNKNOWN = "unknown"  # never recorded: only a ticket that was migrated from the old form may say so (migration.tsv)
SECTIONS = ["What", "Expected outcome", "Proposed change", "Accepted when", "Decided", "Log"]
PROPOSAL_KEYS = ["team", "owner_team", "priority", "size", "seen", "needs_owner", "evidence", "paths", "depends_on", "tests"]
PROPOSAL_SECTIONS = ["What", "Expected outcome", "Proposed change", "Accepted when"]
YES = r"(\d{4}-\d{2}-\d{2}): \S.*"
HEAD = re.compile(r"---\n(.*?\n)---\n", re.S)  # the header: from the first line to the next line that is only ---
FILE = r"[A-Z]+-[0-9]+-.*\.md"  # a ticket's file
NUMBER = r"[0-9]{1,15}"
WHO = r"[A-Za-z0-9][A-Za-z0-9 ._-]*"  # a builder's or a reviewer's name: nothing in it that could end the Log's quoting of it
# What `set ID assignee NAME` says after its Log line's day and `by`. `check` reads a builder from a line that is this and
# nothing more, and `log` refuses a text that is: a text that only quotes the words names nobody.
BUILDER = r"assignee set to '([^'\n]*)' \(it was '[^)\n]*'\)\."
# A reviewer's or QA's verdict is the Log line `log ID TEXT --verdict ... --commit SHA` writes: after its day and `by`,
# this and the text. It is read only as a whole line, and `log` refuses a free text that is one.
VERDICTS = ["accept", "fix", "reject", "ready", "not-ready"]
PASSING = ["accept", "ready"]  # the verdicts that let a move through
VERDICT = rf"verdict ({'|'.join(VERDICTS)}) for commit ([0-9a-f]{{40}}): [^\n]*"
QA = "qa-release"  # whose verdict also counts for a move to complete
QA_VERDICTS = ["ready", "not-ready"]  # QA's own words: `log` writes them under no other name
# The owner's choice of Dec 30, 2026 (TLS-172): a ticket that touches the game, a check or the push gate closes only with
# QA's `ready`; documents and records close on the reviewer's word. These are the documents and records, and nothing else.
DOCUMENT = ".md"  # a file whose name ends so
RECORDS = ("docs/", "agents/results/", "agents/tickets/proposals/")  # and anything under these folders
# Never one of them, whatever its ending and in whatever letter case: what is in a folder of this name steers the agents
# (the role, command and skill files: model, effort, permission mode) and is read by the settings check.
STEERING = ".claude"
# What `set ID paths ...` says after its Log line's day and `by`. A verdict logged before such a line was given for
# other paths: it counts only for the commit it names.
PATHS_SET = r"paths set to '[^\n]*' \(it was '[^\n]*'\)\."
# What `unyes` says after its Log line's day and `by`: the yes as the header had it, its day and its words, and why it
# was taken back. `log` refuses a text that is this.
UNYES = r"the owner's yes taken back(, approved to proposed)?: \"[^\n]*\"\. Reason: [^\n]*"
DEV = "refs/remotes/origin/dev"  # dev as last fetched, as tests/evidence_check.py names it: `check` lists what closed since
ALWAYS = ["What", "Proposed change", "Log"]  # the sections every ticket has, also one migrated from the old form
PATH = r"[A-Za-z0-9_.][A-Za-z0-9_.*?\[\]/-]*"  # a file, a folder or a pattern, written from the repository's root
EVIDENCE = "tests/evidence_check.py"  # from the repository's root; what it lists is read from its text
WATCHED = "this file is watched by the evidence check: the change needs the owner's yes for its table, or another way"
LOCK_SECONDS = 30
WRITTEN: list[Path] = []  # the ticket files this call has written: what fails after that is not a refusal


class No(Exception):
    """The reason something is refused."""


def today() -> str:
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")


def day(text: str) -> datetime.date | None:
    try:
        return datetime.date.fromisoformat(text) if re.fullmatch(r"\d{4}-\d{2}-\d{2}", text) else None
    except ValueError:
        return None


def folders() -> tuple[Path, Path]:
    return HERE / "open", HERE / "archive"


def special(path: Path) -> bool:
    """Is it a pipe, a socket or a device, or a link to one? Such a path is never opened: a pipe makes its reader wait."""
    return os.path.exists(path) and not (os.path.isfile(path) or os.path.isdir(path))  # False, not an error, where unreadable


def text_of(path: Path) -> str:
    """The text of a file named like a ticket: every such file is read through here."""
    if special(path):
        raise OSError(f"{path.name} is not a regular file")
    return path.read_text()


def read(path: Path) -> dict:
    """A ticket's fields as its header has them. A header that cannot be read comes back as far as it can be, with
    `?` names for what is not a `name: value` line: `whole` is then false, and `check` and `find` say so."""
    try:
        found = HEAD.match(text_of(path))
    except (OSError, UnicodeDecodeError):
        found = None
    fields = {}
    for number, line in enumerate(found.group(1).split("\n")[:-1] if found else ["?"]):
        name, mark, value = line.partition(": ")
        fields[name if mark and name not in fields else f"?{number}"] = value
    return fields


def whole(fields: dict) -> bool:
    return list(fields) == FIELDS


def body_of(path: Path) -> str:
    text = text_of(path)
    found = HEAD.match(text)
    return text[found.end():] if found else ""


def write(path: Path, fields: dict, body: str) -> None:
    for name in FIELDS:
        value = str(fields[name])
        if not value.strip() or "\n" in value or "\r" in value:
            raise No(f"{fields['id']}: {name} must be one line with something in it")
    path.write_text("---\n" + "".join(f"{k}: {fields[k]}\n" for k in FIELDS) + "---\n" + body)
    WRITTEN.append(path)


def tickets() -> list[tuple[Path, dict]]:
    found = [p for folder in (HERE, *folders()) for p in folder.glob("[A-Z]*-[0-9]*.md")]
    return [(p, read(p)) for p in sorted(found, key=lambda p: p.name)]


def migrated(damaged: bool = False) -> dict[str, tuple[str, str]]:
    """id: (the status it had in the old form, the state it was given), for every ticket migrated on Dec 29, 2026.
    `damaged` reads a table that is not UTF-8 as far as it can be, its short lines left out: only for `check`, which
    names the file and goes on. Whoever writes is refused."""
    table = HERE / "migration.tsv"
    text = table.read_text(errors="replace" if damaged else "strict") if table.exists() else ""
    rows = [line.split("\t") for line in text.splitlines()[1:] if line.strip()]
    if not damaged and any(len(row) < 3 for row in rows):
        raise No("migration.tsv cannot be read: each of its lines is a ticket's id, its old status and its new state, with tabs between them")
    return {row[0]: (row[1], row[2]) for row in rows if len(row) >= 3}


def find(ticket_id: str) -> tuple[Path, dict]:
    """The one ticket to write into: refused when two files have the id."""
    found = [(path, t) for path, t in tickets() if t.get("id") == ticket_id or (not whole(t) and path.name.startswith(ticket_id + "-"))]
    if not found:
        raise No(f"there is no ticket {ticket_id}")
    if len(found) > 1:
        files = " and ".join(path.relative_to(HERE).as_posix() for path, _ in found)
        raise No(f"{ticket_id} is in {len(found)} files, {files}: nothing is written to an id that two files share")
    path, t = found[0]
    if not whole(t):
        raise No(f"{path.name}: its header cannot be read as a ticket's. Put it right by hand first (`check` says what is wrong)")
    return path, t


def section(body: str, name: str) -> str:
    """The text under `## name`, without the heading; empty when there is none."""
    found = re.search(rf"^## {re.escape(name)}\n(.*?)(?=^## |\Z)", body, re.S | re.M)
    return found.group(1).strip() if found else ""


def add_to(body: str, name: str, text: str) -> str:
    """The body with `text` added at the end of its section `name`; a missing section is put before the Log. Lines
    are only put in, none taken out, blank ones included: a ticket that was closed only gains lines."""
    if not re.search(rf"^## {re.escape(name)}\n", body, re.M):
        log = re.search(r"^## Log\n", body, re.M)
        at = log.start() if log else len(body)
        body = body[:at] + ("" if body[:at].endswith("\n\n") or not body[:at] else "\n") + f"## {name}\n\n" + body[at:]
    found = re.search(rf"^## {re.escape(name)}\n(.*?)(?=^## |\Z)", body, re.S | re.M)
    kept = found.group(1).rstrip("\n")
    if kept:  # under its last line of text, above the blank lines that follow it
        at = found.start(1) + len(kept)
        return body[:at] + "\n" + text + (body[at:] or "\n")
    rest = body[found.start(1):]  # nothing said yet: right under the heading
    return body[:found.start(1)] + text + "\n" + ("\n" if rest and not rest.startswith("\n") else "") + rest


def names(value: str) -> list[str]:
    """The words of a list field (paths, depends_on): split at commas and spaces, without the marks around them."""
    return [] if value in (NONE, UNKNOWN) else [word.strip("`") for word in re.split(r"[,\s]+", value) if word.strip("`")]


def plain_path(word: str) -> bool:
    """A path as the overlap check can read it: from the repository's root, no `.`, `..` or empty part, no other marks."""
    return bool(re.fullmatch(PATH, word)) and not any(part in ("", ".", "..") for part in word.rstrip("/").split("/"))


def paths_fault(value: str) -> str:
    """'' when a ticket's paths can be built on: at least one, each a plain path."""
    words = names(value)
    odd = [word for word in words if not plain_path(word)]
    if not words or odd:
        return ("its paths are files, folders or patterns of the repository, written from its root, with commas between them"
                + (f": '{odd[0]}' is not one" if odd else ", and it names none"))
    return ""


def documents_only(paths: str) -> bool:
    """Is every one of a ticket's paths a document or a record? Not where the paths cannot be read or name nothing: then
    the stricter answer counts. A pattern is under a folder where its fixed start is; a folder is no `.md` file. A path
    in a STEERING folder is neither, and nor is a pattern whose fixed start stops inside that name (`.cl*`)."""
    def document(word: str) -> bool:
        start, pattern = reach(word)
        parts = start.lower().split("/")
        if STEERING in parts or (pattern and parts[-1].startswith(".") and STEERING.startswith(parts[-1])):
            return False
        return (word.endswith(DOCUMENT) and not (HERE.parent.parent / word).is_dir()
                or (start if pattern else start + "/").startswith(RECORDS))
    return not paths_fault(paths) and all(document(word) for word in names(paths))


def person(name: str) -> str:
    """A builder's or reviewer's name without what does not make it another one: case, marks, the word `the` before
    it. Two names that differ in a letter or a digit are two (coder-1, coder-01)."""
    return re.sub(r"[^a-z0-9]+", "", re.sub(r"^[^a-z0-9]*the[^a-z0-9]+", "", name.lower()))


def earlier_builders(body: str) -> list[str]:
    """Everyone the ticket's Log names as its builder at some time."""
    return re.findall(rf"^- \d{{4}}-\d{{2}}-\d{{2}}, [^:\n]+: {BUILDER}$", section(body, "Log"), re.M)


def qa_seat(name: str) -> bool:
    """Is it the QA seat's name, alone or with a number after it, however it is written (`person`)?"""
    return bool(re.fullmatch(person(QA) + r"[0-9]*", person(name)))


def seated_qa(t: dict, body: str) -> tuple[str, str] | None:
    """(name, what it is to the ticket) where the QA seat is its builder or reviewer, or was its builder as the Log
    says. The owner's choice of Dec 30, 2026 (TLS-217): who built or reviewed a change does not give QA's word on it."""
    seats = [(t["assignee"], "its builder"), *((name, "a builder of it at some time (its Log says so)") for name in earlier_builders(body)),
             (t["reviewer"], "its reviewer")]
    return next(((name, role) for name, role in seats if qa_seat(name)), None)


def git(*words: str) -> subprocess.CompletedProcess:
    """git, asked from the tickets' folder. Only words that read are given to it."""
    return subprocess.run(["git", "-C", str(HERE), *words], capture_output=True, text=True, errors="replace")


def commit_of(name: str) -> str:
    """The full id of the commit git knows by this name; '' where it knows none."""
    found = git("rev-parse", "--verify", "--quiet", "--end-of-options", f"{name}^{{commit}}")
    return found.stdout.strip() if found.returncode == 0 else ""


def named_commit(text: str) -> str:
    """The full id of a commit that is named by its id. A branch's name or HEAD is refused: it would mean whatever is
    there at that moment."""
    full = commit_of(text) if re.fullmatch(r"[0-9a-fA-F]{4,40}", text) else ""
    if not full.startswith(text.lower()) or not full:
        raise No(f"{text!r} is not the id of a commit this repository has")
    return full


def pathspecs(value: str) -> list[str]:
    """A ticket's paths as git reads them from the repository's root: a file, a folder with all that is in it, or a
    pattern, in which `*` also goes through folders. A pattern is asked both ways, so that `a/**/b` is also `a/b`."""
    return [spec for word in names(value) if plain_path(word)
            for spec in ([word, f":(glob){word}"] if re.search(r"[*?\[]", word) else [word])]


def same_files(paths: str, one: str, other: str) -> bool:
    """Is every file under a ticket's paths the same, byte for byte and in its mode, in both commits? Not where the
    paths cannot be read, or name no file of either commit: nothing would have been compared."""
    if paths_fault(paths):
        return False
    root = git("rev-parse", "--show-toplevel").stdout.strip()
    empty = git("hash-object", "-t", "tree", os.devnull).stdout.strip()

    def differ(a: str, b: str) -> str | None:
        asked = git("-C", root, "diff-tree", "-r", "--name-only", a, b, "--", *pathspecs(paths))
        return asked.stdout if asked.returncode == 0 else None

    return differ(one, other) == "" and bool(differ(empty, one) or differ(empty, other))


def verdicts(body: str, after_paths: bool = False) -> list[tuple[str, str, str]]:
    """(who, verdict, commit) of each verdict line of the Log, the oldest first; with `after_paths`, only of the lines
    after the last one that set the ticket's paths (of all of them where none did)."""
    log = section(body, "Log")
    if after_paths:
        log = re.split(rf"(?m)^- \d{{4}}-\d{{2}}-\d{{2}}, [^:\n]+: {PATHS_SET}$", log)[-1]
    return re.findall(rf"^- \d{{4}}-\d{{2}}-\d{{2}}, ([^:\n]+): {VERDICT}$", log, re.M)


def changed_since_closed(base: str) -> list[str]:
    """A note for each ticket that was closed (its file came into archive/) in a commit after `base` and one of whose
    paths has a commit later than that one. No fault, and nothing is written: git's history is read."""
    unread = "note: closed tickets whose files changed afterwards are not listed: "
    try:
        since = commit_of(base)
        if not since:
            return [unread + f"git knows no commit {base!r} here"]
        root, _, prefix = git("rev-parse", "--show-toplevel", "--show-prefix").stdout.partition("\n")

        def history(after: str, specs: list[str], *more: str) -> list[tuple[str, list[str]]]:
            """(commit, the files it changed under `specs`) of the commits after `after`, the newest first."""
            asked = git("-C", root, "-c", "core.quotepath=false", "log", f"{after}..HEAD", "--no-renames",
                        "--diff-merges=combined", "--format=%x00%H", "--name-only", *more, "--", *specs)
            if asked.returncode:
                raise OSError("git cannot read the history")
            blocks = [block.split("\n") for block in asked.stdout.split("\0")[1:]]
            return [(lines[0], files) for lines in blocks if (files := [line for line in lines[1:] if line])]

        closed = {}  # file's name: the newest commit that brought it into archive/
        for commit, files in history(since, [prefix.strip() + "archive"], "--diff-filter=A"):
            for file in files:
                closed.setdefault(file.rsplit("/", 1)[-1], commit)
        out = []
        for path, t in tickets():
            if not (whole(t) and t["status"] in CLOSED and path.parent == folders()[1] and path.name in closed):
                continue
            specs = pathspecs(t["paths"])
            later = history(closed[path.name], specs)[::-1] if specs else []
            if later:
                first, files = later[0]
                more = len(later) - 1
                out.append(f"note: {t['id']} ({t['status']} in {closed[path.name][:10]}): {files[0]} has a later commit, {first[:10]}"
                           + (f", and {more} more after it" if more else ""))
        return out
    except OSError as why:
        return [unread + str(why)]


def closed_once(ticket_id: str, body: str, states: list[str], table: dict | None = None) -> bool:
    """Was the ticket ever closed as one of `states`? Its "Decided" section says so, or the migration's table."""
    old = (migrated() if table is None else table).get(ticket_id)
    return bool(old and old[1] in states) or bool(re.search(rf"^\d{{4}}-\d{{2}}-\d{{2}}: ({'|'.join(states)})\.", section(body, "Decided"), re.M))


def in_a_circle(depends: dict[str, list[str]], start: str, goal: str) -> bool:
    """Does `start` depend on `goal`, directly or by way of others, or is it `goal` itself?"""
    todo, seen = [start], set()
    while todo:
        one = todo.pop()
        if one == goal:
            return True
        if one not in seen:
            seen.add(one)
            todo += depends.get(one, [])
    return False


def reach(spec: str) -> tuple[str, bool]:
    """What a path of a ticket covers: (its start, whether anything that begins so is covered)."""
    wild = re.search(r"[*?\[]", spec)
    return (spec[:wild.start()], True) if wild else (spec.rstrip("/"), False)


def overlap(one: str, other: str) -> bool:
    """Can one file be under both paths? A folder covers what is in it; a pattern is read as its start, so that
    two patterns are called overlapping too often rather than too seldom."""
    (p, p_wild), (q, q_wild) = reach(one), reach(other)

    def inside(x: str, x_wild: bool, y: str) -> bool:
        return x in ("", ".") or y == x or y.startswith(x if x_wild else x + "/")
    return inside(p, p_wild, q) or inside(q, q_wild, p)


def in_common(one: dict, other: dict) -> str | None:
    return next((f"{a} and {b}" for a in names(one["paths"]) for b in names(other["paths"]) if overlap(a, b)), None)


def evidence_lists() -> dict:
    """FOLDERS, FILES, and the names in ALLOWED and PINNED, of tests/evidence_check.py: read from its text, the script
    is never run. {} where there is no such script (a made-up folder of tickets). Of ALLOWED only the names written out
    are read: what it unpacks into the table counts as watched."""
    try:
        text = (HERE.parent.parent / EVIDENCE).read_text()
    except FileNotFoundError:
        return {}
    try:
        values = {node.targets[0].id: node.value for node in ast.parse(text).body
                  if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name)}
        return ({name: ast.literal_eval(values[name]) for name in ("FOLDERS", "FILES")}
                | {name: [ast.literal_eval(key) for key in values[name].keys if key is not None] for name in ("ALLOWED", "PINNED")})
    except (SyntaxError, KeyError, ValueError, AttributeError) as why:
        raise No(f"{EVIDENCE}: its lists FOLDERS, FILES, ALLOWED and PINNED cannot be read from its text ({why!r})") from None


def watched(paths: str) -> str:
    """The first file a ticket's paths cover that the evidence check lets neither differ nor grow; '' where there is
    none. That is one of its FILES or PINNED names, or a file that is there under one of its FOLDERS (a new file is not
    watched). A folder covers what is in it, a pattern what begins as it does."""
    lists = evidence_lists()
    if not lists:
        return ""
    root, may = HERE.parent.parent, set(lists["ALLOWED"]) - set(lists["PINNED"])
    for word in names(paths):
        for name in [*lists["FILES"], *lists["PINNED"]]:
            if overlap(word, name) and name not in may:
                return name
        for folder in lists["FOLDERS"]:
            if overlap(word, folder):
                for path in sorted((root / folder).rglob("*")):
                    name = path.relative_to(root).as_posix()
                    if overlap(word, name) and name not in may and path.is_file():
                        return name
    return ""


def warning_lines(rows: list[tuple[Path, dict]]) -> list[str]:
    """A line for each of these tickets that is not closed and whose paths cover a watched file. No fault."""
    try:
        return [f"warning: {t['id']}: {name}: {WATCHED}" for _, t in rows
                if whole(t) and t["status"] not in CLOSED and (name := watched(t["paths"]))]
    except (No, OSError, UnicodeError) as why:
        return [f"warning: no ticket's paths are held against the evidence check's lists: {why}"]


def faults(rows: list[tuple[Path, dict]] | None = None, checking: bool = False) -> list[str]:
    """Everything that is wrong with the tickets as they are on disk. With `checking`, a migration.tsv that is not
    UTF-8 is one of the faults; without it, as before a write, it raises and the write is refused."""
    rows = tickets() if rows is None else rows
    out = []
    try:
        old = migrated()
    except UnicodeDecodeError:
        if not checking:
            raise
        out.append("migration.tsv: it is not UTF-8 text. It is read here as far as it can be, and nothing is written from it")
        old = migrated(damaged=True)
    open_folder, archive = folders()
    ids = [t.get("id", "") for _, t in rows]
    by_id = {t["id"]: (p, t) for p, t in rows if whole(t)}
    depends = {ticket_id: names(t["depends_on"]) for ticket_id, (_, t) in by_id.items()}

    def on_disk(path: Path) -> Path | None:  # a row of a ticket that would move says where it would be, not where it is
        return next((f for f in (path, *(folder / path.name for folder in (HERE, *folders()))) if f.is_file()), None)

    for folder in (open_folder, archive):
        for stray in sorted(folder.iterdir()) if folder.is_dir() else []:
            if not re.fullmatch(FILE, stray.name):
                out.append(f"{folder.name}/{stray.name}: not a ticket's file (TEAM-NUMBER-title.md). It is not read, and it does not belong there")
    for path, t in rows:
        name, no = path.name, out.append
        if not whole(t):
            no(f"{name}: it is a pipe, a socket or a device, not a regular file, so it is not opened: a ticket is a file" if special(path)
               else f"{name}: its fields are not {', '.join(FIELDS)}")
            continue
        was_old = t["id"] in old
        if not name.startswith(t["id"] + "-") or t["id"].split("-")[0] != TEAMS.get(t["team"]) or ids.count(t["id"]) != 1:
            no(f"{name}: its id, its team and its file's name do not agree, or two tickets have the id")
        if t["status"] not in STATES or t["size"] not in SIZES or t["needs_owner"] not in ("yes", "no") or t["owner_team"] not in OWNER_TEAMS:
            no(f"{name}: status, size, needs_owner or owner_team has a value the tool does not know")
            continue
        if t["priority"] not in PRIORITIES and not (was_old and t["priority"] == UNKNOWN):
            no(f"{name}: priority is not one of {', '.join(PRIORITIES)}")
        for field in FIELDS:
            if t[field] == UNKNOWN and not was_old:
                no(f"{name}: {field} is '{UNKNOWN}', which only a ticket migrated from the old form may say")
        if path.parent != (archive if t["status"] in CLOSED else open_folder):
            no(f"{name}: a ticket that is {t['status']} belongs in {'archive' if t['status'] in CLOSED else 'open'}/")
        if (t["status"] in HELD) != (t["resume"] in ORDER):
            no(f"{name}: resume names a state exactly while a ticket is blocked or deferred")
        there = on_disk(path)
        body = body_of(there) if there else ""
        if person(t["assignee"]) == person(t["reviewer"]) and t["assignee"] not in (NONE, UNKNOWN):
            no(f"{name}: {t['assignee']} is both its builder and its reviewer")
        elif t["reviewer"] not in (NONE, UNKNOWN) and person(t["reviewer"]) in {person(who) for who in earlier_builders(body)}:
            no(f"{name}: {t['reviewer']} built it at some time (its Log says so) and is its reviewer")
        for field in ("seen", "tokens"):
            if not re.fullmatch(NUMBER, t[field]) and not (was_old and t[field] == UNKNOWN):
                no(f"{name}: {field} is not a number")
        missing = [heading for heading in (ALWAYS if was_old else SECTIONS) if not re.search(rf"^## {re.escape(heading)}\n", body, re.M)]
        if there and missing:
            no(f"{name}: it has no section {', '.join(missing)}")
        state = t["resume"] if t["status"] in HELD and t["resume"] in ORDER else t["status"]
        past = ORDER.index(state) if state in ORDER else -1
        for heading, since in (("What", "proposed"), ("Accepted when", "approved")):  # what the moves there ask for
            if there and not was_old and past >= ORDER.index(since) and heading not in missing and not section(body, heading):
                no(f"{name}: it has nothing under '{heading}', which a ticket that is `{since}` or further needs")
        yes = re.fullmatch(YES, t["owner_yes"])
        if t["owner_yes"] not in (NONE, UNKNOWN) and not (yes and day(yes.group(1))):
            no(f"{name}: owner_yes is not a day and the owner's words")
        elif yes and yes.group(1) > today():
            no(f"{name}: owner_yes is dated {yes.group(1)}, after today")
        if t["needs_owner"] == "yes" and past >= ORDER.index("approved") and t["owner_yes"] == NONE:
            no(f"{name}: it needs the owner's yes and is {t['status']} without one")
        if past >= ORDER.index("implementing") and NONE in (t["assignee"], t["paths"]):
            no(f"{name}: it is {t['status']} without a builder or without its paths")
        elif state in ("implementing", "testing") and paths_fault(t["paths"]):
            no(f"{name}: it is {t['status']}, and {paths_fault(t['paths'])}")
        if past >= ORDER.index("testing") and t["tests"] == NONE:
            no(f"{name}: it is {t['status']} without its tests")
        if past >= ORDER.index("review") and t["reviewer"] == NONE:
            no(f"{name}: it is {t['status']} without a reviewer")
        for other in names(t["depends_on"]):
            if other not in ids:
                no(f"{name}: it depends on {other}, which is not a ticket")
                continue
            if in_a_circle(depends, other, t["id"]):
                no(f"{name}: its dependency on {other} is part of a circle of dependencies")
            # A ticket that is set aside is not being built. What was complete stays so when a dependency is reopened.
            if t["status"] in ORDER[ORDER.index("implementing"):] and other in by_id and by_id[other][1]["status"] != "complete":
                there_too = on_disk(by_id[other][0])
                if not (t["status"] == "complete" and there_too and closed_once(other, body_of(there_too), ["complete"], old)):
                    no(f"{name}: it is {t['status']} and depends on {other}, which is not complete")
    building = [(p, t) for p, t in rows if whole(t) and t["status"] in ("implementing", "testing")]
    for index, (path, t) in enumerate(building):
        for _, other in building[index + 1:]:
            if in_common(t, other):
                out.append(f"{t['id']} and {other['id']} are both being built and share a path: {in_common(t, other)}")
    out += [f"{ticket_id}: the ticket was migrated and its file is gone" for ticket_id in old if ticket_id not in ids]
    return out


def home_of(path: Path, t: dict) -> Path:
    """Where the ticket's file belongs: in archive/ once complete or rejected, in open/ otherwise. A file that cannot be
    read as a ticket stays where it is."""
    open_folder, archive = folders()
    home = archive if t.get("status") in CLOSED else open_folder
    if whole(t) and t["status"] in STATES and path.parent != home and not (home / path.name).exists():  # never over another file
        return home / path.name
    return path


def file_all() -> None:
    """Moves each ticket to where `home_of` says it belongs."""
    for path, t in tickets():
        home = home_of(path, t)
        if home != path:
            home.parent.mkdir(exist_ok=True)
            path.rename(home)


def log_line(who: str, text: str) -> str:
    return f"- {today()}, {who}: {text}"


def new(team: str, title: str, seen: int = 1, owner: bool = False, size: str = "small", by: str = "the orchestrator",
        evidence: str = NONE, what: str = "", change: str = "", priority: str = "normal", state: str = "discovered",
        more: dict | None = None, sections: dict | None = None, log: str = "") -> Path:
    if team not in TEAMS:
        raise No(f"'{team}' is not one of the teams: {', '.join(TEAMS)}")
    prefix = TEAMS[team]
    taken = [re.match(rf"{prefix}-([0-9]+)-", path.name) for path, _ in tickets()]  # by the files' names: a damaged header hides no number
    number = 1 + max([int(found.group(1)) for found in taken if found], default=0)
    slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")[:40].rstrip("-")
    open_folder, _ = folders()
    open_folder.mkdir(exist_ok=True)
    path = open_folder / f"{prefix}-{number:03}-{slug}.md"
    fields = {"id": f"{prefix}-{number:03}", "team": team, "owner_team": LENS[team], "title": title, "status": state, "resume": NONE,
              "priority": priority, "needs_owner": "yes" if owner else "no", "owner_yes": NONE, "size": size, "seen": seen,
              "found_by": by, "evidence": evidence or NONE, "depends_on": NONE, "paths": NONE, "assignee": NONE, "reviewer": NONE,
              "tests": NONE, "tokens": 0, **(more or {})}
    text = {"What": what, "Proposed change": change, **(sections or {})}
    body = "".join(f"\n## {name}\n{text.get(name, '')}\n" for name in SECTIONS[:-1]) + f"\n## Log\n{log}"
    write(path, fields, body)
    return path


def refuse_new_faults(ticket_id: str, changed: dict, home: Path) -> None:
    """Refuses a change that would leave the tickets with a fault they do not have now, and a move to approved of a
    ticket without needs_owner whose paths cover a watched file. Nothing is written before."""
    before = tickets()
    approves = changed["status"] == "approved" and any(t.get("id") == ticket_id and t.get("status") != "approved" for _, t in before)
    if approves and changed["needs_owner"] != "yes" and (name := watched(changed["paths"])):
        raise No(f"{ticket_id}: {name}: {WATCHED}. Give it paths that do not cover the file, or record the yes "
                 f"(`yes {ticket_id} DATE \"WORDS\"`) and then `set {ticket_id} needs_owner yes`")
    after = [(home, changed) if t.get("id") == ticket_id else (p, t) for p, t in before]
    known = set(faults(before))
    new = [fault for fault in faults(after) if fault not in known]
    if new:
        raise No(new[0])


def set_field(ticket_id: str, field: str, value: str, by: str = "the orchestrator") -> None:
    if field not in SETTABLE:
        raise No(f"{field} is not set this way: a state with `move`, the owner's yes with `yes`; id and team never change")
    path, t = find(ticket_id)
    if t["status"] in CLOSED and field != "tokens":
        raise No(f"{ticket_id} is {t['status']}: reopen it first (`move {ticket_id} discovered --why ...`)")
    value, body = value.strip(), body_of(path)
    # The owner's choice of Dec 30, 2026 (TLS-180): under a yes the title and the tests stay, and the files only shrink.
    if field in ("title", "tests", "paths") and t["owner_yes"] not in (NONE, UNKNOWN):
        if field != "paths" or not names(value) or not set(names(value)) <= set(names(t["paths"])):
            held = "paths (an entry may be taken out, none added, the list not emptied)" if field == "paths" else f"{field} still"
            raise No(f"{ticket_id}: the owner's yes of {t['owner_yes'][:10]} holds its {held}. To change that, take the yes back "
                     f"(`unyes {ticket_id} --why ...`, on a ticket that is proposed or approved) and ask the owner again")
    if field == "seen" and not re.fullmatch(NUMBER, value):
        raise No("seen is a number: how many games or checks showed it")
    if field == "tokens" and not re.fullmatch(NUMBER, value):
        raise No("tokens is a number: the weighted tokens the ticket's agents used")
    if field == "paths" and paths_fault(value):
        raise No(f"{ticket_id}: {paths_fault(value)}")
    if field == "needs_owner" and (value not in ("yes", "no") or (t["needs_owner"] == "yes" and value == "no")):
        raise No("needs_owner is yes or no, and a yes is not taken back here: the owner's word settles it (`yes ID DATE \"WORDS\"`)")
    state = t["resume"] if t["status"] in HELD else t["status"]
    if field == "assignee" and state in ("testing", "review"):
        raise No(f"{ticket_id} is {t['status']}: its builder does not change now. Move it back to implementing first")
    if field == "reviewer" and person(value) in {person(name) for name in earlier_builders(body)}:
        raise No(f"{value} built {ticket_id} at some time (its Log says so) and cannot be its reviewer")
    if field in ("assignee", "reviewer") and value and not re.fullmatch(WHO, value):
        raise No("a builder's or a reviewer's name is letters, digits, spaces, dots, dashes and underscores")
    if field in ("assignee", "reviewer") and qa_seat(value):
        raise No(f"{value} is the QA seat's name: QA's word closes a ticket, so that seat is never its builder or reviewer "
                 "(the tool knows names, not agents)")
    was, t[field] = t[field], value or NONE
    refuse_new_faults(ticket_id, t, path)
    write(path, t, body if field in QUIET else add_to(body, "Log", log_line(by, f"{field} set to '{t[field]}' (it was '{was}').")))


def approved_or_later(t: dict) -> bool:
    """Is it `approved` or further, a held ticket by the state it goes back to? Then its sections are not written."""
    return (t["resume"] if t["status"] in HELD else t["status"]) not in ORDER[:ORDER.index("approved")]


def owner_yes(ticket_id: str, date: str, words: str, by: str = "the orchestrator") -> None:
    path, t = find(ticket_id)
    if not day(date) or date > today():
        raise No(f"'{date}' is not a day up to today ({today()}), written like 2026-12-29")
    if not words.strip() or "\n" in words:
        raise No("the owner's yes is recorded with the owner's own words, on one line")
    if t["status"] in CLOSED:
        raise No(f"{ticket_id} is {t['status']}")
    # A yes holds the sections still, so it is recorded only on a ticket that can go on from there (TLS-325).
    state = t["resume"] if t["status"] in HELD else t["status"]
    if state in ORDER[:ORDER.index("proposed")]:
        steps = ([state] if t["status"] in HELD else []) + ORDER[ORDER.index(state) + 1:ORDER.index("proposed") + 1]
        raise No(f"{ticket_id} is {t['status']}: a yes is recorded on a ticket that is `proposed` or later. First write what "
                 f"is empty of {', '.join(PROPOSAL_SECTIONS)} (`section {ticket_id} NAME \"...\"`), then "
                 + ", then ".join(f"`move {ticket_id} {step}" + (" --why ...`" if step in NEEDS_WHY else "`") for step in steps)
                 + ", then record the yes")
    body = body_of(path)
    empty = next((name for name in ("Accepted when", *PROPOSAL_SECTIONS) if not section(body, name)), None)
    if empty:  # `section` is refused under a yes: it could never be written
        if approved_or_later(t):  # `section` is refused here, so it is not advised
            raise No(f"{ticket_id} has nothing under '{empty}' and is {t['status']}: the section is written only before "
                     "a ticket is approved, so this ticket takes no yes as it is; put the work into a new ticket")
        back = f"take the yes back (`unyes {ticket_id} --why ...`), " if t["owner_yes"] not in (NONE, UNKNOWN) else ""
        raise No(f"{ticket_id} has nothing under '{empty}', which cannot be written under a recorded yes: {back}add it first "
                 f"(`section {ticket_id} \"{empty}\" \"...\"`), then record the yes")
    t["owner_yes"] = f"{date}: {words.strip()}"
    write(path, t, add_to(body_of(path), "Log", log_line(by, f"the owner's yes of {date} recorded: \"{words.strip()}\"")))


def unyes(ticket_id: str, why: str, by: str = "the orchestrator") -> None:
    """Takes a recorded yes back from a `proposed` or `approved` ticket, which is `proposed` afterwards: it was approved
    with that yes. One line of the Log holds the yes word for word and the reason."""
    path, t = find(ticket_id)
    was, why = t["status"], " ".join(why.split())
    if t["owner_yes"] in (NONE, UNKNOWN):
        raise No(f"{ticket_id} has no recorded yes of the owner to take back")
    if was not in STATES:  # typed by hand: what follows would look it up
        raise No(f"{ticket_id}: its status '{was}' is not one the tool knows, so its yes is not taken back: write one of "
                 f"{', '.join(STATES)} in {path.relative_to(HERE).as_posix()} by hand, then `unyes` again")
    if was in CLOSED:
        raise No(f"{ticket_id} is {was}: a closed ticket keeps its yes; a reopening sets it aside (`move {ticket_id} discovered --why ...`)")
    back_to = t["resume"] if was in HELD else was
    if was != "implementing" and back_to in ("implementing", "testing", "review"):  # the way back builds it again
        holders = [f"{u['id']}, which is {u['status']} ({in_common(t, u)})" for _, u in tickets()
                   if whole(u) and u["id"] != ticket_id and u["status"] in ("implementing", "testing") and in_common(t, u)]
        if holders:
            steps = ([back_to] if was in HELD else []) + ([] if back_to == "implementing" else ["implementing"]) + ["approved"]
            then, ways = "Once no ticket builds there: ", [f"`move {ticket_id} {step}`" for step in steps]
            given = verdicts(body_of(path)) if was in HELD and back_to == "review" else []
            if given:  # this move to review rests on the verdicts: it names a commit the reviewer's newest one passes
                name = t["reviewer"]
                verdict, at = ([(v, c) for who, v, c in given if person(who) == person(name)] or [("", "")])[-1]
                if verdict in PASSING:
                    ways[0] = f"`move {ticket_id} review --commit {at}`"
                else:
                    ways[0] = f"`move {ticket_id} review --commit SHA`"
                    holds = f"{verdict} as the newest one of theirs" if verdict else "no verdict of theirs"
                    then = (f"`move {ticket_id} review` also needs an accept from {name}, and the Log holds {holds}; without "
                            f"an accept only `move {ticket_id} rejected --why ...` is open, and the yes stays. "
                            f"Once no ticket builds there and {name} has read it again and logged `log {ticket_id} \"...\" "
                            f"--by {name} --verdict accept --commit SHA`: ")
            raise No(f"{ticket_id} is {was}: its yes cannot be taken back while a path of it is being built by "
                     f"{' and by '.join(holders)}. " + then + ", then ".join(ways) + ", then `unyes` again")
    if was in ("implementing", "testing", "review"):
        steps = ([] if was == "implementing" else ["implementing"]) + ["approved"]
        raise No(f"{ticket_id} is {was}: move it back to `approved` first (" + ", then ".join(f"`move {ticket_id} {step}`" for step in steps) + ")")
    if was not in ("proposed", "approved"):
        raise No(f"{ticket_id} is {was}: a yes is taken back from a `proposed` or `approved` ticket only; move it on first "
                 f"(`move {ticket_id} {t['resume'] if was in HELD else ORDER[ORDER.index(was) + 1]}`)")
    if not why:
        raise No("a yes is taken back with its reason (--why)")
    back = ", approved to proposed" if was == "approved" else ""
    line = f"the owner's yes taken back{back}: \"{t['owner_yes']}\". Reason: {why}"
    t["owner_yes"], t["status"] = NONE, "proposed"
    write(path, t, add_to(body_of(path), "Log", log_line(by, line)))


def log(ticket_id: str, text: str, by: str = "the orchestrator", verdict: str | None = None, commit: str | None = None) -> None:
    path, t = find(ticket_id)
    text = " ".join(text.split())
    if not text:
        raise No("a line in the Log says something")
    if re.fullmatch(BUILDER, text):
        raise No("that text is the tool's own line for a builder, which `set ID assignee NAME` writes: say it in other words")
    if re.fullmatch(VERDICT, text):
        raise No("that text is the tool's own line for a verdict, which `log ID TEXT --verdict V --commit SHA` writes: say it in other words")
    if re.fullmatch(UNYES, text):
        raise No("that text is the tool's own line for a yes taken back, which `unyes ID --why TEXT` writes: say it in other words")
    if (verdict is None) != (commit is None):
        raise No("--verdict and --commit go together: a verdict is for one commit")
    if verdict is not None:
        if verdict not in VERDICTS:
            raise No(f"a verdict is one of {', '.join(VERDICTS)}")
        if verdict in QA_VERDICTS and by != QA:
            raise No(f"{' and '.join(QA_VERDICTS)} are QA's verdicts, logged `--by {QA}` and under no other name: "
                     "a reviewer's are accept, fix and reject")
        text = f"verdict {verdict} for commit {named_commit(commit)}: {text}"
    write(path, t, add_to(body_of(path), "Log", log_line(by, text)))


def set_section(ticket_id: str, name: str, text: str, by: str = "the orchestrator") -> None:
    """One of the sections a proposal has, written before the ticket is approved and while no yes of the owner is
    recorded: a yes is for the words the owner saw. A ticket that was closed once only gains lines
    (tests/evidence_check.py), so there the text is added under what the section says."""
    if name not in PROPOSAL_SECTIONS:
        raise No(f"'{name}' is not a section this writes: {', '.join(PROPOSAL_SECTIONS)}")
    path, t = find(ticket_id)
    if approved_or_later(t):
        raise No(f"{ticket_id} is {t['status']}: its sections are written only before it is approved")
    if t["owner_yes"] not in (NONE, UNKNOWN):
        raise No(f"{ticket_id} has the owner's yes recorded: its text does not change under it. To take the yes back: "
                 f"`unyes {ticket_id} --why ...` (on a ticket that is proposed or approved); then write the section and ask the owner again")
    lines = "\n".join(line.rstrip() for line in text.splitlines()).strip("\n")  # every kind of line end becomes one kind
    if not lines:
        raise No("a section says something")
    if re.search(r"^ {0,3}#{1,6}(\s|$)", lines, re.M):
        raise No("no line of a section's text starts a heading (`#`)")
    body = body_of(path)
    once = closed_once(ticket_id, body, CLOSED)
    added = once and bool(section(body, name))
    found = re.search(rf"^## {re.escape(name)}\n(.*?)(?=^## |\Z)", body, re.S | re.M)
    if found and not once:
        body = body[:found.start(1)] + body[found.end():]
    body = add_to(body, name, lines)
    write(path, t, add_to(body, "Log", log_line(by, f"section '{name}' {'added to' if added else 'written'}.")))


def move(ticket_id: str, state: str, by: str = "the orchestrator", why: str = "", commit: str = "") -> None:
    """One legal move, with what the state it moves to needs. Refused with the reason otherwise."""
    path, t = find(ticket_id)
    was, why = t["status"], " ".join(why.split())
    legal = MOVES[was] + ([t["resume"]] if was in HELD else [])
    if was in HELD and "rejected" not in MOVES.get(t["resume"], ["rejected"]):
        legal.remove("rejected")
    if state not in legal:
        raise No(f"{ticket_id} is {was}: from there it moves to {' or '.join(legal)}, not to {state}")
    if state in NEEDS_WHY and not why:
        raise No(f"a move to {state} says why (--why)")
    body, rows = body_of(path), tickets()
    if commit and state not in ("review", "complete"):
        raise No("--commit goes with a move to review or to complete")
    if state == "proposed" and not section(body, "What"):
        raise No(f"{ticket_id} has nothing under 'What'")
    if state == "approved":
        if t["needs_owner"] == "yes" and not re.fullmatch(YES, t["owner_yes"]):
            raise No(f"{ticket_id} needs the owner's yes, and none is recorded (`yes {ticket_id} DATE \"WORDS\"`)")
        if not section(body, "Accepted when"):
            raise No(f"{ticket_id} has nothing under 'Accepted when': what must be true, and which checks must pass")
    if state == "implementing":
        if NONE in (t["assignee"], t["paths"]) or UNKNOWN in (t["assignee"], t["paths"]):
            raise No(f"{ticket_id} has no builder or no paths (`set {ticket_id} assignee NAME`, `set {ticket_id} paths ...`)")
        if paths_fault(t["paths"]):
            raise No(f"{ticket_id}: {paths_fault(t['paths'])} (`set {ticket_id} paths ...`)")
        states = {u["id"]: u["status"] for _, u in rows}
        waits = [other for other in names(t["depends_on"]) if states.get(other) != "complete"]
        if waits:
            raise No(f"{ticket_id} depends on {', '.join(waits)}, which is not complete")
        for _, other in rows:
            if other["id"] != ticket_id and other["status"] in ("implementing", "testing") and in_common(t, other):
                raise No(f"{ticket_id} and {other['id']}, which is {other['status']}, share a path: {in_common(t, other)}")
    if state == "testing" and t["tests"] in (NONE, UNKNOWN):
        raise No(f"{ticket_id} does not say which tests it needs (`set {ticket_id} tests ...`)")
    if state in ("review", "complete"):
        if t["reviewer"] in (NONE, UNKNOWN):
            raise No(f"{ticket_id} has no reviewer (`set {ticket_id} reviewer NAME`)")
        if person(t["reviewer"]) in {person(name) for name in [t["assignee"], *earlier_builders(body)]}:
            raise No(f"{t['reviewer']} built {ticket_id} and cannot be its reviewer")
        if state == "complete" and not documents_only(t["paths"]) and (found := seated_qa(t, body)):
            way = (f"name another reviewer: `set {ticket_id} reviewer NAME`" if found[1] == "its reviewer"
                   else f"`move {ticket_id} rejected --why ...`, and file the work as a new ticket")
            raise No(f"{ticket_id}: {found[0]} is the QA seat and {found[1]}, so the ticket does not close on QA's word ({way})")
        named, given = named_commit(commit) if commit else "", verdicts(body)
        if given:  # from the first verdict line on, the move says which commit it is about and rests on the verdicts
            if not named:
                raise No(f"{ticket_id}'s Log holds a verdict: a move to {state} names the commit it is about (--commit SHA)")
            asked = [t["reviewer"]]
            if state == "complete" and any(person(who) == person(QA) for who, _, _ in given):
                asked.append(QA)
            for name in asked:
                theirs = [(verdict, at) for who, verdict, at in given if person(who) == person(name)]
                if not theirs:
                    raise No(f"{ticket_id}: its Log holds no verdict of its reviewer {name}, and a move to {state} "
                             f"with commit {named[:10]} needs an accept or a ready")
                verdict, at = theirs[-1]
                said = f"{ticket_id}: the newest verdict of {name} is {verdict} for commit {at[:10]}"
                if verdict not in PASSING:
                    raise No(f"{said}, and only {' or '.join(PASSING)} lets it move to {state}")
                if at != named and not commit_of(at):
                    raise No(f"{said}, which git does not know here: it does not count for commit {named[:10]}")
                if at != named and person(name) not in {person(who) for who, _, _ in verdicts(body, after_paths=True)}:
                    raise No(f"{said}, not for {named[:10]}: the ticket's paths were set after that verdict, "
                             "so it counts only for the commit it names")
                if at != named and not same_files(t["paths"], at, named):
                    raise No(f"{said}, not for {named[:10]}: the files under the ticket's paths are not the same in both")
        # A verdict of QA that is there has passed above. A ticket of more than documents also has to have one: `ready`.
        newest = [verdict for who, verdict, _ in given if person(who) == person(QA)][-1:]
        if state == "complete" and newest != ["ready"] and not documents_only(t["paths"]):
            raise No(f"{ticket_id}: its paths are not all documents or records, so it closes only with QA's `ready` as the "
                     f"newest verdict of {QA}, which its Log lacks (`log {ticket_id} \"...\" --by {QA} --verdict ready --commit SHA`)")
    t["status"], t["resume"] = state, (was if state in HELD else NONE)
    if was in CLOSED:  # opened again: the yes, the builder, the reviewer and the tests were those of the work that was closed
        aside = "; ".join(f"{name} was '{t[name]}'" for name in ("owner_yes", "assignee", "reviewer", "tests") if t[name] != NONE)
        why += f" Set aside with the closed work: {aside}." if aside else ""
        t.update(owner_yes=NONE, assignee=NONE, reviewer=NONE, tests=NONE)
    refuse_new_faults(ticket_id, t, (folders()[1] if state in CLOSED else folders()[0]) / path.name)
    if state in CLOSED:
        body = add_to(body, "Decided", f"{today()}: {state}. {why}")
    body = add_to(body, "Log", log_line(by, f"{was} to {state}." + (f" {why}" if why else "")))
    write(path, t, body)
    file_all()


def proposals(path: Path) -> list[dict]:
    """A proposals file read strictly: `# Who proposes` once, then one `## Title` per proposal with its
    `name: value` lines and its `### Section` texts. Each proposal comes back with `by`, the file's first heading."""
    text = path.read_text()
    top, *blocks = re.split(r"^## ", text, flags=re.M)
    who = re.findall(r"^# +(\S.*)$", top, flags=re.M)
    if len(who) != 1:
        raise No(f"{path.name} starts with one line `# Who proposes this` (the team's lead and the round), before the first proposal")
    out = []
    for block in blocks:
        title, _, rest = block.partition("\n")
        head, *parts = re.split(r"^### ", rest, flags=re.M)
        title = title.strip()
        where = f"the proposal '{title}'"
        if not title or re.match(r"[A-Z]{2,3}-\d+\b", title):
            raise No(f"{where}: a proposal has a title and no number: the tool gives the numbers")
        fields = {}
        for line in head.strip().splitlines():
            name, mark, value = line.partition(": ")
            if not mark or name not in PROPOSAL_KEYS or name in fields or not value.strip():
                raise No(f"{where}: '{line.strip()}' is not one of its lines ({', '.join(PROPOSAL_KEYS)}), once each, as `name: value`"
                         + ("; a proposal does not name its number or its state" if name in ("id", "status", "number") else ""))
            fields[name] = value.strip()
        sections = {}
        for part in parts:
            name, _, said = part.partition("\n")
            if name.strip() not in PROPOSAL_SECTIONS or name.strip() in sections:
                raise No(f"{where}: its sections are {', '.join(PROPOSAL_SECTIONS)}, once each, not '{name.strip()}'")
            sections[name.strip()] = said.strip()
        if fields.get("team") not in TEAMS:
            raise No(f"{where}: its team is one of {', '.join(TEAMS)}")
        missing = [name for name in ("evidence",) if name not in fields] + [name for name in ("What", "Expected outcome") if not sections.get(name)]
        if missing:
            raise No(f"{where}: it has no {', '.join(missing)}")
        if (fields.get("owner_team", "art") not in OWNER_TEAMS or fields.get("priority", "normal") not in PRIORITIES
                or fields.get("size", "small") not in SIZES or fields.get("needs_owner", "no") not in ("yes", "no")
                or not re.fullmatch(NUMBER, fields.get("seen", "1"))):
            raise No(f"{where}: owner_team, priority, size, needs_owner or seen has a value the tool does not know")
        if "paths" in fields and paths_fault(fields["paths"]):
            raise No(f"{where}: {paths_fault(fields['paths'])}")
        out.append({"title": title, "fields": fields, "sections": sections, "by": who[0].strip()})
    if not out:
        raise No(f"{path.name} has no proposal: each one starts with a line `## Its title`")
    return out


def propose(path: Path) -> list[Path]:
    """Files every proposal of one file, or none of them: a faulty or repeated proposal refuses the whole file, and
    whatever goes wrong while they are written takes back those already written."""
    wanted = proposals(path)
    titles = {t["title"].strip().lower(): t["id"] for _, t in tickets() if whole(t)}
    seen_here = set()
    for proposal in wanted:
        key = proposal["title"].lower()
        if key in titles or key in seen_here:
            raise No(f"the proposal '{proposal['title']}' is already a ticket ({titles.get(key, 'earlier in this file')}): raise its `seen` instead")
        seen_here.add(key)
    made, before = [], faults()
    try:
        for proposal in wanted:
            fields, sections = proposal["fields"], proposal["sections"]
            more = {name: fields[name] for name in ("owner_team", "paths", "depends_on", "tests") if name in fields}
            made.append(new(fields["team"], proposal["title"], int(fields.get("seen", 1)), fields.get("needs_owner") == "yes",
                            fields.get("size", "small"), proposal["by"], fields["evidence"],
                            priority=fields.get("priority", "normal"), state="proposed", more=more, sections=sections,
                            log=log_line("the orchestrator", f"filed as proposed from {' '.join(path.name.split())}.") + "\n"))
        wrong = [fault for fault in faults() if fault not in before]
        if wrong:  # a proposal that depends on a ticket that is not there, and the like
            raise No(wrong[0])
    except BaseException:  # all of them or none: take back what was written
        for made_path in made:
            made_path.unlink(missing_ok=True)
        raise
    return made


def pages() -> dict[str, str]:
    """BOARD.md and CLOSED.md as the tickets make them, by name; nothing is written. The board has the open tickets'
    tables and a count for each closed state; the closed tickets' tables are in CLOSED.md, so that the board, which
    every session is told to look at, does not grow with them. A ticket whose header cannot be read is named above the
    board's tables and is in no table."""
    rows = [(home_of(p, t), t) for p, t in tickets() if whole(t) and t["status"] in STATES]
    damaged = [p.name for p, t in tickets() if not (whole(t) and t["status"] in STATES)]
    rank = {name: index for index, name in enumerate([*PRIORITIES, UNKNOWN])}
    cell = lambda text: text.replace("|", "\\|")  # noqa: E731
    order = lambda row: (rank.get(row[1]["priority"], len(rank)), -int(row[1]["seen"]) if re.fullmatch(NUMBER, row[1]["seen"]) else 0, row[1]["id"])  # noqa: E731
    out = ["# Board", "", "Written by `python3 agents/tickets/ticket.py board`: do not edit. **Owner** marks tickets that need the "
           "owner's yes; a day beside it says the yes is recorded.", ""]
    if damaged:
        out += [f"**Not on the board, because their headers cannot be read: {', '.join(damaged)}.** `python3 agents/tickets/ticket.py check` says what is wrong.", ""]
    closed = ["# Closed tickets", "", "Written by `python3 agents/tickets/ticket.py board`: do not edit. The open tickets are on "
              "[`BOARD.md`](BOARD.md).", ""]
    counts = []
    for state in BOARD:
        mine = [(p, t) for p, t in rows if t["status"] == state]
        if state in CLOSED:
            counts.append(f"- {state.capitalize()}: {len(mine)}, in [CLOSED.md](CLOSED.md)")
        if not mine:
            continue
        page = closed if state in CLOSED else out
        page += [f"## {state.capitalize()} ({len(mine)})", "", "| Ticket | Team | Owner team | Title | Priority | Seen | Size | Owner | Builder | Reviewer |",
                 "|---|---|---|---|---|---|---|---|---|---|"]
        for path, t in sorted(mine, key=order):
            yes = re.fullmatch(YES, t["owner_yes"])
            owner = ("**yes**" + (f" {yes.group(1)}" if yes else "")) if t["needs_owner"] == "yes" else ""
            who = lambda name: "" if t[name] in (NONE, UNKNOWN) else cell(t[name])  # noqa: E731
            page.append(f"| [{t['id']}]({path.relative_to(HERE).as_posix()}) | {t['team']} | {t['owner_team']} | {cell(t['title'])} | "
                        f"{'' if t['priority'] == UNKNOWN else t['priority']} | {t['seen']} | {t['size']} | {owner} | {who('assignee')} | {who('reviewer')} |")
        page.append("")
    return {"BOARD.md": "\n".join([*out, "## Closed", "", *counts, ""]), "CLOSED.md": "\n".join(closed)}


def board() -> list[str]:
    """Writes BOARD.md and CLOSED.md from the tickets as they are and returns what is wrong with the tickets."""
    file_all()
    wrong = faults()
    for name, text in pages().items():
        (HERE / name).write_text(text)
    states = [t["status"] for _, t in tickets() if whole(t) and t["status"] in STATES]
    print(f"{len(states)} tickets: " + ", ".join(f"{states.count(s)} {s}" for s in BOARD))
    return wrong


def stale_pages() -> list[str]:
    """One fault for BOARD.md and one for CLOSED.md when it is not what `board` would write, naming the first line that
    differs. Both are only read."""
    out = []
    for name, wanted in pages().items():
        try:
            found = (HERE / name).read_text()
        except (OSError, UnicodeError):
            out.append(f"{name}: it cannot be read, so it is not what `ticket.py board` would write")
            continue
        if found != wanted:
            has, writes = found.split("\n"), wanted.split("\n")
            at = next((n for n, (a, b) in enumerate(zip(has, writes)) if a != b), min(len(has), len(writes)))
            said = [repr(lines[at][:200]) if at < len(lines) else "no line" for lines in (has, writes)]
            out.append(f"{name}: line {at + 1} is not what `ticket.py board` would write: the file has {said[0]}, `board` writes {said[1]}")
    return out


def unread_builders() -> list[str]:
    """One fault for each ticket in archive/ whose Log has a line that begins as the builder's line of `set` and is not
    that line: `earlier_builders` reads no name from it, so that builder could review the ticket once it is reopened."""
    out = []
    for path, _ in tickets():
        if path.parent != folders()[1]:
            continue
        try:
            body = body_of(path)
        except (OSError, UnicodeDecodeError):
            continue  # `faults` names it: `read` cannot read it either, so its fields are not a ticket's
        begun = re.findall(r"(?m)^- [0-9-]+, [^:\n]+: assignee set to '([^']*)'", section(body, "Log"))
        if begun != earlier_builders(body):
            out.append(f"{path.name}: a line of its Log begins as the tool's line for a builder and is not that line, so no builder is read from it")
    return out


def open_with_qa() -> list[str]:
    """One fault for each ticket that is not closed and has the QA seat where `seated_qa` looks. A closed one is history."""
    return [f"{path.name}: {found[0]} is the QA seat and {found[1]}: that seat is never a ticket's builder or reviewer"
            for path, t in tickets() if whole(t) and t["status"] not in CLOSED and (found := seated_qa(t, body_of(path)))]


def main_checkout() -> bool:
    """False in a linked worktree (a coder's or a checker's): there the tool reads and never writes."""
    asked = subprocess.run(["git", "-C", str(HERE), "rev-parse", "--path-format=absolute", "--git-dir", "--git-common-dir"],
                           capture_output=True, text=True)
    own, _, common = asked.stdout.strip().partition("\n")
    return asked.returncode != 0 or own == common  # not a git folder at all (a test's copy): nothing to guard


def main(arguments: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    n = commands.add_parser("new")
    n.add_argument("team", choices=TEAMS)
    n.add_argument("title")
    n.add_argument("--seen", type=int, default=1)
    n.add_argument("--owner", action="store_true")
    n.add_argument("--size", choices=SIZES, default="small")
    n.add_argument("--priority", choices=PRIORITIES, default="normal")
    n.add_argument("--by", default="the orchestrator")
    n.add_argument("--evidence", default=NONE)
    p = commands.add_parser("propose")
    p.add_argument("file", type=Path)
    s = commands.add_parser("set")
    s.add_argument("id")
    s.add_argument("field")
    s.add_argument("value")
    y = commands.add_parser("yes")
    y.add_argument("id")
    y.add_argument("date")
    y.add_argument("words")
    u = commands.add_parser("unyes")
    u.add_argument("id")
    u.add_argument("--why", default="")
    m = commands.add_parser("move")
    m.add_argument("id")
    m.add_argument("state", choices=STATES)
    m.add_argument("--why", default="")
    m.add_argument("--commit", default="")
    g = commands.add_parser("log")
    g.add_argument("id")
    g.add_argument("text")
    g.add_argument("--verdict", choices=VERDICTS)
    g.add_argument("--commit")
    c = commands.add_parser("section")
    c.add_argument("id")
    c.add_argument("name")
    c.add_argument("text")
    for command in (s, y, u, m, g, c):
        command.add_argument("--by", default="the orchestrator")
    k = commands.add_parser("check")
    k.add_argument("--base", default=DEV)
    commands.add_parser("board")
    a = parser.parse_args(arguments)
    lock = None
    WRITTEN.clear()
    try:
        if a.command == "check":
            wrong = faults(checking=True) + unread_builders() + open_with_qa() + stale_pages()
            print("".join(f"{fault}\n" for fault in wrong), end="", flush=True)
            # On stderr, and before the count: the count is the last line also for a reader that joins the two streams.
            print("".join(f"{note}\n" for note in warning_lines(tickets()) + changed_since_closed(a.base)), end="", file=sys.stderr, flush=True)
            print(f"{len(tickets())} tickets, {len(wrong)} faults", flush=True)
            return 1 if wrong else 0
        if not main_checkout():
            raise No("this is a linked worktree: tickets are written in the main checkout only, by the orchestrator")
        if not re.fullmatch(WHO, getattr(a, "by", "the orchestrator")):
            raise No("--by is one line: a name of letters, digits, spaces, dots, dashes and underscores")
        lock, deadline = os.open(HERE, os.O_RDONLY), time.monotonic() + LOCK_SECONDS
        while True:  # one writer at a time: two would give out one number
            try:
                fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
                break
            except BlockingIOError:
                if time.monotonic() > deadline:
                    raise No(f"another ticket command has been writing for {LOCK_SECONDS} seconds") from None
                time.sleep(0.05)
        if a.command == "new":
            print(new(a.team, a.title, a.seen, a.owner, a.size, a.by, a.evidence, priority=a.priority).relative_to(HERE.parent.parent))
        elif a.command == "propose":
            made = propose(a.file)
            for path in made:
                print(path.relative_to(HERE.parent.parent))
            print("".join(f"{line}\n" for line in warning_lines([(path, read(path)) for path in made])), end="", file=sys.stderr)
        elif a.command == "set":
            set_field(a.id, a.field, a.value, a.by)
            if a.field == "paths":
                print("".join(f"{line}\n" for line in warning_lines([find(a.id)])), end="", file=sys.stderr)
        elif a.command == "yes":
            owner_yes(a.id, a.date, a.words, a.by)
        elif a.command == "unyes":
            unyes(a.id, a.why, a.by)
        elif a.command == "move":
            move(a.id, a.state, a.by, a.why, a.commit)
        elif a.command == "log":
            log(a.id, a.text, a.by, a.verdict, a.commit)
        elif a.command == "section":
            set_section(a.id, a.name, a.text, a.by)
        wrong = board()
        if wrong and a.command == "board":
            print("\n".join(wrong), file=sys.stderr)
            return 1
        if wrong:  # the change did not add them (it would have been refused): they were there before
            print(f"done. The tickets have {len(wrong)} faults that were there before:\n" + "\n".join(wrong), file=sys.stderr)
    except (No, OSError, UnicodeError) as why:
        kept = dict.fromkeys(p.name for p in WRITTEN if any((folder / p.name).is_file() for folder in (HERE, *folders())))  # not those taken back
        if kept:
            print(f"not finished: {', '.join(kept)} is written. Not done: BOARD.md and CLOSED.md (and the move of a closed or reopened "
                  f"ticket between open/ and archive/) may not be as the tickets are, because: {why}. Put that right, then run `ticket.py board`", file=sys.stderr)
        else:
            print(f"refused: {why}", file=sys.stderr)
        return 1
    finally:
        if lock is not None:
            os.close(lock)
    return 0


if __name__ == "__main__":
    sys.exit(main())
