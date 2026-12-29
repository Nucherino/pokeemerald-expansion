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
"""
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


if __name__ == "__main__":
    docs = documents()
    bad = {doc.relative_to(ROOT): paths for doc in docs if (paths := missing(doc))}
    for doc, paths in bad.items():
        print(f"{doc}: " + ", ".join(paths))
    commands = [f"{doc.relative_to(ROOT)}:{number}: {what}" for doc in docs for number, what in stale(doc)]
    print(*commands, sep="\n", end="\n" if commands else "")
    print(f"{len(docs)} documents checked, {sum(map(len, bad.values()))} missing paths, {len(commands)} stale commands")
    sys.exit(1 if bad or commands else 0)
