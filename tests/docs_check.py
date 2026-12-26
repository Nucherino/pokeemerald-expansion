"""Check that the documents name only files that exist: python3 tests/docs_check.py

Reads every document of the project (not the base project's in docs/expansion, not the tickets) and looks at each
path in a code span and each relative link. A path that starts with one of the top folders must exist, unless it
is build output or a working file that is not in git (GENERATED) or holds a placeholder (NAME, RUN, *, <...>).
Run it after moving, renaming or removing anything. Exit code 1 lists what is missing.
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


if __name__ == "__main__":
    bad = {doc.relative_to(ROOT): paths for doc in documents() if (paths := missing(doc))}
    for doc, paths in bad.items():
        print(f"{doc}: " + ", ".join(paths))
    print(f"{len(documents())} documents checked, {sum(map(len, bad.values()))} missing paths")
    sys.exit(1 if bad else 0)
