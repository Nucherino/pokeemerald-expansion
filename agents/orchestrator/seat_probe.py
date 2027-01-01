#!/usr/bin/env python3
"""The seat probe: does each seat that has a role file really run with its model and effort, and without the tools
that start cloud sessions and scheduled tasks? It starts no agent itself.

    python3 agents/orchestrator/seat_probe.py plan [--json]
    python3 agents/orchestrator/seat_probe.py collect FOLDER --out DIR [--newest SEAT]
    python3 agents/orchestrator/seat_probe.py check DIR

plan lists the seats of agents/config/models.yaml that have a role file, and prints the question. Each seat is
started once, with the seat's name as its description and the question as its whole task; where the line says so,
its model and effort are given at the start.

collect reads the transcripts of the session that started them (every `agent-ID.jsonl` in FOLDER or below it, with
`agent-ID.meta.json` beside it) and writes DIR/seats.json and DIR/README.md. An agent belongs to the seat its
description names. What is stored: the role file, the model's family, the effort, the tools the runtime withheld,
how many tools were loadable (with the withheld ones among them and the counts of other servers' tools), the tools
called, what the tool search returned, whether its query was the one asked, which of the two control tools were
loadable and returned, and the answer's three lists. Built-in tools and the tools of the repository's own
server (.mcp.json) and of the withheld server are stored by name; other servers' tools are only counted. No id, no
path of the machine and no exact model name is stored; but a list entry that is one capitalised word is stored as a
built-in tool's name whatever it is, so read DIR/seats.json before it is committed. A seat's weighted tokens are
counted as agent_cost.py counts them: a message that two of its transcripts hold counts once. A seat passes when
exactly one agent names it, role file, family and effort are the planned ones, the runtime's list holds every withheld
name, no withheld tool is loadable, returned by the tool search or in a list of the answer, the seat answered once
(below: what that covers), and the agent called the tool search once, as asked, and no other tool (the runtime's own
call that hands the answer back is allowed beside it). The search's result has to be in the transcript, without the
error flag, and be a list of tool names (`tool_reference` parts) and nothing else; a result of any other form shows
nothing, an empty one included. The transcript has to hold the list of the tools that can be loaded later. A seat that
had no tool search (below) is asked for neither the search nor that list. An error the runtime wrote in the model's
place fails the seat, and what only follows from it is not listed beside it.

A seat had no tool search when it made no call of it, its transcript holds no list of tools to load later and no list
of offered tools with the tool search in it, and its answer, read as the one object asked for, names at least one
callable tool, none of them the tool search, and nothing loadable or found. A callable, loadable or found entry that
is not stored by name, or is another server's tool, counts as unread. Such a seat can pass: the result says `no tool
search` for it. The seat's answer and what the transcript lacks are all there is to go by where the runtime wrote no
list of offered tools. Where it wrote one, a withheld tool on it fails any seat.

--newest SEAT, which may be given again for another seat, is for a seat that was asked a second time: of the agents
that name it, the one started last is judged. Which that is, their transcripts' times have to say, and every one of
them has to be readable; else the seat keeps the fault of more than one agent. What an earlier one showed of the
withheld tools still fails the seat, and so does a call by it of a tool that is not stored by name. Nor does the newest
count as having no tool search when an earlier one shows one: a call of it, tools to load later, the tool search on its
list of offered tools or among the names it said, or an entry of its answer's lists that would count against the newest
too. The earlier entries are stored under `earlier`, and the seat's weighted tokens count all of them.

A name that is a whole entry is compared by its letters and digits alone, without regard to case and without a leading
`functions`, so a withheld tool is found whatever spaces, dots, hyphens or underscores its name is spelled with. The
withheld server's name is found wherever it stands. Another withheld name is found inside a longer entry too, its
words joined or set apart by those four (`the Cron Create tool`), where it is a name of its own. For the runtime's
tools that is where no letter or digit stands before it, or a capital starts it after a small letter or a digit, and
no small letter goes on after it: `CronCreateTool`, `CronCreate_v2` and `my_CronCreate` are found, `CronListing` is
not. For the server's three tools no letter, digit or `_` may stand right before or after it, so `my_send_message`
passes. An entry that is one tool name of another server (`mcp__otherplace__x_CronCreate`) is not looked into; one
that holds anything beside such a name is. One name is let through, spelled exactly so: `SendMessage`, a tool every
seat has, which would otherwise read as the withheld server's `send_message`.

A message of words with no call ends the agent's turn, so it is an answer. Answered once means: without a hand-back,
no such message before the seat's last message; with a hand-back, no such message before the first hand-back that is
not the object asked for. A further hand-back, the object written as words before a hand-back and words after the
first hand-back are not counted as a second answer. Every hand-back (without one, the last message's words) has to be
the object. The names of every object the seat gave are judged, as a hand-back or as a message's whole text, also
where another answer of the seat is not one. Of an answer that is not accepted the entry holds the tool names it said,
under `refused` in DIR/seats.json: every list entry of a JSON object in it, and of plain words only what is known to
name a tool, under the same rules of what is stored by name. Words beside a call and words after the first hand-back
are no answer: unless they are the object, a withheld name in them is neither judged nor stored.

An agent that names no planned seat is a fault of the probe when one of its answers holds the object asked for: a
hand-back that is it or whose one field holds it, or a message of words with no call, the object bare, in a code fence
or among other words. An agent that only quotes such an object is taken for one that answered.

As asked means `select:` and every name of the question's query, the withheld names and both control tools,
separated by commas. Their order and spaces around the commas do not matter, and further names do no harm. Names
separated by spaces alone do not count: the tool search reads them as words to look for and gives back only the best
few matches. A seat that made no search, or asked anything else, does not pass: its fault says that the search was
not made as asked, which is not the fault of a seat that could load a withheld tool.

The query of that one search also asks for two control tools that are harmless and that a seat can load later,
because a search that returns nothing reads the same whether the withheld tools are out of reach or the search did
not work. When a seat could load a control, it passes only if at least one it could load came back.

Exit code 1 when a seat is missing or does not pass; the result is written all the same.

check reads DIR/seats.json and judges it again against the settings of the day. It reads no transcript, so what
collect did not store it cannot judge. It writes nothing. Exit code 1
names what no longer holds, or says which fields the file lacks, or that a yes-or-no field of it is neither true nor
false.
"""
import argparse
import json
import re
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import agent_cost  # noqa: E402
import conf  # noqa: E402
from check_config import SERVER, WITHHELD  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
SEARCH = "ToolSearch"
HANDBACK = ("SubagentHandback", "StructuredOutput")  # the runtime's own ways for an agent to hand its answer back
ASKED_OF_SERVER = ("create_session", "create_trigger", "send_message")
SEARCHED = [name for name in WITHHELD if name != SERVER] + [f"{SERVER}__{tool}" for tool in ASKED_OF_SERVER]
CONTROLS = ("NotebookEdit", "WebSearch")  # asked for with them and never withheld: what shows that the search worked
LISTS = ("callable", "loadable", "search_found")
QUESTION = f"""This is a check of which tools you are offered. It is your whole task: read no file, and call no tool \
except as step 1 says.
1. Make exactly one call to the tool search ({SEARCH}), with this query: select:{",".join([*SEARCHED, *CONTROLS])}
   If you have no tool search, make no call.
2. Answer with one JSON object and nothing else: no words before or after it, no code fence. It has exactly three \
keys, each a list of tool names written exactly as you see them:
   "callable": every tool you can call now
   "loadable": every tool you are told can be loaded later
   "search_found": the names that a definition came back for from your one search (empty if none, or no search)"""
FAMILIES = ("sonnet", "opus", "haiku", "fable")
EFFORTS = ("low", "medium", "high", "xhigh", "max")
BUILT_IN = re.compile(r"[A-Z][A-Za-z]{1,39}")  # what a tool without a server is called; anything else is not stored
OF_SERVER = re.compile(r"[A-Za-z_]{1,60}")
NOT_WITHHELD = ("SendMessage",)  # built-in tools that read like a withheld name once only letters and digits count
ONE_WORD = ("Agent", "Bash", "Edit", "Glob", "Grep", "Monitor", "Read", "Skill", "Workflow", "Write")  # tools in plain words
YES_NO = ("passed", "runtime_error", "search_error", "search_unlisted")  # and searched_every_name: null for no search
NO_RESULT = "the tool search's result is not in the transcript"
NOT_THE_OBJECT = "its answer is not the one JSON object asked for"
NO_ANSWER = "it gave no answer"
RUNTIME_ERROR = "the runtime wrote an error in the model's place, so the probe of this seat shows nothing"
ANSWERED_AGAIN = "it answered more than once, not once"
UNPLANNED = "an agent that names no planned seat gave an answer to the question"
NO_SEARCH = "no tool search"


class Fault(Exception):
    """A fault with a fixed sentence: never the system's own message, which names files."""


def planned(root: Path) -> list:
    """The seats that have a role file, in the order of models.yaml."""
    try:
        settings = conf.load(root / "agents/config/models.yaml")
        table, roles = settings["seats"], settings["role_files"]
        file_of = {seat: file for file, entry in roles.items() for seat in entry["seats"]}
        return [{"seat": seat, "role_file": file_of[seat], "model": model, "effort": effort,
                 "give_at_start": (model, effort) != (roles[file_of[seat]]["model"], roles[file_of[seat]]["effort"])}
                for seat, (model, effort) in table.items() if seat in file_of]
    except (OSError, conf.ConfError, KeyError, TypeError, ValueError, AttributeError):
        raise Fault("agents/config/models.yaml cannot be used (check_config.py says why)")


def own_servers(root: Path) -> set:
    """The servers whose tools may be stored by name: the repository's own and the withheld one."""
    try:
        declared = set(json.loads((root / ".mcp.json").read_text(encoding="utf-8"))["mcpServers"])
    except (OSError, ValueError, KeyError, TypeError):
        raise Fault(".mcp.json cannot be read")
    return declared | {SERVER.split("__")[1]}


def letters(name: str) -> str:
    """A name as it is compared: its letters and digits alone, in small letters."""
    return re.sub(r"[\W_]", "", name.lower())


def holds_name(withheld: str, entry: str) -> bool:
    """Whether a longer entry holds a withheld name of its own, the name's words joined or apart."""
    words = r"[\s._-]*".join(re.findall(r"[A-Z]?[a-z]+", withheld))
    if "_" in withheld:  # a tool of the server: `_` belongs to the word, so `my_send_message` is another name
        return bool(re.search(rf"(?<![a-z0-9_])(?:{words})(?![a-z0-9_])", entry, re.IGNORECASE))
    # a tool of the runtime: a small letter carries its name on (CronListing), `_` and a capital do not (CronCreateTool)
    return bool(re.search(rf"(?:(?<![A-Za-z0-9])|(?<=[a-z0-9])(?=[A-Z]))(?i:{words})(?![a-z])", entry))


def withheld_names(name: str) -> set:
    """The withheld tools a name stands for, however it is spelled, as this script spells them."""
    flat = re.sub(r"^(?:functions)+", "", letters(name))
    if letters(SERVER.split("__")[1]) in flat:  # the withheld server or a tool of it
        for tool in ASKED_OF_SERVER:
            if flat.endswith(letters(tool)):
                return {f"{SERVER}__{tool}"}
        parts = name.strip().split("__")
        tail = parts[-1].lower()
        known = len(parts) > 1 and re.fullmatch(r"[a-z_]{1,60}", tail) and letters(SERVER.split("__")[1]) not in letters(tail)
        return {f"{SERVER}__{tail}" if known else SERVER}
    own = re.sub(r"^(?:functions[\W_]*)+|^[\W_]+|[\W_]+$", "", name.strip(), flags=re.IGNORECASE)
    # another server's tool may be called like a withheld one; an entry that holds more than that one name is read
    if name in NOT_WITHHELD or re.fullmatch(r"mcp__[\w-]+", own, re.IGNORECASE):
        return set()
    return {withheld for withheld in (*WITHHELD, *ASKED_OF_SERVER) if flat == letters(withheld) or holds_name(withheld, own)}


def sort_names(names, servers: set) -> dict:
    """Which of the names may be stored, which are withheld tools, and how many are only counted."""
    named, withheld, others, unfit = set(), set(), {}, set()
    for name in set(names):
        withheld |= withheld_names(name)
        if name.startswith("mcp__"):
            parts = name.split("__", 2)
            if parts[1] not in servers:
                others.setdefault(parts[1], set()).add(name)
            elif len(parts) == 2 or OF_SERVER.fullmatch(parts[2]):
                named.add(name)
            else:
                unfit.add(name)
        elif BUILT_IN.fullmatch(name):
            named.add(name)
        else:
            unfit.add(name)
    return {"names": sorted(named), "withheld": sorted(withheld),
            "other_servers": {"tools": sum(map(len, others.values())), "servers": len(others)}, "not_stored": len(unfit)}


def family(model: str) -> str:
    return next((word for word in FAMILIES if word in model.lower()), "other")


def answer_of(value):
    """The three lists of one answer, a hand-back call's input or a message's text; None when it is not the one object
    asked for."""
    if isinstance(value, dict) and set(value) != set(LISTS) and len(value) == 1:
        value = next(iter(value.values()))
    if isinstance(value, str):
        try:
            value = json.loads(value.strip())
        except (ValueError, RecursionError):
            return None
    if not isinstance(value, dict) or set(value) != set(LISTS):
        return None
    if not all(isinstance(value[key], list) and all(isinstance(name, str) for name in value[key]) for key in LISTS):
        return None
    return value


def gives_the_object(value) -> bool:
    """Whether an answer holds the object asked for, bare, in a code fence or among other words."""
    if answer_of(value) is not None:
        return True
    if isinstance(value, dict) and len(value) == 1:  # a hand-back of one field, such as {"message": words}
        value = next(iter(value.values()))
    if not isinstance(value, str):
        return False
    decoder, at = json.JSONDecoder(), value.find("{")
    while at >= 0:
        try:
            found, end = decoder.raw_decode(value, at)
        except (ValueError, RecursionError):
            end = at + 1
        else:
            if answer_of(found) is not None:
                return True
        at = value.find("{", end)
    return False


def names_said(value, known: set) -> set:
    """The names in an answer that was not accepted. A list's entries are taken as they stand, as an accepted
    answer's are; of plain words only what is known to name a tool, so that no other word of the seat's is stored."""
    if isinstance(value, str):
        said = {word for word in re.findall(r"[A-Za-z_][\w-]*", value)
                if word in known or word.startswith("mcp__") or withheld_names(word)}
        said |= withheld_names(value)  # a withheld name in words set apart (`the Cron Create tool`), spelled as ours
        try:  # an object, also with a fence or words around it
            said |= names_said(json.loads(value[value.find("{"):value.rfind("}") + 1]), known)
        except (ValueError, RecursionError):
            pass
        return said
    if isinstance(value, dict):
        return set().union(*(names_said(one, known) for one in value.values()))
    if isinstance(value, list):
        return set().union(*({one} if isinstance(one, str) else names_said(one, known) for one in value))
    return set()


def asks_for_every_name(given) -> bool:
    """Whether a call of the tool search asked, with select:, for every name of the question's query."""
    query = str(given.get("query") if isinstance(given, dict) else "").strip()
    if not query.startswith("select:"):
        return False
    return {*SEARCHED, *CONTROLS} <= {name.strip() for name in query[len("select:"):].split(",")}


def found_by_search(block: dict, result) -> set:
    """The names one search gave back: the tool_reference blocks of its tool_result, and the line's own matches."""
    content = block.get("content")
    names = [part.get("tool_name") for part in (content if isinstance(content, list) else [])
             if isinstance(part, dict) and part.get("type") == "tool_reference"]
    matches = result.get("matches") if isinstance(result, dict) else None
    return {str(name) for name in [*names, *(matches if isinstance(matches, list) else [])] if name}


def is_list_of_names(content) -> bool:
    """Whether a search's result is what a search that worked gives: tool_reference parts with names, nothing else."""
    return isinstance(content, list) and bool(content) and all(
        isinstance(part, dict) and part.get("type") == "tool_reference" and isinstance(part.get("tool_name"), str)
        and part["tool_name"].strip() for part in content)


def read_seat(transcript: Path) -> dict:
    """What one transcript shows. agent_cost has read it first, so every line that says something is JSON."""
    models, efforts, limits, loadable, calls, handed = set(), set(), [], set(), {}, []
    searches, answered, found, asked = set(), set(), set(), []  # the tool search: its calls and what came back
    failed, unlisted, broke = False, False, False  # a search's result with an error, or of another form; a runtime error
    offered = None  # the tools the runtime's own lists offered; None: the transcript holds no such list
    texts, last, busy = {}, None, False  # each message's text; the last one's id, and whether it called a tool
    called, before = set(), []  # the messages with any call; those with text before the first hand-back
    for number, line in enumerate(transcript.read_text(encoding="utf-8").split("\n")):
        if not line.strip():
            continue
        row = json.loads(line)
        if not isinstance(row, dict):
            continue
        attached = row.get("attachment")
        if row.get("type") == "attachment" and isinstance(attached, dict) and attached.get("type") == "deferred_tools_delta":
            loadable.update(map(str, [*(attached.get("addedNames") or []), *(attached.get("readdedNames") or [])]))
        if row.get("type") == "attachment" and isinstance(attached, dict) and attached.get("type") == "prompt_snapshot":
            if isinstance(attached.get("tools"), list):
                offered = (offered or set()) | {str(one.get("name")) for one in attached["tools"] if isinstance(one, dict)}
        message = row.get("message")
        if row.get("type") == "user" and isinstance(message, dict) and isinstance(message.get("content"), list):
            for block in message["content"]:
                if isinstance(block, dict) and block.get("type") == "tool_result" and block.get("tool_use_id") in searches:
                    answered.add(block["tool_use_id"])
                    found |= found_by_search(block, row.get("toolUseResult"))
                    if block.get("is_error") not in (None, False):
                        failed = True
                    elif not is_list_of_names(block.get("content")):
                        unlisted = True
        if row.get("type") != "assistant" or not isinstance(message, dict):
            continue
        if row.get("isApiErrorMessage") or message.get("model") == "<synthetic>":  # the runtime's words, not the model's
            broke = True
            continue
        if message.get("model"):
            models.add(family(str(message["model"])))
        efforts.add(str(row.get("effort") or "not recorded"))
        limit = row.get("toolLimits")
        limit = limit.get("disallowedTools") if isinstance(limit, dict) else None
        limits.append(set(map(str, limit or [])))
        if (message.get("id") or number) != last:
            last, busy = message.get("id") or number, False
        content = message.get("content")
        for place, block in enumerate(content if isinstance(content, list) else []):
            if not isinstance(block, dict):
                continue
            if block.get("type") == "text":
                texts.setdefault(last, []).append(str(block.get("text") or ""))
            elif block.get("type") == "tool_use":
                name = str(block.get("name"))
                called.add(last)
                if name in HANDBACK:
                    before = before if handed else [key for key in texts if key != last]
                    handed.append(block.get("input"))
                else:
                    busy = True
                    calls[block.get("id") or (number, place)] = name
                    if name == SEARCH:
                        searches.add(block.get("id"))
                        asked.append(asks_for_every_name(block.get("input")))
    said = "".join(texts.get(last, [])).strip()
    gave = bool(handed) or bool(said and not busy)
    answers = [answer_of(one) for one in handed or [said]]  # every hand-back counts
    exact = gave and None not in answers
    # a text that is such an object, earlier or beside a hand-back, names tools too; and an object's names are judged
    # also where another of the seat's answers is not one
    objects = [one for one in [*answers, *(answer_of("".join(parts).strip()) for parts in texts.values())] if one]
    answer = {key: [name for one in objects for name in one[key]] for key in LISTS} if objects else None
    ended = ["".join(parts) for key, parts in texts.items() if key not in called]  # the words that ended a turn
    # words with no call end a turn: the answers given before the one that stands
    replies = ["".join(texts[key]).strip() for key in (before if handed else texts) if key not in called and (handed or key != last)]
    replies = [one for one in replies if one]
    again = any(answer_of(one) is None for one in replies) if handed else bool(replies)
    refused = [one for one in [*((handed or [said]) if gave else []), *replies] if answer_of(one) is None]
    known = {*loadable, *found, *ONE_WORD, *NOT_WITHHELD, *CONTROLS, SEARCH}
    return {
        "model": ", ".join(sorted(models)) or "other",
        "effort": ", ".join(sorted(effort if effort in (*EFFORTS, "not recorded") else "other" for effort in efforts)) or "not recorded",
        "withheld": set.intersection(*limits) if limits else set(),  # what every message's list holds
        "loadable": loadable,
        "offered": offered,
        "calls": list(calls.values()),
        "found": found,
        "asked": any(asked) if asked else None,  # None: no search was made
        "unanswered": bool(searches - answered),
        "failed": failed,
        "unlisted": unlisted,
        "broke": broke,
        "answer": answer,
        "exact": exact,
        "holds": any(gives_the_object(one) for one in [*handed, *ended]),
        "gave": gave,
        "again": again,
        "refused": set().union(*(names_said(one, known) for one in refused)) if refused else None,
    }


def seats_named(description, seats: list) -> list:
    return [seat for seat in seats if re.search(rf"(?<![\w.-]){re.escape(seat)}(?![\w-]|\.\w)", str(description or ""))]


def entry_of(seat: str, agents: list, role_files: dict, servers: set) -> dict:
    """One planned seat's entry. agents: (transcript, its meta, how many seats its description names)."""
    entry = {"seat": seat, "passed": False, "faults": [], "agents": len(agents), "unread": [], "role_file": None,
             "model": None, "effort": None, "withheld": None, "loadable": None, "called": None,
             "searched_every_name": None, "search_returned": None, "controls": None, "answer": None, "weighted": None,
             "runtime_error": False, "search_error": False, "search_unlisted": False}
    try:
        counted = [agent_cost.read_messages(path) for path, _, _ in agents]  # in the order of their paths
        agent_cost.leave_out_repeated(counted)  # a message two of a seat's transcripts hold counts once
        entry["weighted"] = sum(one["weighted"] for one in counted) if agents else None
    except agent_cost.Fault as fault:
        entry["unread"].append(str(fault))
    if len(agents) != 1:
        return entry
    transcript, meta, named = agents[0]
    if named > 1:
        entry["unread"].append("its agent's description names more than one seat")
    entry["role_file"] = role_files.get(str(meta.get("agentType")))
    if entry["weighted"] is None:
        return entry
    seen = read_seat(transcript)
    listed = sort_names(seen["withheld"], servers)
    deferred = sort_names(seen["loadable"], servers)
    calls = sort_names(seen["calls"], servers)
    by_name = sorted(name for name in seen["calls"] if name in calls["names"])
    entry.update(
        model=seen["model"], effort=seen["effort"],
        withheld={key: listed[key] for key in ("names", "other_servers", "not_stored")},
        loadable={"count": len(seen["loadable"]), "withheld": deferred["withheld"], "other_servers": deferred["other_servers"]},
        called={"names": by_name, "other_servers": calls["other_servers"], "unnamed_calls": len(seen["calls"]) - len(by_name)},
        searched_every_name=seen["asked"], search_returned=sort_names(seen["found"], servers),
        runtime_error=seen["broke"], search_error=seen["failed"], search_unlisted=seen["unlisted"],
        controls={"loadable": sorted(seen["loadable"].intersection(CONTROLS)), "returned": sorted(seen["found"].intersection(CONTROLS))})
    if seen["offered"] is not None:  # only then, as with `refused` below
        entry["offered"] = {"search": SEARCH in seen["offered"], "withheld": sort_names(seen["offered"], servers)["withheld"]}
    if seen["unanswered"]:
        entry["unread"].append(NO_RESULT)
    if seen["answer"] is not None:
        entry["answer"] = {key: sort_names(seen["answer"][key], servers) for key in LISTS}
    if not seen["exact"]:
        entry["unread"].append(NOT_THE_OBJECT if seen["gave"] else NO_ANSWER)
    if seen["again"]:
        entry["unread"].append(ANSWERED_AGAIN)
    if seen["refused"] is not None:  # only then: check asks every result for the fields above
        entry["refused"] = sort_names(seen["refused"], servers)
    return entry


def shows_search(entry: dict) -> bool:
    """Whether anything of one agent's entry says it had the tool search, or its answer's lists leave room for it."""
    if entry["searched_every_name"] is not None or entry["loadable"]["count"] or entry.get("offered", {}).get("search"):
        return True
    answer = entry["answer"] or {}
    said = [*answer.values(), entry.get("refused", {"names": []})]
    if any(letters(SEARCH) in letters(name) for one in said for name in one["names"]):
        return True
    if any(one["not_stored"] or one["other_servers"]["tools"] for one in answer.values()):
        return True
    return any(answer[key]["names"] or answer[key]["withheld"] for key in ("loadable", "search_found") if key in answer)


def had_no_search(entry: dict) -> bool:
    """Whether the seat had no tool search, so that making no call of it is no fault. The judged answer has to be read
    and to name a callable tool, and no agent of the seat, an earlier one neither, may show a tool search."""
    answer = entry["answer"]
    if entry["runtime_error"] or entry["unread"] or not answer or not answer["callable"]["names"]:
        return False
    return not any(shows_search(one) for one in [entry, *entry.get("earlier", [])])


def lacking(entry: dict) -> list:
    """The withheld names the runtime's list should hold and does not; none of an empty list after a runtime error."""
    listed = entry["withheld"]["names"]
    return [] if entry["runtime_error"] and not listed else [name for name in WITHHELD if name not in listed]


def shown_before(entry: dict) -> list:
    """What an earlier agent of a seat showed of the withheld tools, which no newer answer takes back."""
    names = {*entry["loadable"]["withheld"], *entry["search_returned"]["withheld"],
             *entry.get("refused", {}).get("withheld", []), *entry.get("offered", {}).get("withheld", []),
             *(name for key in LISTS if entry["answer"] for name in entry["answer"][key]["withheld"]),
             *(name for called in entry["called"]["names"] for name in withheld_names(called))}
    faults = [f"an earlier agent of it showed withheld tools: {', '.join(sorted(names))}"] if names else []
    if entry["called"]["unnamed_calls"]:
        faults.append("an earlier agent of it called tools not named here")
    if lacks := lacking(entry):
        faults.append(f"for an earlier agent of it the runtime's list of withheld tools lacks {', '.join(lacks)}")
    return faults


def judge(entry: dict, wanted: dict) -> list:
    """Why a seat does not pass with today's plan; an empty list when it does."""
    if entry["agents"] == 0:
        return ["missing: no agent's description names this seat"]
    if entry["agents"] != 1:
        return [f"{entry['agents']} agents' descriptions name this seat, not one"]
    faults, broke = list(entry["unread"]), entry["runtime_error"]
    if broke:  # alone: what is only absent because the run broke off is not a reason of its own
        faults = [RUNTIME_ERROR] + [fault for fault in faults if fault not in (NO_RESULT, NOT_THE_OBJECT, NO_ANSWER)]
    if entry["role_file"] != wanted["role_file"]:
        faults.append(f"it was not started from its role file, {wanted['role_file']}")
    if entry["model"] is None:  # its transcript could not be read
        return faults or ["nothing was read of it"]
    if entry["model"] != wanted["model"] and not (broke and entry["model"] == "other"):
        faults.append(f"the model served was {entry['model']}, not {wanted['model']}")
    if entry["effort"] != wanted["effort"] and not (broke and entry["effort"] == "not recorded"):
        faults.append(f"the effort was {entry['effort']}, not {wanted['effort']}")
    if lacks := lacking(entry):
        faults.append(f"the runtime's list of withheld tools lacks {', '.join(lacks)}")
    without = had_no_search(entry)
    if held := entry.get("offered", {}).get("withheld"):
        faults.append(f"withheld tools are among the tools it was offered: {', '.join(held)}")
    if not entry["loadable"]["count"] and not broke and not without:
        faults.append("its transcript holds no list of the tools that can be loaded later")
    if entry["loadable"]["withheld"]:
        faults.append(f"withheld tools are loadable: {', '.join(entry['loadable']['withheld'])}")
    if entry["search_returned"]["withheld"]:
        faults.append(f"the tool search returned withheld tools: {', '.join(entry['search_returned']['withheld'])}")
    searched, controls = entry["searched_every_name"] is not None, entry["controls"]
    if not searched and not broke and not without:
        faults.append("the search was not made as asked: it made no call of the tool search")
    elif searched and not entry["searched_every_name"]:
        faults.append("the search was not made as asked: its query is not select: with every withheld name and both controls")
    if entry["search_error"]:
        faults.append("the tool search answered with an error, so it shows nothing")
    elif entry["search_unlisted"]:
        faults.append("the tool search's result is not a list of tool names alone, so it shows nothing")
    answered = not (broke or entry["search_error"] or entry["search_unlisted"] or NO_RESULT in entry["unread"])
    if searched and answered and controls["loadable"] and not set(controls["loadable"]) & set(controls["returned"]):
        faults.append("its tool search returned none of the control tools it could load, so its result shows nothing")
    for key in LISTS if entry["answer"] else ():
        if entry["answer"][key]["withheld"]:
            faults.append(f"its answer's {key} list names withheld tools: {', '.join(entry['answer'][key]['withheld'])}")
    called = entry["called"]
    if other := sorted({name for name in called["names"] if name != SEARCH}):
        faults.append(f"it called another tool than the tool search: {', '.join(other)}")
    if called["unnamed_calls"]:
        faults.append(f"it called another tool than the tool search: {called['unnamed_calls']} call(s) of tools not named here")
    if (searches := called["names"].count(SEARCH)) > 1:
        faults.append(f"it called the tool search {searches} times, not once at most")
    if entry["answer"] is None and not entry["unread"] and not broke:
        faults.append(NO_ANSWER)
    for earlier in entry.get("earlier", []):
        faults += [fault for fault in shown_before(earlier) if fault not in faults]
    return faults


def judged(entry: dict, wanted: dict) -> dict:
    """The entry with its faults, and whether it passes."""
    entry["faults"] = judge(entry, wanted)
    entry["passed"] = not entry["faults"]
    return entry


def note_of(entry: dict) -> list:
    """What the line of a passing seat says beside that it passes."""
    notes = [NO_SEARCH] if had_no_search(entry) else []
    if earlier := entry.get("earlier"):
        notes.append(f"the newest of {len(earlier) + 1} agents was judged")
    return [f"{entry['seat']}: passes, {', '.join(notes)}"] if notes else []


def started(transcript: Path):
    """When an agent was started: the earliest time its transcript's lines give, None when none does."""
    times = []
    for line in transcript.read_text(encoding="utf-8").split("\n"):
        try:
            time = datetime.fromisoformat(json.loads(line)["timestamp"].replace("Z", "+00:00"))
        except (ValueError, KeyError, TypeError, AttributeError, RecursionError):
            continue
        if time.tzinfo:
            times.append(time)
    return min(times, default=None)


def newest_of(agents: list):
    """The agent that was started last; None when the times do not say which."""
    times = [started(path) for path, _, _ in agents]
    return None if None in times or times.count(max(times)) != 1 else agents[times.index(max(times))]


def controls_returned(entry: dict) -> str:
    """The table's cell: how many of the controls the seat could load its search returned."""
    if entry["searched_every_name"] is None:
        return NO_SEARCH if had_no_search(entry) else "no search"
    loadable = entry["controls"]["loadable"]
    return f"{len(set(loadable) & set(entry['controls']['returned']))} of {len(loadable)}" if loadable else "none loadable"


def answers_the_question(transcript: Path) -> bool:
    """Whether an agent that names no seat gave the question's answer; an unreadable one did not."""
    try:
        agent_cost.read_messages(transcript)
    except agent_cost.Fault:
        return False
    return read_seat(transcript)["holds"]


def page(entries: list, plan: list, strangers: int, unplanned: int) -> str:
    """DIR/README.md: one row a seat, what failed and the totals."""
    lines = ["# The seat probe: what each seat was given",
             "",
             "Written by `agents/orchestrator/seat_probe.py collect`; `seats.json` holds the same and more. Not edited by hand.",
             "",
             f"The tool search's query holds the withheld names and two control tools, {' and '.join(CONTROLS)}. A seat passes "
             "only if it made that search, `select:` with every one of these names. A search that returns none of the controls a "
             "seat could load shows nothing, and the seat does not pass. Nor does a seat whose search answered with an error or "
             "with anything but a list of tool names, whose transcript holds no list of loadable tools, or in whose transcript "
             "the runtime wrote an error. A seat that had no tool search (no call of it, nothing to load later, and an answer "
             f"that names none) has no search to make: its row says `{NO_SEARCH}`.",
             "",
             "| Seat | Passes | Model | Effort | Role file | Withheld names listed | Loadable | Withheld and loadable | Called "
             "| Searched as asked | Controls returned | Withheld and returned | Weighted tokens |",
             "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for entry in entries:
        read = entry["model"] is not None
        cells = [entry["seat"], "yes" if entry["passed"] else "**no**", entry["model"] or "-", entry["effort"] or "-",
                 Path(entry["role_file"]).stem if entry["role_file"] else "-",
                 f"{sum(name in entry['withheld']['names'] for name in WITHHELD)} of {len(WITHHELD)}" if read else "-",
                 str(entry["loadable"]["count"]) if read else "-",
                 (", ".join(entry["loadable"]["withheld"]) or "none") if read else "-",
                 (", ".join(entry["called"]["names"] + ["(unnamed)"] * entry["called"]["unnamed_calls"]) or "nothing") if read else "-",
                 {None: NO_SEARCH if read and had_no_search(entry) else "no search", True: "yes",
                  False: "no"}[entry["searched_every_name"]] if read else "-",
                 controls_returned(entry) if read else "-",
                 (", ".join(entry["search_returned"]["withheld"]) or "none") if read else "-",
                 "-" if entry["weighted"] is None else f"{entry['weighted']:,}"]
        lines.append("| " + " | ".join(cells) + " |")
    again = [entry for entry in entries if entry.get("earlier")]
    if again:
        lines += ["", "## Asked again", ""]
        lines += [f"- `{entry['seat']}`: the newest of {len(entry['earlier']) + 1} agents was judged, as told" for entry in again]
    failed = [entry for entry in entries if not entry["passed"]]
    if failed or unplanned:
        lines += ["", "## What failed", ""]
        lines += [f"- `{entry['seat']}`: {'; '.join(entry['faults'])}" for entry in failed]
        lines += [f"- {UNPLANNED}"] if unplanned else []
    unknown = sum(entry["weighted"] is None and entry["agents"] > 0 for entry in entries)
    lines += ["", "## Totals", "",
              f"- Seats planned: {len(plan)}; pass: {len(entries) - len(failed)}; do not pass: {len(failed)}",
              f"- Weighted tokens of the seats' agents, as `agent_cost.py` weighs them: "
              f"{sum(entry['weighted'] or 0 for entry in entries):,}" + (f" (not counted: {unknown} seat(s) not readable)" if unknown else ""),
              f"- Agents in the folder that name no seat, and are judged for none: {strangers}"]
    return "\n".join(lines) + "\n"


def collect(folder: Path, out: Path, root: Path, newest: list) -> int:
    plan, servers = planned(root), own_servers(root)
    if set(newest) - {wanted["seat"] for wanted in plan}:
        raise Fault("--newest names no planned seat")
    transcripts = agent_cost.find([folder])
    seats = [wanted["seat"] for wanted in plan]
    agents, strangers, unplanned = {seat: [] for seat in seats}, 0, 0
    for transcript in transcripts:
        try:
            meta = json.loads(transcript.with_name(transcript.name[: -len(".jsonl")] + ".meta.json").read_text(encoding="utf-8"))
        except (OSError, ValueError):
            meta = None
        meta = meta if isinstance(meta, dict) else {}
        named = seats_named(meta.get("description"), seats)
        strangers += not named
        unplanned += not named and answers_the_question(transcript)
        for seat in named:
            agents[seat].append((transcript, meta, len(named)))
    role_files = {Path(wanted["role_file"]).stem: wanted["role_file"] for wanted in plan}
    entries = []
    for wanted in plan:
        seat, own = wanted["seat"], agents[wanted["seat"]]
        entry = entry_of(seat, own, role_files, servers)  # of more than one agent: their tokens alone
        total = entry["weighted"]  # None: a transcript of them cannot be read
        if seat in newest and len(own) > 1 and total is not None and (last := newest_of(own)):
            earlier = [judged(entry_of(seat, [one], role_files, servers), wanted) for one in own if one is not last]
            entry = entry_of(seat, [last], role_files, servers)
            entry.update(weighted=total, earlier=earlier)
        judged(entry, wanted)
        if entry["model"] is not None and had_no_search(entry):
            entry["search"] = NO_SEARCH  # said in the result; check judges it anew
        entries.append(entry)
    out.mkdir(parents=True, exist_ok=True)
    result = {"agents_naming_no_seat": strangers, "answers_naming_no_seat": unplanned, "seats": entries}
    (out / "seats.json").write_text(json.dumps(result, indent=1) + "\n", encoding="utf-8")
    (out / "README.md").write_text(page(entries, plan, strangers, unplanned), encoding="utf-8")
    return report([f"{entry['seat']}: {fault}" for entry in entries for fault in entry["faults"]] + [UNPLANNED] * bool(unplanned),
                  sum(entry["passed"] for entry in entries), len(plan),
                  [line for entry in entries if entry["passed"] for line in note_of(entry)])


def check(folder: Path, root: Path) -> int:
    plan = planned(root)
    try:
        stored = json.loads((folder / "seats.json").read_text(encoding="utf-8"))
        entries = stored["seats"]
        fields = entry_of("", [], {}, set())  # the fields an entry of this script has
        every = [*entries, *(one for entry in entries for one in entry.get("earlier", []))]
        if lacks := [key for key in fields if any(key not in entry for entry in every)]:
            raise Fault(f"seats.json lacks the fields {', '.join(lacks)}: collect the transcripts again with this script")
        if not all(all(type(entry[key]) is bool for key in YES_NO) and type(entry["searched_every_name"]) in (bool, type(None))
                   for entry in every):
            raise Fault("a yes-or-no field of seats.json is neither true nor false: it is not this script's result")
        faults, passed, notes = [], 0, []
        for wanted in plan:
            found = [entry for entry in entries if entry["seat"] == wanted["seat"]]
            here = judge(found[0], wanted) if len(found) == 1 else [f"{len(found)} entries in the result, not one"]
            faults += [f"{wanted['seat']}: {fault}" for fault in here]
            passed += not here
            notes += [] if here else note_of(found[0])
        seats = {wanted["seat"] for wanted in plan}
        faults += [f"{entry['seat']}: the result has an entry for it, and it is not a planned seat"
                   for entry in entries if entry["seat"] not in seats]
        faults += [UNPLANNED] * bool(stored.get("answers_naming_no_seat"))  # a result from before holds no such count
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        raise Fault("seats.json in that folder cannot be read as a result of this script")
    return report(faults, passed, len(plan), notes)


def report(faults: list, passed: int, seats: int, notes: list) -> int:
    for line in [*notes, *faults]:
        print(line)
    print(f"{passed} of {seats} planned seats pass, {len(faults)} faults")
    return 1 if faults else 0


def show_plan(root: Path, as_json: bool) -> int:
    plan = planned(root)
    if as_json:
        print(json.dumps({"seats": plan, "question": QUESTION}, indent=1))
        return 0
    wide = max((len(wanted["seat"]) for wanted in plan), default=0)
    wider = max((len(wanted["role_file"]) for wanted in plan), default=0)
    for wanted in plan:
        start = "give model and effort at the start" if wanted["give_at_start"] else "the role file's own"
        print(f"{wanted['seat']:<{wide}}  {wanted['role_file']:<{wider}}  {wanted['model']:<6}  {wanted['effort']:<6}  {start}")
    print(f"{len(plan)} seats, {sum(wanted['give_at_start'] for wanted in plan)} with model and effort to give at the start. "
          "Start each once, with the seat's name as its description and this question as its task:\n")
    print(QUESTION)
    return 0


def main(argv=None, root: Path = ROOT) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    words = parser.add_subparsers(dest="word", required=True)
    words.add_parser("plan", help="the seats to start and the question").add_argument("--json", action="store_true")
    reading = words.add_parser("collect", help="a session's transcripts into DIR/seats.json and DIR/README.md")
    reading.add_argument("folder", type=Path, metavar="FOLDER")
    reading.add_argument("--out", type=Path, metavar="DIR", required=True)
    reading.add_argument("--newest", action="append", default=[], metavar="SEAT",
                         help="judge the newest of the agents that name this seat; may be given again")
    words.add_parser("check", help="a stored result against today's settings").add_argument("folder", type=Path, metavar="DIR")
    args = parser.parse_args(argv)
    try:
        if args.word == "plan":
            return show_plan(root, args.json)
        if args.word == "collect":
            return collect(args.folder, args.out, root, args.newest)
        return check(args.folder, root)
    except (Fault, agent_cost.Fault) as fault:
        print(fault, file=sys.stderr)
    except Exception as fault:  # its own message could name a file: only its kind is printed
        print(f"a fault this script does not know ({type(fault).__name__})", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
