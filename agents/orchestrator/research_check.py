#!/usr/bin/env python3
"""Checks a proposal round's two lists and what its proposals cite: python3 agents/orchestrator/research_check.py FOLDER

FOLDER is the round's working folder. Read are its sources.csv, its rights.csv and every proposals*.md directly in it;
nothing is written. agents/teams/research.md says what the lists hold and what is asked of them. Exit code 1 with one
line a fault (file, row or line, what); 0 with one line of counts, which also names what was not there.

A missing list or no proposals file yet is no fault by itself: the address a proposal cites and the piece it names for
use have no row then, and that is the fault. An address is compared without a part after `#` and a last `/`.

Not found: an address without http:// or https://, a piece that no line beginning with `uses` and a colon names, what a
proposals file with another name or in a folder below says (a clean run's line names it, when its name holds
"proposal"), and whether a row says what its source says.
"""
import argparse
import csv
import datetime
import re
import sys
import unicodedata
from pathlib import Path
from urllib.parse import urlsplit

YES_NO = ("yes", "no")
# The lists' columns, in the guide's order, each with what its cell may hold: a text that must be there, one that may be
# empty, an address, a day, or one of a few words. `checked_on` is needed only where `checked` is yes.
TEXT, FREE, ADDRESS, DAY, DAY_IF_CHECKED = "text", "free", "address", "day", "day if checked"
LISTS = {
    "sources.csv": {"team": TEXT, "title": TEXT, "url": ADDRESS, "maker": TEXT, "dated": FREE, "read_on": DAY,
                    "how_read": ("direct", "search"), "first_hand": YES_NO, "used_for": FREE, "players_say": FREE, "limits": FREE},
    "rights.csv": {"team": TEXT, "piece": TEXT, "maker": TEXT, "source_url": ADDRESS, "license": TEXT, "may_change": YES_NO,
                   "may_pass_on": YES_NO, "credit_asked": FREE, "limits": FREE, "checked": YES_NO, "checked_on": DAY_IF_CHECKED},
}
THREE = ("checked", "may_change", "may_pass_on")
ADDRESS_IN_ROW = re.compile(r"""https?://[^\s<>"|]+""", re.IGNORECASE)
CITED = re.compile(r"""https?://[^\s<>"|`\u2018\u201c\u201d]+""", re.IGNORECASE)  # in prose also ends at code and quote marks
COLON = r"[:\uff1a\ufe55\ua789]"
# A `uses:` line, also dressed as a heading, quote, list (numbered or lettered), checkbox, table cell, bold or code.
USES = re.compile(rf"(?:[\s>#*_`|+~-]|(?:\d+|[ivxl]{{2,}}|[a-z])[.)]|\[[ x]?\])*uses[\s*_`~]*{COLON}(.*)", re.IGNORECASE)
BESIDE_THE_WORD = re.compile(r"<[^<>]*>|\([^()]*\)")  # an HTML tag or a remark, taken out before LIKE_USES looks
# Begins like a `uses:` line, or a table row of it, in a way USES cannot read: a fault, so that no piece goes unchecked
# without a word.
LIKE_USES = re.compile(rf"[\W\d_]*uses(?![^\W_])[\W_]*(?:{COLON}|\|)", re.IGNORECASE)
AROUND_A_PIECE = " `'\"*_|~\u2018\u2019\u201c\u201d[],;:"


def one_line(text: str) -> str:
    """A cell comes from a web page's words and may hold line ends or control codes."""
    return "".join(c for c in " ".join(text.split()) if c.isprintable())


def piece_name(text: str) -> str:
    """One form for a row's cell and a `uses:` line, so that marks around a name do not make it another piece."""
    name, before = one_line(unicodedata.normalize("NFC", text)), None
    while name != before:
        name, before = name.strip(AROUND_A_PIECE).rstrip("."), name
    return name


def trimmed(address: str) -> str:
    """The address without the sentence's or the link's marks that follow it."""
    opened: list[int] = []
    for at, sign in enumerate(address):
        if sign == "[":
            opened.append(at)
        elif sign == "]":
            if not opened:
                address = address[:at]
                break
            opened.pop()
    if opened:
        address = address[:opened[0]]
    while address:
        last = address[-1]
        unopened = last in ")}" and address.count(last) > address.count("({"[")}".index(last)])
        if last not in ".,;:!?*'\u2019" and not unopened:
            break
        address = address[:-1]
    return address


def addresses(line: str):
    """Every address of a line of prose. The search goes on where one was cut, so that a second one joined to it by
    a link's brackets is not thrown away with the rest."""
    at = 0
    while found := CITED.search(line, at):
        address = trimmed(found.group())
        yield address
        at = found.start() + len(address)


def same_page(address: str) -> str:
    parts = urlsplit(trimmed(address))
    return f"{parts.scheme.lower()}://{parts.netloc.lower()}{parts.path.rstrip('/')}" + (f"?{parts.query}" if parts.query else "")


def plain_address(text: str) -> bool:
    try:
        return bool(ADDRESS_IN_ROW.fullmatch(text)) and bool(urlsplit(text).netloc)
    except ValueError:  # a host with signs that only look like a dot or a slash
        return False


def cell_fault(column: str, kind, row: dict[str, str]) -> str | None:
    value = row[column]
    if not value:
        if kind == FREE or (kind == DAY_IF_CHECKED and row.get("checked") != "yes"):
            return None
        return f"no `{column}`"
    shown = f"`{column}` is '{one_line(value)}'"
    if isinstance(kind, tuple):
        return None if value in kind else f"{shown}, not {' or '.join(kind)}"
    if kind == ADDRESS and not plain_address(value):
        return f"{shown}, not a plain http(s) address"
    if kind in (DAY, DAY_IF_CHECKED):
        try:
            day = datetime.date.fromisoformat(value) if re.fullmatch(r"\d{4}-\d{2}-\d{2}", value) else None
        except ValueError:
            day = None
        if day is None:
            return f"{shown}, not a day like 2026-12-31"
        if day > datetime.date.today():
            return f"{shown}, after today"
    return None


def read_list(path: Path, faults: list[str]) -> list[tuple[int, dict[str, str]]]:
    """The list's rows with the line each ends on; what is wrong with them goes to `faults`."""
    columns = LISTS[path.name]
    rows: list[tuple[int, dict[str, str]]] = []
    try:
        with path.open(encoding="utf-8-sig", newline="") as handle:
            reader = csv.reader(handle, strict=True)
            header = [name.strip() for name in next(reader, [])]
            faults += [f"{path.name} row 1: no column `{name}`" for name in columns if name not in header]
            faults += [f"{path.name} row 1: unknown column `{one_line(name)}`" for name in header if name not in columns]
            faults += [f"{path.name} row 1: column `{name}` twice" for name in columns if header.count(name) > 1]
            for cells in reader:
                if not any(cell.strip() for cell in cells):
                    continue
                if len(cells) != len(header):
                    faults.append(f"{path.name} row {reader.line_num}: {len(cells)} cells under {len(header)} columns")
                row = {name: cell.strip() for name, cell in zip(header, cells + [""] * len(header))}
                rows.append((reader.line_num, row))
                for name, kind in columns.items():
                    wrong = cell_fault(name, kind, row) if name in row else None
                    if wrong:
                        faults.append(f"{path.name} row {reader.line_num}: {wrong}")
    except (OSError, UnicodeDecodeError, csv.Error) as error:
        faults.append(f"{path.name}: cannot be read ({one_line(str(error))})")
    return rows


def check(folder: Path) -> tuple[list[str], str]:
    """The faults of one round's folder, and the line of counts for a clean one."""
    faults: list[str] = []
    lists = {name: read_list(folder / name, faults) if (folder / name).exists() else [] for name in LISTS}
    listed = set()
    for name, column in (("sources.csv", "url"), ("rights.csv", "source_url")):
        listed |= {same_page(row[column]) for _, row in lists[name] if plain_address(row.get(column, ""))}
    pieces: dict[str, list[tuple[int, dict[str, str]]]] = {}
    for number, row in lists["rights.csv"]:
        pieces.setdefault(piece_name(row.get("piece", "")).casefold(), []).append((number, row))

    proposals = sorted(folder.glob("proposals*.md"))
    cited, used = set(), set()
    for path in proposals:
        try:
            lines = path.read_text(encoding="utf-8-sig").splitlines()
        except (OSError, UnicodeDecodeError) as error:
            faults.append(f"{path.name}: cannot be read ({one_line(str(error))})")
            continue
        for number, line in enumerate(lines, 1):
            where = f"{path.name} line {number}"
            for address in addresses(line):
                if not plain_address(address):
                    continue
                cited.add(same_page(address))
                if same_page(address) not in listed:
                    faults.append(f"{where}: {one_line(address)} has no row in sources.csv or rights.csv")
            named = USES.match(line)
            if not named:
                if LIKE_USES.match(BESIDE_THE_WORD.sub(" ", line)):
                    faults.append(f"{where}: '{one_line(line)}' is not read; write `uses: PIECE` in plain text")
                continue
            piece = piece_name(named.group(1))
            if not piece:
                faults.append(f"{where}: `uses:` names no piece")
                continue
            used.add(piece.casefold())
            if piece.casefold() not in pieces:
                faults.append(f"{where}: uses '{piece}', which has no row in rights.csv")
            # Every row of the piece: a second reader's `no` is not outvoted by a `yes`.
            for row_number, row in pieces.get(piece.casefold(), []):
                lacking = [name for name in THREE if row.get(name) != "yes"]
                if lacking:
                    faults.append(f"{where}: uses '{piece}', but rights.csv row {row_number} does not say yes to {', '.join(lacking)}")

    absent = [name for name in LISTS if not (folder / name).exists()] + ([] if proposals else ["proposals*.md"])
    counts = (f"OK: rows in sources.csv: {len(lists['sources.csv'])}, in rights.csv: {len(lists['rights.csv'])}; proposals files: "
              f"{len(proposals)}, addresses cited: {len(cited)}, pieces for use: {len(used)}; not there: {', '.join(absent) or 'nothing'}")
    unread = [one_line(path.name) for path in sorted(folder.iterdir()) if "proposal" in path.name.lower() and path not in proposals]
    return faults, counts + (f"; not read: {', '.join(unread)}" if unread else "")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("folder", type=Path, help="the round's working folder, agents/work/ROUND")
    args = parser.parse_args(argv)
    if not args.folder.is_dir():
        parser.error(f"{args.folder} is not a folder")
    faults, counts = check(args.folder)
    print("\n".join(faults) if faults else counts)
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())
