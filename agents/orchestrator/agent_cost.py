#!/usr/bin/env python3
"""What this session cost, its own turns and each agent's, read from the transcripts the runtime leaves on the machine.

    python3 agents/orchestrator/agent_cost.py [FOLDER ...] [--session FILE] [--by-ticket] [--json] [--marks]

FOLDER is the transcript folder of one workflow run, or the session's folder of agents with the workflow
runs under it: every `agent-ID.jsonl` in it or below it is one agent, and `agent-ID.meta.json` beside it
holds the label it was started with. A transcript reached twice (a folder given twice, or a folder and one
above it) is counted once. One row per agent, in the order they started: its label, its role, the model
the runtime recorded for its messages, the number of messages, the four kinds of tokens, and the weighted
sum the allowance counts (input 1, cache write 1.25, cache read 0.1, output 5, as
agents/players/playthrough.py weights a game).

--session FILE is the session's own transcript: the orchestrator's turns, which no agent's transcript
holds. Its messages are counted as an agent's are, in one row `orchestrator`. FILE and the session's folder of
agents together give the whole session; --by-ticket keeps that row apart, as no agent and no ticket's. It is
given once, and a FILE that is also one of the transcripts in a FOLDER refuses the count.

--marks prints the total of the rows against spending.marks of agents/config/resources.yaml: the marks passed,
the next one and how far it is. Where tokens were written to the one-hour cache, the total held against the marks
counts them at 2, as the plan does, and the line says so: the rows keep 1.25. With --json that line goes to the
error stream, and the rows stay plain JSON.

--by-ticket adds up the agents whose label names one ticket's id (`build:TLS-088`, `review:TLS-088`). A
label that names several is not shared out: it gets a row of its own.

Count a run after it has ended. A transcript whose last line is cut short refuses the whole count; one
written in the last two minutes is counted, with a note that its numbers may not be final.

Nothing that names the session, an agent or the machine is printed, not in a fault's message either: the
rows go into tickets and into agents/results/rounds.md, and the repository is public. A label is written
by whoever started the agent. What looks like a folder of the machine, an id or an address is masked in
it; the rest is its writer's words and is printed as it is, so no name belongs in a label.

A fault (no folder, no transcript, a folder, a transcript or a label file that cannot be read) ends the
script with 1, says which kind it was and counts nothing. Numbers that are missing are never filled in: an agent whose
transcript holds no message with usage stands there with 0 messages, and a note says how many such there are.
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
    usage, models, started = {}, [], ""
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
        if not isinstance(message, dict) or not isinstance(message.get("usage"), dict):
            continue
        usage[message.get("id") or f"line {number}"] = message["usage"]
        if message.get("model") and message["model"] not in models:
            models.append(message["model"])
    try:
        tokens = {kind: sum(int(used.get(kind) or 0) for used in usage.values()) for kind in KINDS}
        hour = sum(int((used.get("cache_creation") or {}).get("ephemeral_1h_input_tokens") or 0) for used in usage.values()
                   if isinstance(used.get("cache_creation"), dict))
    except (TypeError, ValueError):
        raise Fault("a transcript holds a token count that is not a number")
    try:
        fresh = time.time() - transcript.stat().st_mtime < FRESH
    except OSError:
        raise Fault("a transcript cannot be read")
    return {
        "model": ", ".join(sorted(plain(model) for model in models)) or "(no message with a model)",
        "messages": len(usage),
        **tokens,
        "weighted": weighted(tokens),
        "_started": started, "_hour": hour, "_fresh": fresh,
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
    given, gets "low": what the weighted sum leaves out by counting the one-hour cache at 1.25 and not at 2."""
    own = [] if session is None else [read_session(session)]
    transcripts = find(folders)
    if session is not None and os.path.realpath(session) in map(os.path.realpath, transcripts):
        raise Fault("the --session file is also an agent's transcript in a FOLDER: it would be counted twice")
    rows = sorted(own + [read_agent(transcript) for transcript in transcripts], key=lambda row: (row["_started"], row["label"]))
    notes = []
    empty = sum(row["messages"] == 0 for row in rows)
    if empty:
        notes.append(f"{empty} of {len(rows)} transcripts hold no message with usage: they stand there with 0 messages")
    fresh = sum(row["_fresh"] for row in rows)
    if fresh:
        notes.append(f"{fresh} of {len(rows)} transcripts were written in the last two minutes: a run may still be going, "
                     "and its numbers are then not final")
    hour = sum(row["_hour"] for row in rows)
    low = round(0.75 * hour)
    if hour:
        notes.append(f"{hour:,} tokens were written to the one-hour cache, which the plan counts at 2, not at 1.25: "
                     f"the weighted sum is low by {low:,}")
    if extra is not None:
        extra["low"] = low
    return [{key: value for key, value in row.items() if not key.startswith("_")} for row in rows], notes


def by_ticket(rows: list, known: list = None) -> list:
    """One row per ticket id that labels name. An agent whose label names no ticket goes to "(no ticket)";
    one whose label names several is not shared out: it gets a row "(several: A, B)". The session's own row stays
    apart and counts as no agent."""
    pattern, sums = ticket_pattern(prefixes() if known is None else known), {}
    for row in rows:
        ids = sorted(set(pattern.findall(row["label"])))
        ticket = ids[0] if len(ids) == 1 else f"(several: {', '.join(ids)})" if ids else "(no ticket)"
        own = (row["label"], row["role"]) == (ORCHESTRATOR, ORCHESTRATOR)
        if own:
            ticket = ORCHESTRATOR
        total = sums.setdefault(ticket, {"label": ticket, "agents": 0, "role": set(), "model": set(), "messages": 0,
                                         **{kind: 0 for kind in KINDS}, "weighted": 0})
        total["role"].add(row["role"])
        total["model"].update(row["model"].split(", "))
        total["agents"] += 0 if own else 1
        for key in ("messages", *KINDS, "weighted"):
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


def table(rows: list, first: str) -> str:
    grouped = bool(rows) and "agents" in rows[0]
    words = ["label", *(["agents"] if grouped else []), "role", "model"]
    numbers = ["messages", *KINDS, "weighted"]
    lines = [[first, *words[1:], "msgs", "input", "cache write", "cache read", "output", "weighted"]]
    lines += [[short(str(row[key])) for key in words] + [f"{row[key]:,}" for key in numbers] for row in rows]
    lines.append(["all", *([str(sum(row["agents"] for row in rows))] if grouped else []), "", ""]
                 + [f"{sum(row[key] for row in rows):,}" for key in numbers])
    widths = [max(len(line[column]) for line in lines) for column in range(len(lines[0]))]
    return "\n".join("  ".join(cell.ljust(width) if column < len(words) else cell.rjust(width)  # words left, numbers right
                               for column, (cell, width) in enumerate(zip(line, widths))).rstrip() for line in lines)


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
        text = json.dumps(rows, indent=1) if args.json else table(rows, "ticket" if args.by_ticket else "agent")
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
