"""The tickets, one small file each: those still to do in open/, those complete or rejected in archive/.

    python3 agents/tickets/ticket.py new TEAM "Title" [--seen N] [--owner] [--size hard] [--priority high] [--by WHO]
    python3 agents/tickets/ticket.py propose FILE          (files every proposal of one team's proposals file)
    python3 agents/tickets/ticket.py set ID FIELD VALUE    (any field but id, team, status, resume, owner_yes)
    python3 agents/tickets/ticket.py yes ID DATE "WORDS"   (the owner's yes: its day and its words)
    python3 agents/tickets/ticket.py move ID STATE [--by WHO] [--why TEXT]
    python3 agents/tickets/ticket.py log ID "TEXT" [--by WHO]   (one line in the ticket's Log: a builder's or a reviewer's report)
    python3 agents/tickets/ticket.py check                 (every ticket against the rules; changes nothing)
    python3 agents/tickets/ticket.py board                 (check, then BOARD.md again)

README.md in this folder says what the fields and states mean, which moves are legal and what each one needs.

Only the orchestrator runs the words that write, and only in the main checkout: this tool gives out the numbers. It
refuses to write in a linked worktree and holds a lock while it writes. It cannot see a second clone of the
repository: there, the rule is what holds.
"""
import argparse
import datetime
import fcntl
import os
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TEAMS = {"balance": "BAL", "bugs": "BUG", "ui": "UI", "text": "TXT", "animation": "ANI", "sprites": "SPR", "docs": "DOC",
         "tools": "TLS", "release": "REL"}
# Who owns a ticket: the four teams, and the two specialists. LENS is where a ticket of one of the nine lenses goes
# when nobody says otherwise; `set ID owner_team TEAM` changes it.
OWNER_TEAMS = ["balance", "player-experience", "art", "engineering", "documentation", "qa"]
LENS = {"balance": "balance", "bugs": "engineering", "ui": "art", "text": "player-experience", "animation": "art",
        "sprites": "art", "docs": "documentation", "tools": "engineering", "release": "qa"}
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
    "blocked": ["rejected"],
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


def read(path: Path) -> dict:
    head = path.read_text().split("---\n")[1]
    return dict(line.split(": ", 1) for line in head.strip().split("\n"))


def body_of(path: Path) -> str:
    return path.read_text().split("---\n", 2)[2]


def write(path: Path, fields: dict, body: str) -> None:
    for name in FIELDS:
        value = str(fields[name])
        if not value.strip() or "\n" in value or "\r" in value:
            raise No(f"{fields['id']}: {name} must be one line with something in it")
    path.write_text("---\n" + "".join(f"{k}: {fields[k]}\n" for k in FIELDS) + "---\n" + body)


def tickets() -> list[tuple[Path, dict]]:
    found = [p for folder in (HERE, *folders()) for p in folder.glob("[A-Z]*-[0-9]*.md")]
    return [(p, read(p)) for p in sorted(found, key=lambda p: p.name)]


def migrated() -> dict[str, tuple[str, str]]:
    """id: (the status it had in the old form, the state it was given), for every ticket migrated on Dec 29, 2026."""
    table = HERE / "migration.tsv"
    rows = [line.split("\t") for line in table.read_text().splitlines()[1:]] if table.exists() else []
    return {row[0]: (row[1], row[2]) for row in rows}


def find(ticket_id: str) -> tuple[Path, dict]:
    for path, t in tickets():
        if t["id"] == ticket_id:
            return path, t
    raise No(f"there is no ticket {ticket_id}")


def section(body: str, name: str) -> str:
    """The text under `## name`, without the heading; empty when there is none."""
    found = re.search(rf"^## {re.escape(name)}\n(.*?)(?=^## |\Z)", body, re.S | re.M)
    return found.group(1).strip() if found else ""


def add_to(body: str, name: str, text: str) -> str:
    """The body with `text` added at the end of its section `name`; a missing section is put before the Log."""
    if not re.search(rf"^## {re.escape(name)}\n", body, re.M):
        log = re.search(r"^## Log\n", body, re.M)
        at = log.start() if log else len(body)
        body = body[:at] + ("" if body[:at].endswith("\n\n") or not body[:at] else "\n") + f"## {name}\n\n" + body[at:]
    found = re.search(rf"^## {re.escape(name)}\n(.*?)(?=^## |\Z)", body, re.S | re.M)
    kept = found.group(1).rstrip("\n")
    after = body[found.end():]
    return body[:found.start(1)] + (kept + "\n" if kept else "") + text + "\n" + ("\n" if after else "") + after


def names(value: str) -> list[str]:
    """The words of a list field (paths, depends_on): split at commas and spaces, without the marks around them."""
    return [] if value in (NONE, UNKNOWN) else [word.strip("`") for word in re.split(r"[,\s]+", value) if word.strip("`")]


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


def faults(rows: list[tuple[Path, dict]] | None = None) -> list[str]:
    """Everything that is wrong with the tickets as they are on disk."""
    rows = tickets() if rows is None else rows
    old, out = migrated(), []
    open_folder, archive = folders()
    ids = [t.get("id", "") for _, t in rows]
    for path, t in rows:
        name, no = path.name, out.append
        if list(t) != FIELDS:
            no(f"{name}: its fields are not {', '.join(FIELDS)}")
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
        if t["assignee"] == t["reviewer"] and t["assignee"] not in (NONE, UNKNOWN):
            no(f"{name}: {t['assignee']} is both its builder and its reviewer")
        state = t["resume"] if t["status"] in HELD and t["resume"] in ORDER else t["status"]
        past = ORDER.index(state) if state in ORDER else -1
        yes = re.fullmatch(YES, t["owner_yes"])
        if t["owner_yes"] not in (NONE, UNKNOWN) and not (yes and day(yes.group(1))):
            no(f"{name}: owner_yes is not a day and the owner's words")
        if t["needs_owner"] == "yes" and past >= ORDER.index("approved") and t["owner_yes"] == NONE:
            no(f"{name}: it needs the owner's yes and is {t['status']} without one")
        if past >= ORDER.index("implementing") and NONE in (t["assignee"], t["paths"]):
            no(f"{name}: it is {t['status']} without a builder or without its paths")
        if past >= ORDER.index("testing") and t["tests"] == NONE:
            no(f"{name}: it is {t['status']} without its tests")
        if past >= ORDER.index("review") and t["reviewer"] == NONE:
            no(f"{name}: it is {t['status']} without a reviewer")
        for other in names(t["depends_on"]):
            if other not in ids:
                no(f"{name}: it depends on {other}, which is not a ticket")
    building = [(p, t) for p, t in rows if list(t) == FIELDS and t["status"] in ("implementing", "testing")]
    for index, (path, t) in enumerate(building):
        for _, other in building[index + 1:]:
            if in_common(t, other):
                out.append(f"{t['id']} and {other['id']} are both being built and share a path: {in_common(t, other)}")
    out += [f"{ticket_id}: the ticket was migrated and its file is gone" for ticket_id in old if ticket_id not in ids]
    return out


def file_all() -> None:
    """Moves each ticket to where its state says it lives: archive/ once complete or rejected, open/ otherwise."""
    open_folder, archive = folders()
    for path, t in tickets():
        home = archive if t["status"] in CLOSED else open_folder
        if path.parent != home:
            home.mkdir(exist_ok=True)
            path.rename(home / path.name)


def log_line(who: str, text: str) -> str:
    return f"- {today()}, {who}: {text}"


def new(team: str, title: str, seen: int = 1, owner: bool = False, size: str = "small", by: str = "the orchestrator",
        evidence: str = NONE, what: str = "", change: str = "", priority: str = "normal", state: str = "discovered",
        more: dict | None = None, sections: dict | None = None, log: str = "") -> Path:
    if team not in TEAMS:
        raise No(f"'{team}' is not one of the teams: {', '.join(TEAMS)}")
    prefix = TEAMS[team]
    number = 1 + max([int(t["id"].split("-")[1]) for _, t in tickets() if t["team"] == team], default=0)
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
    """Refuses a change that would leave the tickets with a fault they do not have now. Nothing is written before."""
    before = tickets()
    after = [(home, changed) if t["id"] == ticket_id else (p, t) for p, t in before]
    new = [fault for fault in faults(after) if fault not in faults(before)]
    if new:
        raise No(new[0])


def set_field(ticket_id: str, field: str, value: str, by: str = "the orchestrator") -> None:
    if field not in SETTABLE:
        raise No(f"{field} is not set this way: a state with `move`, the owner's yes with `yes`; id and team never change")
    path, t = find(ticket_id)
    if t["status"] in CLOSED and field != "tokens":
        raise No(f"{ticket_id} is {t['status']}: reopen it first (`move {ticket_id} discovered --why ...`)")
    if field == "seen" and not value.strip().isdigit():
        raise No("seen is a number: how many games or checks showed it")
    was, t[field] = t[field], value.strip() or NONE
    refuse_new_faults(ticket_id, t, path)
    body = body_of(path)
    write(path, t, body if field in QUIET else add_to(body, "Log", log_line(by, f"{field} set to '{t[field]}' (it was '{was}').")))


def owner_yes(ticket_id: str, date: str, words: str, by: str = "the orchestrator") -> None:
    path, t = find(ticket_id)
    if not day(date) or date > today():
        raise No(f"'{date}' is not a day up to today ({today()}), written like 2026-12-29")
    if not words.strip() or "\n" in words:
        raise No("the owner's yes is recorded with the owner's own words, on one line")
    if t["status"] in CLOSED:
        raise No(f"{ticket_id} is {t['status']}")
    t["owner_yes"] = f"{date}: {words.strip()}"
    write(path, t, add_to(body_of(path), "Log", log_line(by, f"the owner's yes of {date} recorded: \"{words.strip()}\"")))


def log(ticket_id: str, text: str, by: str = "the orchestrator") -> None:
    path, t = find(ticket_id)
    text = " ".join(text.split())
    if not text:
        raise No("a line in the Log says something")
    write(path, t, add_to(body_of(path), "Log", log_line(by, text)))


def move(ticket_id: str, state: str, by: str = "the orchestrator", why: str = "") -> None:
    """One legal move, with what the state it moves to needs. Refused with the reason otherwise."""
    path, t = find(ticket_id)
    was, why = t["status"], " ".join(why.split())
    legal = MOVES[was] + ([t["resume"]] if was in HELD else [])
    if state not in legal:
        raise No(f"{ticket_id} is {was}: from there it moves to {' or '.join(legal)}, not to {state}")
    if state in NEEDS_WHY and not why:
        raise No(f"a move to {state} says why (--why)")
    body, rows = body_of(path), tickets()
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
        if t["reviewer"] == t["assignee"]:
            raise No(f"{t['reviewer']} built {ticket_id} and cannot be its reviewer")
    t["status"], t["resume"] = state, (was if state in HELD else NONE)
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
                or not fields.get("seen", "1").isdigit()):
            raise No(f"{where}: owner_team, priority, size, needs_owner or seen has a value the tool does not know")
        out.append({"title": title, "fields": fields, "sections": sections, "by": who[0].strip()})
    if not out:
        raise No(f"{path.name} has no proposal: each one starts with a line `## Its title`")
    return out


def propose(path: Path) -> list[Path]:
    """Files every proposal of one file, or none of them: a faulty or repeated proposal refuses the whole file."""
    wanted = proposals(path)
    titles = {t["title"].strip().lower(): t["id"] for _, t in tickets()}
    seen_here = set()
    for proposal in wanted:
        key = proposal["title"].lower()
        if key in titles or key in seen_here:
            raise No(f"the proposal '{proposal['title']}' is already a ticket ({titles.get(key, 'earlier in this file')}): raise its `seen` instead")
        seen_here.add(key)
    made = []
    for proposal in wanted:
        fields, sections = proposal["fields"], proposal["sections"]
        more = {name: fields[name] for name in ("owner_team", "paths", "depends_on", "tests") if name in fields}
        made.append(new(fields["team"], proposal["title"], int(fields.get("seen", 1)), fields.get("needs_owner") == "yes",
                        fields.get("size", "small"), proposal["by"], fields["evidence"],
                        priority=fields.get("priority", "normal"), state="proposed", more=more, sections=sections,
                        log=log_line("the orchestrator", f"filed as proposed from {path.name}.") + "\n"))
    wrong = faults()
    if wrong:  # a proposal that depends on a ticket that is not there, and the like: take the batch back
        for made_path in made:
            made_path.unlink()
        raise No(wrong[0])
    return made


def board() -> None:
    file_all()
    wrong = faults()
    if wrong:
        raise No("\n".join(wrong))
    rows = tickets()
    rank = {name: index for index, name in enumerate([*PRIORITIES, UNKNOWN])}
    out = ["# Board", "", "Written by `python3 agents/tickets/ticket.py board`: do not edit. **Owner** marks tickets that need the "
           "owner's yes; a day beside it says the yes is recorded.", ""]
    for state in BOARD:
        mine = [(p, t) for p, t in rows if t["status"] == state]
        if not mine:
            continue
        out += [f"## {state.capitalize()} ({len(mine)})", "", "| Ticket | Team | Owner team | Title | Priority | Seen | Size | Owner | Builder | Reviewer |",
                "|---|---|---|---|---|---|---|---|---|---|"]
        for path, t in sorted(mine, key=lambda row: (rank[row[1]["priority"]], -int(row[1]["seen"]), row[1]["id"])):
            yes = re.fullmatch(YES, t["owner_yes"])
            owner = ("**yes**" + (f" {yes.group(1)}" if yes else "")) if t["needs_owner"] == "yes" else ""
            who = lambda name: "" if t[name] in (NONE, UNKNOWN) else t[name]  # noqa: E731
            out.append(f"| [{t['id']}]({path.relative_to(HERE).as_posix()}) | {t['team']} | {t['owner_team']} | {t['title']} | "
                       f"{'' if t['priority'] == UNKNOWN else t['priority']} | {t['seen']} | {t['size']} | {owner} | {who('assignee')} | {who('reviewer')} |")
        out.append("")
    (HERE / "BOARD.md").write_text("\n".join(out))
    print(f"{len(rows)} tickets: " + ", ".join(f"{sum(t['status'] == s for _, t in rows)} {s}" for s in BOARD))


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
    m = commands.add_parser("move")
    m.add_argument("id")
    m.add_argument("state", choices=STATES)
    m.add_argument("--why", default="")
    g = commands.add_parser("log")
    g.add_argument("id")
    g.add_argument("text")
    for command in (s, y, m, g):
        command.add_argument("--by", default="the orchestrator")
    commands.add_parser("check")
    commands.add_parser("board")
    a = parser.parse_args(arguments)
    try:
        if a.command == "check":
            wrong = faults()
            print("\n".join(wrong + [f"{len(tickets())} tickets, {len(wrong)} faults"]))
            return 1 if wrong else 0
        if not main_checkout():
            raise No("this is a linked worktree: tickets are written in the main checkout only, by the orchestrator")
        lock = os.open(HERE, os.O_RDONLY)
        fcntl.flock(lock, fcntl.LOCK_EX)  # one writer at a time: two would give out one number
        if a.command == "new":
            print(new(a.team, a.title, a.seen, a.owner, a.size, a.by, a.evidence, priority=a.priority).relative_to(HERE.parent.parent))
        elif a.command == "propose":
            for path in propose(a.file):
                print(path.relative_to(HERE.parent.parent))
        elif a.command == "set":
            set_field(a.id, a.field, a.value, a.by)
        elif a.command == "yes":
            owner_yes(a.id, a.date, a.words, a.by)
        elif a.command == "move":
            move(a.id, a.state, a.by, a.why)
        elif a.command == "log":
            log(a.id, a.text, a.by)
        board()
    except No as why:
        print(f"refused: {why}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
