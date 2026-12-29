"""The migration of Dec 29, 2026: every ticket from the old form (ten fields, six states) to the new one.

    python3 agents/tickets/migrate.py            says what it would do, and writes nothing
    python3 agents/tickets/migrate.py --write    does it; a second run finds no ticket in the old form

Kept as the record of how the tickets were carried over. What it does to one ticket:

- the ten old fields keep their values, letter for letter; the text under the header is not touched;
- the state is renamed: open to discovered, approved to approved, building to implementing, review to review,
  done to complete, dropped to rejected;
- `owner_team` is the team that owns the old ticket's lens (`LENS` in ticket.py);
- `paths` is the ticket's own "Paths" section where it has one;
- everything else the old form never recorded is written `unknown`, not guessed: the priority, what the ticket
  depended on, who built and who reviewed it, which tests it needed, and the day of the owner's yes where one was
  needed (a ticket's Log often says; the field did not exist);
- one line in migration.tsv: the id, the old status, the new state. Only a ticket listed there may say `unknown`.

Tickets that are not closed move to open/. Nothing is deleted.
"""
import sys
from pathlib import Path

import ticket

OLD_FIELDS = ["id", "team", "title", "status", "needs_owner", "size", "seen", "found_by", "evidence", "tokens"]
STATE = {"open": "discovered", "approved": "approved", "building": "implementing", "review": "review", "done": "complete", "dropped": "rejected"}


def new_header(old: dict, body: str) -> dict:
    unknown = ticket.UNKNOWN
    paths = " ".join(ticket.section(body, "Paths").split())
    return {"id": old["id"], "team": old["team"], "owner_team": ticket.LENS[old["team"]], "title": old["title"],
            "status": STATE[old["status"]], "resume": ticket.NONE, "priority": unknown, "needs_owner": old["needs_owner"],
            "owner_yes": unknown if old["needs_owner"] == "yes" else ticket.NONE, "size": old["size"], "seen": old["seen"],
            "found_by": old["found_by"], "evidence": old["evidence"], "depends_on": unknown, "paths": paths or unknown,
            "assignee": unknown, "reviewer": unknown, "tests": unknown, "tokens": old["tokens"]}


def plan() -> tuple[list[tuple[Path, dict, dict, str]], int]:
    """(path, old header, new header, body) of every ticket still in the old form, and how many are in the new one."""
    todo, already = [], 0
    for path, header in ticket.tickets():
        if list(header) == ticket.FIELDS:
            already += 1
            continue
        if list(header) != OLD_FIELDS or header["status"] not in STATE or header["team"] not in ticket.LENS:
            sys.exit(f"{path.name}: neither the old form nor the new one; nothing was changed")
        body = ticket.body_of(path)
        todo.append((path, header, new_header(header, body), body))
    return todo, already


def main() -> int:
    todo, already = plan()
    table = ticket.HERE / "migration.tsv"
    print(f"{len(todo)} tickets in the old form, {already} in the new one")
    for state in STATE.values():
        count = sum(new["status"] == state for _, _, new, _ in todo)
        if count:
            print(f"  {count} to {state}")
    if "--write" not in sys.argv[1:]:
        print("nothing written (give --write)")
        return 0
    if not ticket.main_checkout():
        sys.exit("this is a linked worktree: tickets are written in the main checkout only")
    rows = table.read_text() if table.exists() else "id\told status\tnew state\n"
    for path, old, new, body in todo:
        ticket.write(path, new, body)
        assert ticket.body_of(path) == body and all(new[name] == old[name] for name in OLD_FIELDS if name != "status"), path.name
        rows += f"{old['id']}\t{old['status']}\t{new['status']}\n"
    table.write_text(rows)
    ticket.board()
    return 0


if __name__ == "__main__":
    sys.exit(main())
