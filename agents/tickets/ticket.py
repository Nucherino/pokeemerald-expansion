"""The teams' tickets, one small file each: those still to do in this folder, those done or dropped in archive/.

    python3 agents/tickets/ticket.py new TEAM "Title" [--seen N] [--owner] [--size hard] [--by WHO]
    python3 agents/tickets/ticket.py set ID status building        (any field: status, size, needs_owner, tokens, ...)
    python3 agents/tickets/ticket.py board                         (rewrites BOARD.md, checks every ticket, files the closed ones)

README.md in this folder says what the fields mean and who may move a ticket where.
"""
import argparse
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ARCHIVE = HERE / "archive"
TEAMS = {"balance": "BAL", "bugs": "BUG", "ui": "UI", "text": "TXT", "animation": "ANI", "sprites": "SPR", "docs": "DOC",
         "tools": "TLS", "release": "REL"}
STATUSES = ["review", "building", "approved", "open", "done", "dropped"]  # the board's order: what needs someone first
CLOSED = ["done", "dropped"]  # these live in archive/, so the folder shows what is still to do
SIZES = ["small", "normal", "hard"]
FIELDS = ["id", "team", "title", "status", "needs_owner", "size", "seen", "found_by", "evidence", "tokens"]


def read(path: Path) -> dict:
    head = path.read_text().split("---\n")[1]
    return dict(line.split(": ", 1) for line in head.strip().split("\n"))


def write(path: Path, fields: dict, body: str) -> None:
    path.write_text("---\n" + "".join(f"{k}: {fields[k]}\n" for k in FIELDS) + "---\n" + body)


def tickets() -> list[tuple[Path, dict]]:
    return [(p, read(p)) for p in sorted([*HERE.glob("[A-Z]*-[0-9]*.md"), *ARCHIVE.glob("[A-Z]*-[0-9]*.md")], key=lambda p: p.name)]


def file_closed() -> None:
    """Moves each ticket to where its status says it lives: archive/ once done or dropped, this folder otherwise."""
    for path, t in tickets():
        home = ARCHIVE if t["status"] in CLOSED else HERE
        if path.parent != home:
            home.mkdir(exist_ok=True)
            path.rename(home / path.name)


def check() -> None:
    for path, t in tickets():
        assert list(t) == FIELDS, f"{path.name}: fields must be {FIELDS}"
        assert path.name.startswith(t["id"] + "-") and t["id"].split("-")[0] == TEAMS.get(t["team"]), f"{path.name}: id or team"
        assert t["status"] in STATUSES and t["size"] in SIZES and t["needs_owner"] in ("yes", "no"), f"{path.name}: status, size or needs_owner"


def new(team: str, title: str, seen: int = 1, owner: bool = False, size: str = "small", by: str = "the orchestrator", evidence: str = "none",
        what: str = "", change: str = "") -> Path:
    prefix = TEAMS[team]
    number = 1 + max([int(t["id"].split("-")[1]) for _, t in tickets() if t["team"] == team], default=0)
    slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")[:40].rstrip("-")
    path = HERE / f"{prefix}-{number:03}-{slug}.md"
    fields = {"id": f"{prefix}-{number:03}", "team": team, "title": title, "status": "open", "needs_owner": "yes" if owner else "no",
              "size": size, "seen": seen, "found_by": by, "evidence": evidence, "tokens": 0}
    write(path, fields, f"\n## What\n{what}\n\n## Proposed change\n{change}\n\n## Log\n")
    return path


def board() -> None:
    check()
    file_closed()
    rows = tickets()
    out = ["# Board", "", "Written by `python3 agents/tickets/ticket.py board`: do not edit. **Owner** marks tickets that wait for the owner's yes.", ""]
    for status in STATUSES:
        mine = [t for _, t in rows if t["status"] == status]
        if not mine:
            continue
        out += [f"## {status.capitalize()} ({len(mine)})", "", "| Ticket | Team | Title | Seen | Size | Owner |", "|---|---|---|---|---|---|"]
        for t in sorted(mine, key=lambda t: (-int(t["seen"]), t["id"])):
            file = next(p for p, u in rows if u["id"] == t["id"]).relative_to(HERE).as_posix()
            out.append(f"| [{t['id']}]({file}) | {t['team']} | {t['title']} | {t['seen']} | {t['size']} | {'**yes**' if t['needs_owner'] == 'yes' else ''} |")
        out.append("")
    (HERE / "BOARD.md").write_text("\n".join(out))
    print(f"{len(rows)} tickets: " + ", ".join(f"{sum(t['status'] == s for _, t in rows)} {s}" for s in STATUSES))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    n = commands.add_parser("new")
    n.add_argument("team", choices=TEAMS)
    n.add_argument("title")
    n.add_argument("--seen", type=int, default=1)
    n.add_argument("--owner", action="store_true")
    n.add_argument("--size", choices=SIZES, default="small")
    n.add_argument("--by", default="the orchestrator")
    n.add_argument("--evidence", default="none")
    s = commands.add_parser("set")
    s.add_argument("id")
    s.add_argument("field", choices=FIELDS[2:])
    s.add_argument("value")
    commands.add_parser("board")
    a = parser.parse_args()
    if a.command == "new":
        print(new(a.team, a.title, a.seen, a.owner, a.size, a.by, a.evidence).relative_to(HERE.parent.parent))
    elif a.command == "set":
        path = next(p for p, t in tickets() if t["id"] == a.id)
        fields = read(path)
        fields[a.field] = a.value
        write(path, fields, path.read_text().split("---\n", 2)[2])
    board()
