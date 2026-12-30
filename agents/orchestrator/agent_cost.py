#!/usr/bin/env python3
"""What this session cost, its own turns and each agent's, read from the transcripts the runtime leaves on the machine.

    python3 agents/orchestrator/agent_cost.py [FOLDER ...] [--session FILE] [--by-ticket] [--json] [--marks]

FOLDER is the transcript folder of one workflow run, or the session's folder of agents with the workflow
runs under it: every `agent-ID.jsonl` in it or below it is one transcript, and `agent-ID.meta.json` beside it
holds the label its agent was started with. A transcript is not an agent: an agent that is asked again gets one more.
A transcript reached twice (a folder given twice, or a folder and one above it) is counted once. One row per
transcript, in the order they started: its label, its role, the model the runtime recorded for its messages,
the number of messages, the four kinds of tokens, and the weighted sum the allowance counts (input 1,
cache write 1.25, cache read 0.1, output 5, as agents/players/playthrough.py weights a game).

Under the sum stands a line for each model's family (sonnet, opus, haiku, fable, other) with its tokens: the
weighted sum does not tell one model's tokens from another's, and nothing here is turned into money. A row whose
messages are of more than one family has its parts below it in the same way. With --json every row carries its
parts under "models". The model column names every model recorded for a row's messages, also one whose messages
were all counted in another row; the parts hold only what the row counts.

A message is counted once in the whole count, by its id, whatever number of files hold it: an agent that is asked
again gets a second transcript that repeats the messages of the first. The file read first keeps it: the --session
file, then the agents' transcripts in the order of their full paths, however the folders are given. It keeps it with
its own numbers (those it wrote last for that id), also where a later file's are larger: the copies are not compared.
So one of such an agent's two rows holds only what the other does not, and may stand at 0 messages. The line `all`
ends with how many repeated messages in how many files were left out, when there are any; with --json a note says
it. A message without an id is always counted.

--session FILE is the session's own transcript: the orchestrator's turns, which no agent's transcript
holds. Its messages are counted as an agent's are, in one row `orchestrator`. FILE and the session's folder of
agents together give the whole session; --by-ticket keeps that row apart, as no agent and no ticket's. It is
given once, and a FILE that is also one of the transcripts in a FOLDER refuses the count.

--marks prints the total of the rows against spending.marks of agents/config/resources.yaml: the marks passed,
the next one and how far it is. Where tokens were written to the one-hour cache, the total held against the marks
counts them at 2, as the plan does, and the line says so: the rows keep 1.25. With --json that line goes to the
error stream, and the rows stay plain JSON.

--by-ticket adds up the rows whose label names one ticket's id (`build:TLS-088`, `review:TLS-088`). Its column
`agents` counts transcripts, not agents (one that was asked again counts once for each); the session's own row
counts as none. A label that names no ticket goes to the row `(no ticket)`. A label that names several is not
shared out: it gets a row of its own, `(several: ...)`, also where it names them in a short form: a range
(`TLS-097..106`, `TLS-097-099`) or a list (`TLS-097, 098`, `TLS-097/098`, `+`, `&`, `and`), its further numbers in
three digits. Where a label goes on to a number in a way that is not read, it goes to the row `(not shared out)`,
no ticket's, whatever else it names.
Not read means: a range that runs backwards or ends where it starts (`TLS-097-097`); two dots, or `…`, before a
number or an id that cannot end a range, which takes three digits, the same letters before them or none
(`TLS-097..9`, `TLS-097..BUG-004`); and, before three digits, an arrow (`->`, `→`), a bar, a semicolon, `~` or a
long dash (`—`), with spaces or without, a hyphen or an en dash with a space on each side (`TLS-097 - 099`), or
`to`, `through` or `thru` between spaces (`TLS-097 to 099`) (JOINED). Any other word or sign before a further
number (`TLS-097 or 098`, `TLS-097 (098)`, `TLS-097 -099`) is not looked at, and nor is the number:
`TLS-097 or 098` is booked to TLS-097 alone.

Count a run after it has ended. A transcript whose last line is cut short refuses the whole count; one
written in the last two minutes is counted, with a note that its numbers may not be final, and so is one
whose last message is a tool call that has no result yet: its agent may be waiting on it.

Nothing that names the session, an agent or the machine is printed, not in a fault's message either: the
rows go into tickets and into agents/results/rounds.md, and the repository is public. A label is written
by whoever started the agent. What looks like a folder of the machine, an id or an address is masked in
it; the rest is its writer's words and is printed as it is, so no name belongs in a label.

A fault (no folder, no transcript, a folder, a transcript or a label file that cannot be read) ends the
script with 1, says which kind it was and counts nothing. Numbers that are missing are never filled in: a transcript
that holds no message with usage stands there with 0 messages, and a note says how many such there are.
"""
import argparse
import json
import os
import pathlib
import re
import sys
import time

import conf

WEIGHTS = {"input_tokens": 1, "cache_creation_input_tokens": 1.25, "cache_read_input_tokens": 0.1, "output_tokens": 5}
KINDS = list(WEIGHTS)
COUNTS = ["messages", *KINDS, "weighted"]
FAMILIES = ["sonnet", "opus", "haiku", "fable", "other"]  # a model's family: the lines under the sum
TICKETS = pathlib.Path(__file__).resolve().parent.parent / "tickets"
FRESH = 120  # seconds: a transcript written this recently may belong to a run that is still going
MARKS_FILE = pathlib.Path(__file__).resolve().parent.parent / "config" / "resources.yaml"
ORCHESTRATOR = "orchestrator"  # the label and the role of the session's own row


class Fault(Exception):
    """A fault with a fixed sentence: never the system's own message, which names files."""


def prefixes(folder: pathlib.Path = TICKETS) -> list:
    """The letters ticket ids begin with, from the tickets that exist (BAL, BUG, DOC, TLS, ...)."""
    try:
        return sorted({name.split("-")[0] for name in (path.name for path in folder.rglob("*.md"))
                       if re.match(r"[A-Z]{2,4}-\d{3}-", name)})
    except OSError:
        return []


def ticket_pattern(known: list) -> re.Pattern:
    letters = "|".join(map(re.escape, known)) if known else "[A-Z]{2,4}"
    return re.compile(rf"(?<![A-Za-z0-9])(?:{letters})-\d{{3}}(?!\d)")


# The short forms in which a label goes on from one ticket's id to the next number.
ENDS = r"(?![A-Za-z0-9_%]|\.\d)"  # what follows a ticket's number: no more of a word or of a figure
DOTS = re.compile(r"\s*(?:\.{2,}|…)\s*(?=\d|[A-Z]{2,4}-\d)")  # two dots before something numbered
JOINED = re.compile(r"(?:(?P<to>[-–])"                                       # TLS-097-099
                    r"|(?P<and>\s*[,/+&]\s*(?:and\s+)?|\s+and\s+)"           # TLS-097, 098
                    r"|\s*(?:->|→|[|;~—])\s*|\s+(?:to|through|thru|[-–])\s+)"    # not read
                    r"(?P<number>\d{3})" + ENDS)


def named(label: str, pattern: re.Pattern) -> tuple:
    """(the ids a label names, in full or in a short form; False if it goes on in a way that is not read)."""
    ids = set()
    for found in pattern.finditer(label):
        letters, number = found.group().split("-")
        ids.add(found.group())
        last, at = int(number), found.end()
        while True:
            dots = DOTS.match(label, at)
            more = None if dots else JOINED.match(label, at)
            if dots:
                end = re.compile(rf"(?:{letters}-)?(?P<number>\d{{3}}){ENDS}").match(label, dots.end())
            elif more:
                end = more
            else:
                break
            if not end or (more and not (more["to"] or more["and"])):
                return ids, False
            number, spans = int(end["number"]), bool(dots or more["to"])
            if spans and number <= last:
                return ids, False
            ids.update(f"{letters}-{each:03}" for each in range(last + 1 if spans else number, number + 1))
            last, at = number, end.end()
    return ids, True


def plain(text) -> str:
    """A label or a model's name, fit to print: one line; folders of the machine, ids and addresses masked;
    a letter no screen can show replaced."""
    text = " ".join(str(text).split()).encode("utf-8", "replace").decode("utf-8")
    text = re.sub(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+", "(address)", text)
    text = re.sub(r"(?<![A-Za-z0-9])[0-9a-fA-F]{8}-[0-9a-fA-F]{4}(?:-[0-9a-fA-F]{4,12})*", "(id)", text)
    text = re.sub(r"(?<![\w.])(?:~|[A-Za-z]:)?[/\\](?:root|home|tmp|Users|var|opt)\b[^\s]*", "(path)", text)
    text = re.sub(r"(?<![\w.])~?/[\w.\-]+(?:/[\w.\-]*)+", "(path)", text)
    text = re.sub(r"(?<![\w.])[A-Za-z]:\\[^\s]+", "(path)", text)
    text = re.sub(r"(?<![A-Za-z0-9])-(?:home|root|Users)-[\w.\-]+", "(path)", text)
    text = re.sub(r"(?<![A-Za-z0-9])(?:session|toolu|msg|agent|wf)_(?=[\w-]*\d)[\w-]{6,}", "(id)", text)
    return re.sub(r"(?<![A-Za-z0-9])[0-9a-fA-F]{12,}(?![A-Za-z0-9])", "(id)", text)


def short(text: str, most: int = 80) -> str:
    """For the table only: the adding-up by ticket reads the whole label."""
    return text if len(text) <= most else text[: most - 3] + "..."


def weighted(tokens: dict) -> int:
    return round(sum(WEIGHTS[kind] * tokens.get(kind, 0) for kind in KINDS))


def family(model) -> str:
    name = str(model or "").lower()
    return next((word for word in FAMILIES if word in name), "other")


def add_parts(many) -> dict:
    """The parts by family of several rows, added up, in the order of FAMILIES."""
    total = {}
    for parts in many:
        for word, part in parts.items():
            into = total.setdefault(word, dict.fromkeys(COUNTS, 0))
            for key in COUNTS:
                into[key] += part[key]
    return {word: total[word] for word in FAMILIES if word in total}


def open_calls(message: dict, key: str, last: tuple) -> tuple:
    """(the id of the last message that was the agent's, its tool calls that have no result yet), after one more
    message. The stream writes each block of an answer as a line of its own, and a result may stand between two."""
    asked, calls = last
    content = message.get("content")
    blocks = [block for block in content if isinstance(block, dict)] if isinstance(content, list) else []
    results = {str(block.get("tool_use_id")) for block in blocks if block.get("type") == "tool_result"}
    if message.get("role") == "assistant":
        made = {str(block.get("id")) for block in blocks if block.get("type") == "tool_use"}
        return key, (calls if key == asked else set()) | made
    if results:
        return asked, calls - results
    return None, set()


def add_up(usage: dict) -> dict:
    """The sums of some messages, {id: (usage, family)}: a row's counts, its parts by family and its one-hour cache."""
    try:
        parts = add_parts({word: {"messages": 1, **{kind: int(used.get(kind) or 0) for kind in KINDS}, "weighted": 0}}
                          for used, word in usage.values())
        tokens = {kind: sum(part[kind] for part in parts.values()) for kind in KINDS}
        hour = sum(int((used.get("cache_creation") or {}).get("ephemeral_1h_input_tokens") or 0) for used, _ in usage.values()
                   if isinstance(used.get("cache_creation"), dict))
    except (TypeError, ValueError):
        raise Fault("a transcript holds a token count that is not a number")
    for part in parts.values():
        part["weighted"] = weighted(part)
    if parts:  # rounded one by one, the parts could miss the row's sum by a token: the largest takes the difference
        largest = max(parts.values(), key=lambda part: part["weighted"])
        largest["weighted"] += weighted(tokens) - sum(part["weighted"] for part in parts.values())
    return {"messages": len(usage), **tokens, "weighted": weighted(tokens), "models": parts, "_hour": hour}


def leave_out_repeated(rows: list) -> tuple:
    """Takes out of a row each message that a row before it holds. rows: in the order their files were read.
    Gives (the messages left out, the files they were left out of). A message without an id is never taken out."""
    taken, messages, files = set(), 0, 0
    for row in rows:
        usage = row["_usage"]
        again = {key for key in usage if key in taken}
        taken.update(key for key in usage if not isinstance(key, tuple))  # a tuple stands for no id
        if again:
            row.update(add_up({key: one for key, one in usage.items() if key not in again}))
            messages, files = messages + len(again), files + 1
    return messages, files


def read_messages(transcript: pathlib.Path) -> dict:
    """What one transcript adds up to, an agent's or the session's own. The stream writes a message once per block
    of its answer, each time with the same id and the same usage: a message is counted once, by its id, with the
    usage written last."""
    try:
        lines = transcript.read_text(encoding="utf-8").split("\n")
    except UnicodeDecodeError:
        raise Fault("a transcript is not text, or is cut short inside a letter: is its run still going?")
    except OSError:
        raise Fault("a transcript cannot be read")
    filled = [number for number, line in enumerate(lines, 1) if line.strip()]
    usage, models, started, last = {}, [], "", (None, set())
    for number in filled:
        try:
            row = json.loads(lines[number - 1])
        except json.JSONDecodeError:
            if number == filled[-1]:
                raise Fault("the last line of a transcript is cut short: is its run still going?")
            raise Fault(f"line {number} of a transcript is not JSON")
        if not isinstance(row, dict):
            continue
        started = started or str(row.get("timestamp") or "")
        message = row.get("message")
        if not isinstance(message, dict):
            continue
        key = message.get("id") or ("line", number)
        last = open_calls(message, key, last)
        if not isinstance(message.get("usage"), dict):
            continue
        usage[key] = message["usage"], family(message.get("model"))
        if message.get("model") and message["model"] not in models:
            models.append(message["model"])
    sums = add_up(usage)
    try:
        fresh = time.time() - transcript.stat().st_mtime < FRESH
    except OSError:
        raise Fault("a transcript cannot be read")
    return {
        "model": ", ".join(sorted(plain(model) for model in models)) or "(no message with a model)",
        **sums,
        "_usage": usage, "_started": started, "_fresh": fresh, "_waiting": bool(last[1]),
    }


def read_agent(transcript: pathlib.Path) -> dict:
    """One agent's row: what its transcript adds up to, under the label and the role it was started with."""
    counted = read_messages(transcript)
    meta_file, meta = transcript.with_name(transcript.name[: -len(".jsonl")] + ".meta.json"), {}
    try:
        if os.path.lexists(meta_file):  # a link that leads nowhere is there too, and is a fault
            meta = json.loads(meta_file.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        raise Fault("the label file of a transcript cannot be read")
    if not isinstance(meta, dict):
        raise Fault("the label file of a transcript is not a JSON object")
    return {"label": plain(meta.get("description") or "(no label)"),
            "role": plain(meta.get("agentType") or "(not recorded)"), **counted}


def read_session(transcript: pathlib.Path) -> dict:
    """The session's own row. Nothing is read beside its file: it has no label of anybody's writing."""
    return {"label": ORCHESTRATOR, "role": ORCHESTRATOR, **read_messages(transcript)}


def find(folders: list) -> list:
    """Every transcript in or below the folders, each once. A folder that cannot be read is a fault, not a gap."""
    found = {}
    for position, folder in enumerate(folders, 1):
        def refuse(error, position=position):
            raise Fault(f"folder {position}, or a folder below it, cannot be read")
        try:
            if not folder.is_dir():
                raise Fault(f"folder {position} is not a folder")
            here = {}
            for where, _, names in os.walk(folder, onerror=refuse):
                for name in names:
                    if name.startswith("agent-") and name.endswith(".jsonl"):
                        here[os.path.realpath(os.path.join(where, name))] = pathlib.Path(where) / name
        except OSError:
            raise Fault(f"folder {position} cannot be read")
        if not here:
            raise Fault(f"folder {position} holds no agent's transcript")
        found.update(here)
    return [found[key] for key in sorted(found)]


def read_all(folders: list, session: pathlib.Path = None, extra: dict = None) -> tuple:
    """(the rows in the order they started, notes for the reader). The times themselves are not kept. extra, if
    given, gets "low": what the weighted sum leaves out by counting the one-hour cache at 1.25 and not at 2, and
    "repeated": (the messages left out as repeated, the files they were left out of)."""
    own = [] if session is None else [read_session(session)]
    transcripts = find(folders)
    if session is not None and os.path.realpath(session) in map(os.path.realpath, transcripts):
        raise Fault("the --session file is also an agent's transcript in a FOLDER: it would be counted twice")
    rows = own + [read_agent(transcript) for transcript in transcripts]  # in the order the files are read
    empty = sum(not row["_usage"] for row in rows)
    repeated = leave_out_repeated(rows)
    rows.sort(key=lambda row: (row["_started"], row["label"]))
    notes = []
    if empty:
        notes.append(f"{empty} of {len(rows)} transcripts hold no message with usage: they stand there with 0 messages")
    fresh = sum(row["_fresh"] for row in rows)
    if fresh:
        notes.append(f"{fresh} of {len(rows)} transcripts were written in the last two minutes: a run may still be going, "
                     "and its numbers are then not final")
    waiting = sum(row["_waiting"] and not row["_fresh"] for row in rows)
    if waiting:
        notes.append(f"{waiting} of {len(rows)} transcripts end in a tool call with no result: the agent may still be running, "
                     "and its numbers are then not final")
    hour = sum(row["_hour"] for row in rows)
    low = round(0.75 * hour)
    if hour:
        notes.append(f"{hour:,} tokens were written to the one-hour cache, which the plan counts at 2, not at 1.25: "
                     f"the weighted sum is low by {low:,}")
    if extra is not None:
        extra["low"], extra["repeated"] = low, repeated
    return [{key: value for key, value in row.items() if not key.startswith("_")} for row in rows], notes


def by_ticket(rows: list, known: list = None) -> list:
    """One row per ticket id that labels name. An agent whose label names no ticket goes to "(no ticket)";
    one whose label names several is not shared out: it gets a row "(several: A, B)", and one whose label is not
    read to its end goes to "(not shared out)". The session's own row stays apart and counts as no agent."""
    pattern, sums = ticket_pattern(prefixes() if known is None else known), {}
    for row in rows:
        ids, clear = named(row["label"], pattern)
        ids = sorted(ids)
        ticket = ids[0] if len(ids) == 1 else f"(several: {', '.join(ids)})" if ids else "(no ticket)"
        if not clear:
            ticket = "(not shared out)"
        own = (row["label"], row["role"]) == (ORCHESTRATOR, ORCHESTRATOR)
        if own:
            ticket = ORCHESTRATOR
        total = sums.setdefault(ticket, {"label": ticket, "agents": 0, "role": set(), "model": set(), "messages": 0,
                                         **{kind: 0 for kind in KINDS}, "weighted": 0, "models": {}})
        total["models"] = add_parts([total["models"], row["models"]])
        total["role"].add(row["role"])
        total["model"].update(row["model"].split(", "))
        total["agents"] += 0 if own else 1
        for key in COUNTS:
            total[key] += row[key]
    return [{**total, "role": ", ".join(sorted(total["role"])), "model": ", ".join(sorted(total["model"]))}
            for _, total in sorted(sums.items(), key=lambda item: (item[0].startswith("("), item[0]))]


def read_marks() -> list:
    """spending.marks, lowest first: the weighted tokens at which the orchestrator stops and asks."""
    try:
        marks = conf.load(MARKS_FILE)["spending"]["marks"]
    except (OSError, conf.ConfError, KeyError, TypeError):
        marks = None
    if not isinstance(marks, list) or not all(type(mark) is int and mark > 0 for mark in marks):
        raise Fault("spending.marks in agents/config/resources.yaml cannot be read as a list of token counts")
    return sorted(marks)


def against(summed: int, marks: list, low: int = 0) -> str:
    """The total beside the marks, in one line. A mark that is reached is passed. The total is the rows' sum and
    what it leaves out of the one-hour cache (low)."""
    total = summed + low
    said = f"the total is {total:,}"
    if low:
        said += f" with the one-hour cache at 2, as the plan counts it (the rows add up to {summed:,})"
    if not marks:
        return f"marks: none are set (spending.marks in agents/config/resources.yaml is empty); {said}"
    passed = ", ".join(f"{mark:,}" for mark in marks if mark <= total) or "none"
    ahead = [mark for mark in marks if mark > total]
    following = f"the next, {ahead[0]:,}, is {ahead[0] - total:,} away" if ahead else "there is no further mark"
    return f"marks: {said}; passed: {passed}; {following}"


def left_out(messages: int, files: int) -> str:
    return (f"left out as repeated: {messages:,} message{'' if messages == 1 else 's'} "
            f"in {files:,} file{'' if files == 1 else 's'}")


def table(rows: list, first: str, repeated: tuple = (0, 0)) -> str:
    grouped = bool(rows) and "agents" in rows[0]
    words = ["label", *(["agents"] if grouped else []), "role", "model"]
    lines = [[first, *words[1:], "msgs", "input", "cache write", "cache read", "output", "weighted"]]

    def below(parts: dict) -> list:
        return [["  " + word, *[""] * (len(words) - 1), *(f"{part[key]:,}" for key in COUNTS)] for word, part in parts.items()]

    for row in rows:
        lines.append([short(str(row[key])) for key in words] + [f"{row[key]:,}" for key in COUNTS])
        if len(row["models"]) > 1:
            lines += below(row["models"])
    total = len(lines)
    lines.append(["all", *([str(sum(row["agents"] for row in rows))] if grouped else []), "", ""]
                 + [f"{sum(row[key] for row in rows):,}" for key in COUNTS])
    lines += below(add_parts(row["models"] for row in rows))
    widths = [max(len(line[column]) for line in lines) for column in range(len(lines[0]))]
    shown = ["  ".join(cell.ljust(width) if column < len(words) else cell.rjust(width)  # words left, numbers right
                       for column, (cell, width) in enumerate(zip(line, widths))).rstrip() for line in lines]
    if repeated[0]:
        shown[total] += f"  ({left_out(*repeated)})"
    return "\n".join(shown)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("folders", nargs="*", type=pathlib.Path, metavar="FOLDER")
    parser.add_argument("--session", type=pathlib.Path, metavar="FILE", action="append",
                        help="the session's own transcript, counted as one row orchestrator")
    parser.add_argument("--by-ticket", action="store_true", help="one row per ticket id that labels name")
    parser.add_argument("--json", action="store_true", help="the rows as JSON instead of a table")
    parser.add_argument("--marks", action="store_true", help="the total against spending.marks of agents/config/resources.yaml")
    args = parser.parse_args(argv)
    if not args.folders and args.session is None:
        parser.error("give a FOLDER, or --session FILE, or both")
    if args.session and len(args.session) > 1:  # argparse alone would keep the last and drop the others
        parser.error("give --session once: it takes one file")
    session, extra = args.session[0] if args.session else None, {}
    try:
        marks = read_marks() if args.marks else None
        rows, notes = read_all(args.folders, session, extra)
        line = None if marks is None else against(sum(row["weighted"] for row in rows), marks, extra["low"])
        if args.by_ticket:
            rows = by_ticket(rows)
        if args.json and extra["repeated"][0]:  # the rows stay plain JSON
            notes.append(left_out(*extra["repeated"]))
        text = (json.dumps(rows, indent=1) if args.json
                else table(rows, "ticket" if args.by_ticket else "agent", extra["repeated"]))
        screen = getattr(sys.stdout, "encoding", None) or "utf-8"
        text = text.encode(screen, "replace").decode(screen)  # a screen that knows fewer letters shows "?" for the rest
    except Fault as fault:
        print(f"{fault}: nothing was counted", file=sys.stderr)
        return 1
    except Exception as fault:  # its own message could name a file: only its kind is printed
        print(f"a fault this script does not know ({type(fault).__name__}): nothing was counted", file=sys.stderr)
        return 1
    for note in notes:
        print(f"note: {note}", file=sys.stderr)
    try:
        print(text)
        if line:
            print(line, file=sys.stderr if args.json else sys.stdout)
        sys.stdout.flush()
    except BrokenPipeError:  # the reader (head, a pager) left early: no fault of the count
        try:
            os.dup2(os.open(os.devnull, os.O_WRONLY), sys.stdout.fileno())  # or Python complains once more at its end
        except (AttributeError, OSError, ValueError):
            pass
    except Exception as fault:
        print(f"the rows could not be written ({type(fault).__name__})", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
