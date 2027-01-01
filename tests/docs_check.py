"""Check that the documents name only files that exist, and commands that can run: python3 tests/docs_check.py

Reads every document of the project (not the base project's in docs/expansion, not the tickets) and looks at each
path in a code span and each relative link. A path that starts with one of the top folders must exist, unless it
is build output or a working file that is not in git (GENERATED) or holds a placeholder (NAME, RUN, *, <...>).

Commands: after `python3`, `uv run`, `sh` or `bash` and a script, every `--option` on that line must be written in
the script. The command ends at `|`, `||`, `&&`, `;` or the next command, and a later code span that starts with a
word is another command. `--help` is there in every script that uses argparse. In code, every `make` target must be
in the root Makefile or in app's. A code span that goes on to the next line counts as one line. In a fenced block,
a comment (`#` or `//`) is not read.

Run it after moving, renaming or removing anything, a script's option and a `make` target included. Exit code 1
lists what is wrong.

`--since BASE` does none of these checks. It lists for a reader each line of a document that names a file the commits
from BASE to HEAD changed, removed or renamed, or a folder that holds one, so that those pages are read again. A name
is taken from a code span, a fenced block or a relative link: a path from the root or from the document's folder, in
code also a path of two parts or more from inside `app/`, as the game's documents write it (`src/x.c`; each one that is
there), or a file name that only one file has (a name without a dot only where it is all that the code span or fenced
line holds: `test -d` names no file). A name too long for the disk is a line on stderr, and the list goes on. A folder
counts in code only when written with a `/`, and a top folder (TOP) named alone does not count: something under it
changes with almost every commit. The lines of one page stand together, and the pages that name a changed file come
before those that only name a folder. It writes nothing and ends with 0 whatever it lists, also when the reader of the
list stops early (`| head`), and with 2 when BASE is empty or git cannot compare with it.
"""
import argparse
import errno
import os
import posixpath
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOP = ("app/", "tests/", "agents/", "docs/", "showcase/", ".claude/", ".github/")
GENERATED = re.compile(r"app/(build|pokeemerald)|agents/(runs|mcp/mgba)|agents/results/(batch\.log|keep\.log|sim|summary|album|playthrough_battles|gym_level|shift_history)"
                       r"|tests/play/results|app/src/data/(trainers|map_group_count)")
PLACEHOLDER = re.compile(r"[*<>{}$…]|NAME|RUN|TEAM|TYPE|ROUND")
# A script that is run, with what may stand before it (`uv run --with pillow`, `bash -x`).
SCRIPT = re.compile(r"(?<![\w./-])(?:python3|uv\s+run|sh|bash)(?:\s+--with\s+\S+|\s+-\w+)*\s+([\w./-]+\.(?:py|sh))(?![\w/-])")
# Options after this are not the script's: a pipe or a joined command, or the name of the next command.
COMMAND_END = re.compile(r"&&|\|\||(?<!\S)\|(?!\S)|;(?!\S)|(?<![\w./-])(?:python3|uv|sh|bash|make|git|gh|node|flips)(?=\s)")
COMMENT = re.compile(r"(?<!\S)(?:#|//).*")
OPTION = re.compile(r"(?<![\w-])--[A-Za-z][\w-]*")
MAKE = re.compile(r"(?<![\w./-])make(?=\s)")
WORD = re.compile(r"""(?:[^\s"'`]|"[^"]*"|'[^']*')+""")  # a word of a command line, quotes kept whole


def documents() -> list[Path]:
    files = subprocess.run(["git", "ls-files", "-co", "--exclude-standard", "*.md"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split("\n")
    return [ROOT / f for f in files if f and not f.startswith(("docs/expansion/", "agents/tickets/", "agents/saved_runs/", "agents/results/", "app/tools/", "app/graphics/"))
            or f in ("agents/tickets/README.md",)]


def missing(doc: Path) -> list[str]:
    text, out = doc.read_text(), []
    for span in re.findall(r"`([^`\n]+)`", text):
        for token in span.split():
            token = token.strip("\"'(),;:").rstrip(".")
            if token.startswith(TOP) and not PLACEHOLDER.search(token) and not GENERATED.match(token) and not (ROOT / token).exists():
                out.append(token)
    for link in re.findall(r"\]\(([^)#\s]+)(?:#[^)]*)?\)", text):
        if "://" in link or PLACEHOLDER.search(link):
            continue
        target = (ROOT / link.lstrip("/")) if link.startswith("/") else (doc.parent / link)
        if not target.exists() and not GENERATED.match(str(target.resolve().relative_to(ROOT)) if target.resolve().is_relative_to(ROOT) else ""):
            out.append(link)
    return sorted(set(out))


def lines(text: str):
    """(number, line, in a fenced block). A code span left open takes the lines that close it."""
    number, fenced, start, open_span = 0, False, 0, ""
    for number, line in enumerate(text.split("\n"), 1):
        if line.lstrip().startswith("```"):
            fenced = not fenced
        elif fenced:
            yield number, line, True
            continue
        if not open_span:
            start = number
        open_span += line + "\n"
        if open_span.count("`") % 2 == 0 or not line.strip():
            yield start, open_span, False
            open_span = ""
    if open_span:
        yield start, open_span, False


def make_targets() -> set[str]:
    files = [ROOT / "Makefile", ROOT / "app/Makefile", *(ROOT / "app").glob("*.mk")]  # app/Makefile includes the .mk
    rules = [names for f in files if f.is_file() for names in re.findall(r"^([A-Za-z][\w. -]*?)[ \t]*::?(?![=:])", f.read_text(), re.M)]
    return {name for names in rules for name in names.split()}


def asked_targets(command: str) -> list[tuple[int, str]]:
    """(place, target) for what follows `make`, up to the end of the command."""
    out, value_of = [], ""
    for found in WORD.finditer(command):
        word = found[0]
        if value_of in ("-C", "-f"):
            if value_of == "-f" or word not in ("app", "."):
                return []  # another project's Makefile
        elif value_of == "-j" and word.isdigit():
            pass
        elif not (word.startswith("-") or "=" in word):
            target = word.rstrip(".,:;)")
            if not re.fullmatch(r"[A-Za-z][\w.-]*", target):
                break
            if not target.isupper():  # not a placeholder
                out.append((found.start(), target))
            if target != word:
                break
        value_of = word
    return out


def stale(doc: Path) -> list[tuple[int, str]]:
    out, targets = [], make_targets()
    for number, line, fenced in lines(doc.read_text()):
        def at(place: int) -> int:
            return number + line.count("\n", 0, place)

        if fenced:
            line = COMMENT.sub("", line)
        spans = [] if fenced else list(re.finditer(r"`([^`]+)`", line))
        others = [span for span in spans if re.match(r"\s*\w", span[1])]  # each starts a command of its own
        for command in SCRIPT.finditer(line):
            path = command[1]
            script = next((f for f in (ROOT / path, doc.parent / path) if f.is_file()), None)
            if script is None:
                continue  # a path that is gone is reported as missing
            source, after = script.read_text(), COMMAND_END.search(line, command.end())
            for option in OPTION.finditer(line, command.end(), after.start() if after else len(line)):
                if any(command.end() <= span.start() < option.start() < span.end() for span in others):
                    continue
                if option[0] == "--help" and "ArgumentParser" in source:
                    continue  # argparse adds it itself
                if not option[0][2:].isupper() and not re.search(rf"(?<![\w-]){option[0]}(?![\w-])", source):
                    out.append((at(option.start()), f"{path} has no option {option[0]}"))
        code = [(0, line)] if fenced else [(span.start(1), span[1]) for span in spans]
        for start, text in code:
            for make in MAKE.finditer(text):
                out += [(at(start + make.end() + place), f"no make target {target}")
                        for place, target in asked_targets(text[make.end():]) if target not in targets]
    return out


def git_names(*command: str) -> list[str]:
    done = subprocess.run(["git", command[0], "-z", *command[1:]], cwd=ROOT, capture_output=True, text=True, check=True)
    return [name for name in done.stdout.split("\0") if name]


def named(doc: Path, changed: set[str], folders: set[str], only: dict[str, str]) -> list[tuple[int, str]]:
    """(line, path) for each changed file, or folder of one, that the document names."""
    out, folder = set(), doc.parent.relative_to(ROOT).as_posix()

    def look(number: int, written: str, names: list[str], a_folder: bool) -> None:
        there = False  # the root, the document's folder and app/ may each have the name: each is looked at
        for name in map(posixpath.normpath, names):
            if name in changed:
                out.add((number, name))
            elif a_folder and name in folders:
                out.add((number, name + "/"))
            else:
                try:
                    os.stat(ROOT / name)  # not exists(): from Python 3.14 it says only False to a name too long
                except (OSError, ValueError) as error:
                    if getattr(error, "errno", None) != errno.ENAMETOOLONG:
                        continue
                    print(f"docs_check.py: {doc.relative_to(ROOT)}:{number}: a name too long for the disk", file=sys.stderr)
                    return
            there = True
        if not there and written in only:
            out.add((number, only[written]))

    for number, line, fenced in lines(doc.read_text()):
        def at(place: int) -> int:
            return number + line.count("\n", 0, place)

        code = [(0, line)] if fenced else [(span.start(1), span[1]) for span in re.finditer(r"`([^`]+)`", line)]
        for start, text in code:
            for word in re.finditer(r"\S+", text):
                token = re.sub(r"(:\d+(-\d+)?)+$", "", word[0].strip("\"'()[],;:").rstrip("."))
                if token not in ("", ".", "..", "./", "../"):
                    names = [token, posixpath.join(folder, token)]
                    inside = posixpath.normpath(posixpath.join("app", token))  # `src/x.c` is app/src/x.c
                    if "/" in token.rstrip("/") and inside.startswith("app/"):  # not `data/`, `../README.md`
                        names.append(inside)
                    short = token if "." in token or len(text.split()) == 1 else ""  # `test -d`: a common word
                    look(at(start + word.start()), short, names, "/" in token)
        for link in [] if fenced else re.finditer(r"\]\(([^)#\s]+)(?:#[^)]*)?\)", line):
            if "://" not in link[1]:
                target = link[1].lstrip("/") if link[1].startswith("/") else posixpath.join(folder, link[1])
                look(at(link.start(1)), "", [target], True)
    return sorted(out)


def since(base: str) -> int:
    if not base.strip():  # git would read it as HEAD and find no change
        print("docs_check.py: --since was given an empty base (is the variable set?)", file=sys.stderr)
        return 2
    try:
        changed = set(git_names("diff", "--name-only", "--no-renames", "--end-of-options", f"{base}...HEAD", "--"))
    except subprocess.CalledProcessError:
        print(f"docs_check.py: git cannot compare {base} with HEAD (unknown commit, or no history in common)",
              file=sys.stderr)
        return 2
    folders = {name[:end] for name in changed for end, char in enumerate(name) if char == "/"}
    folders -= {top.rstrip("/") for top in TOP}
    files: dict[str, list[str]] = {}
    for name in changed.union(git_names("ls-files")):
        files.setdefault(posixpath.basename(name), []).append(name)
    only = {short: names[0] for short, names in files.items()
            if len(names) == 1 and names[0] in changed}
    pages = [(doc, found) for doc in documents() if (found := named(doc, changed, folders, only))]
    pages.sort(key=lambda page: all(path.endswith("/") for _, path in page[1]))  # those that name a file first
    try:
        for doc, found in pages:
            for number, path in found:
                print(f"{doc.relative_to(ROOT)}:{number}: {path}")
        print(f"{len(pages)} documents to read: they name what changed since {base}", flush=True)
    except BrokenPipeError:  # the reader stopped early: the rest goes nowhere, or the flush at exit fails too
        os.dup2(os.open(os.devnull, os.O_WRONLY), sys.stdout.fileno())
    return 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Check that the documents name files that exist and commands that can run.")
    parser.add_argument("--since", metavar="BASE", help="only list the documents that name what changed since this commit")
    options = parser.parse_args()
    if options.since is not None:
        sys.exit(since(options.since))
    docs = documents()
    bad = {doc.relative_to(ROOT): paths for doc in docs if (paths := missing(doc))}
    for doc, paths in bad.items():
        print(f"{doc}: " + ", ".join(paths))
    commands = [f"{doc.relative_to(ROOT)}:{number}: {what}" for doc in docs for number, what in stale(doc)]
    print(*commands, sep="\n", end="\n" if commands else "")
    print(f"{len(docs)} documents checked, {sum(map(len, bad.values()))} missing paths, {len(commands)} stale commands")
    sys.exit(1 if bad or commands else 0)
