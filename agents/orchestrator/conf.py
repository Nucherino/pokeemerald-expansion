"""Reads the settings files in agents/config/: a small, strict part of YAML, with nothing to install.

    from conf import load        load(path) -> dict or list
    python3 agents/orchestrator/conf.py FILE     prints the file as JSON, or the line that cannot be read

What a settings file may hold: mappings and lists by indentation (two spaces a level), `- ` items, `key: value`,
`[a, b]` lists of plain values, whole numbers and decimals written plainly (12, -3, 0.85), true and false, null,
texts ('single' or "double" quoted, or plain), and `#` comments. A plain text or key starts with a letter (or with
`.` or `/` and then a letter) and holds only letters, digits, spaces and `_ . / * -`; anything else goes in quotes.
Everything else is refused with its line number, so that no other YAML reader reads a file differently: tabs,
anchors, `{}` mappings, a list inside a list item, text over several lines, a key twice, and every plain value
another reader could take for something else (yes, no, on, off, True, a date, 1_000, +1, 0b11, a bare `-`).
tests/test_conf.py reads each file in agents/config/, and a list of awkward lines, with PyYAML too where that is
installed: this reader must refuse or agree.
"""
import json
import re
import sys
from pathlib import Path

KEY = re.compile(r"""("(?:[^"\\]|\\.)*"|'(?:[^']|'')*'|[A-Za-z0-9_./*-][^:#'"]*?):(?:\s+(.*))?$""")
PLAIN = re.compile(r"(?:[A-Za-z]|[./]+[A-Za-z])[A-Za-z0-9_./ *-]*")  # a text or a key that needs no quotes
OTHER_MEANING = re.compile(r"(?i)(yes|no|on|off|y|n|true|false|null|\.inf|\.nan)$")  # what YAML readers turn into something else
DEPTH = 40  # levels of indentation; nothing real comes near
# Control characters (a tab has its own message), the no-break space and the line and paragraph marks: readers of YAML
# do not agree on which of these end a line or count as a space, so a file with one is not read at all.
ODD = re.compile("[\x00-\x08\x0b-\x1f\x7f-\xa0\u2028\u2029\ufeff]")


class ConfError(ValueError):
    pass


def scalar(text: str, where: str):
    if text.startswith('"'):
        try:
            value = json.loads(text)
        except ValueError:
            raise ConfError(f"{where}: a double-quoted text that cannot be read: {text}") from None
        if not isinstance(value, str):
            raise ConfError(f"{where}: not a text: {text}")
        return value
    if text.startswith("'"):
        if len(text) < 2 or not text.endswith("'") or re.search(r"(?<!')'(?!')", text[1:-1].replace("''", "")):
            raise ConfError(f"{where}: a single-quoted text that cannot be read: {text}")
        return text[1:-1].replace("''", "'")
    if text.startswith("["):
        if not text.endswith("]"):
            raise ConfError(f"{where}: a list in brackets must end on its line: {text}")
        inside = text[1:-1].strip()
        items = [item.strip() for item in re.findall(r"""\s*("(?:[^"\\]|\\.)*"|'(?:[^']|'')*'|[^,\[\]{}]+)\s*(?:,|$)""", inside)]
        if ", ".join(items).replace(" ", "") != inside.replace(" ", "") or any(not item for item in items):
            raise ConfError(f"{where}: a list in brackets holds plain values with commas between them: {text}")
        return [scalar(item, where) for item in items]
    if text in ("true", "false"):
        return text == "true"
    if text in ("null", "~"):
        return None
    if re.fullmatch(r"-?(0|[1-9]\d{0,14})", text):
        return int(text)
    if re.fullmatch(r"-?(0|[1-9]\d{0,14})\.\d{1,15}", text):
        return float(text)
    if not PLAIN.fullmatch(text) or OTHER_MEANING.match(text):
        raise ConfError(f"{where}: put this value in quotes, or it is not read the same everywhere: {text}")
    return text


def lines_of(text: str, name: str) -> list[tuple[int, str, str]]:
    """(indent, text, where) of each line that says something."""
    out = []
    for number, line in enumerate(text.split("\n"), 1):
        where = f"{name}, line {number}"
        if "\t" in line:
            raise ConfError(f"{where}: a tab")
        said = re.match(r"""((?:"(?:[^"\\]|\\.)*"|'(?:[^']|'')*'|[^#'"]|(?<=\S)#)*)""", line)[1]
        if line[len(said):] and not line[len(said):].startswith("#"):
            raise ConfError(f"{where}: a quote that does not end: {line.strip()}")
        said = said.rstrip()
        if not said.strip():
            continue
        indent = len(said) - len(said.lstrip(" "))
        if indent % 2 or indent > 2 * DEPTH:
            raise ConfError(f"{where}: indented by {indent} spaces, not by twos" if indent % 2 else f"{where}: more than {DEPTH} levels deep")
        out.append((indent, said.strip(), where))
    return out


def under(lines: list, at: int, indent: int):
    """The block that stands under a key or a `-`, at its own deeper indent. Nothing may be left at that indent."""
    value, after = block(lines, at, lines[at][0])
    if lines[at][0] > indent and after < len(lines) and lines[after][0] == lines[at][0]:
        raise ConfError(f"{lines[after][2]}: a key in the middle of a list")
    return value, after


def block(lines: list, at: int, indent: int):
    """The mapping or list that starts at lines[at] with this indent, and the index after it."""
    if lines[at][1] == "-" or lines[at][1].startswith("- "):
        items = []
        while at < len(lines) and lines[at][0] == indent and (lines[at][1] == "-" or lines[at][1].startswith("- ")):
            _, said, where = lines[at]
            rest = said[1:].strip()
            if not rest:
                if at + 1 >= len(lines) or lines[at + 1][0] <= indent:
                    raise ConfError(f"{where}: an item with nothing in it")
                value, at = under(lines, at + 1, indent)
            elif KEY.match(rest) and not rest.startswith("["):
                lines[at] = (indent + 2, rest, where)  # `- key: value` starts a mapping whose keys stand under `key`
                value, at = block(lines, at, indent + 2)
            else:
                value, at = scalar(rest, where), at + 1
            items.append(value)
        return items, at
    mapping = {}
    while at < len(lines) and lines[at][0] == indent:
        _, said, where = lines[at]
        found = KEY.match(said)
        if not found or said.startswith("- ") or said == "-":
            raise ConfError(f"{where}: neither `key: value` nor `- item`: {said}")
        key = scalar(found[1], where) if found[1][0] in "'\"" else found[1].strip()
        if found[1][0] not in "'\"" and (not PLAIN.fullmatch(key) or OTHER_MEANING.match(key)):
            raise ConfError(f"{where}: put this key in quotes, or it is not read the same everywhere: {key}")
        if key in mapping:
            raise ConfError(f"{where}: the key {key!r} twice")
        at += 1
        if found[2]:
            mapping[key] = scalar(found[2].strip(), where)
        elif at < len(lines) and (lines[at][0] > indent or (lines[at][0] == indent and lines[at][1].startswith("- "))):
            mapping[key], at = under(lines, at, indent)
        else:
            mapping[key] = None
    if at < len(lines) and lines[at][0] > indent:
        raise ConfError(f"{lines[at][2]}: indented deeper than what it stands under")
    return mapping, at


def loads(text: str, name: str = "text"):
    try:
        return read_all(text, name)
    except RecursionError:
        raise ConfError(f"{name}: too deep to read") from None


def read_all(text: str, name: str):
    if odd := ODD.search(text):  # what one reader takes for a line's end or a space and another does not
        raise ConfError(f"{name}, line {text.count(chr(10), 0, odd.start()) + 1}: a character that is not plain text (U+{ord(odd[0]):04X})")
    lines = lines_of(text, name)
    if not lines:
        return {}
    if lines[0][0]:
        raise ConfError(f"{lines[0][2]}: the first line is indented")
    value, at = block(lines, 0, 0)
    if at < len(lines):
        raise ConfError(f"{lines[at][2]}: " + ("a key in the middle of a list" if isinstance(value, list) else f"cannot be read here: {lines[at][1]}"))
    return value


def load(path) -> dict | list:
    path = Path(path)
    try:
        return loads(path.read_text(encoding="utf-8"), path.name)
    except UnicodeDecodeError:
        raise ConfError(f"{path.name}: not text in UTF-8") from None


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__.split("\n\n")[1])
    try:
        print(json.dumps(load(sys.argv[1]), indent=1))
    except ConfError as error:
        sys.exit(str(error))
