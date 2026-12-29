#!/usr/bin/env python3
"""Checks the settings of the agents' roles: python3 agents/orchestrator/check_config.py [ROOT] [--only RULE]

Only the orchestrator starts cloud sessions or scheduled tasks. So every role file in .claude/agents/ has to
withhold, in its header, the tools that start them. Exit code 1 names each file that does not, and what is wrong.
ROOT is the folder to check (this repository when not given).

The seats: agents/config/models.yaml says which model and effort each seat has today. A role file, a launcher's
own default or the table in agents/teams/README.md that says something else is a fault, and so is a script that
reads models.proposed.yaml (the owner's proposal, not in force until decision D4).

The header line is a setting, not yet a proof. This reads what a file asks for. Whether the runtime really
withholds the tools (also those loaded later through a search) is shown only by starting each role once, which
waits for the owner's yes.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import conf  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
SERVER = "mcp__claude-code-remote"  # withholds every tool of that server
WITHHELD = [SERVER, "CronCreate", "CronDelete", "CronList", "ScheduleWakeup", "RemoteTrigger"]


def header(text: str) -> dict[str, str]:
    """The fields between the first two `---` lines. A line that does not start a field belongs to the one before."""
    lines = text.split("\n")
    if lines[0] != "---" or "---" not in lines[1:]:
        return {}
    fields, key = {}, None
    for line in lines[1:lines.index("---", 1)]:
        if field := re.match(r"([A-Za-z]+):(.*)", line):
            key, fields[field[1]] = field[1], field[2]
        elif key:
            fields[key] += "\n" + line
    return fields


def session_tools(root: Path) -> tuple[str, list[str]]:
    """No role may start cloud sessions or scheduled tasks."""
    files = sorted((root / ".claude/agents").rglob("*.md"))
    faults = [] if files else [".claude/agents: no role file found"]
    for path in files:
        name, fields = path.relative_to(root).as_posix(), header(path.read_text())
        withheld = [entry.strip() for entry in fields.get("disallowedTools", "").split(",")]
        if lacks := [tool for tool in WITHHELD if tool not in withheld]:
            faults.append(f"{name}: disallowedTools lacks " + ", ".join(lacks))
        # a `tools` line, in any of YAML's ways of writing a list, must not ask for them
        asked = re.split(r"[\s,\[\]\"']+", fields.get("tools", ""))
        if named := [tool for tool in asked if tool in WITHHELD or tool.startswith(SERVER + "__")]:
            faults.append(f"{name}: tools names " + ", ".join(named))
    checked = f"{len(files)} role files ({', '.join(f.stem for f in files)}) for the session tools: {', '.join(WITHHELD)}"
    return checked, faults


# How each launcher writes its own model and effort. Per launcher and setting: the pattern whose one group is the
# value (every match must be that value), then patterns with how often each must be found, so that a second way of
# setting it in the same file is a fault. Shell files are read without their comment lines.
WRITTEN = {
    "agents/players/batch.sh": {
        "model": (r"\$\{MODEL:-([\w.-]+)\}", {r"--model\b": 1, r'--model "?\$\{MODEL:-[\w.-]+\}': 1}),
        "effort": (r"\$\{EFFORT:-(\w+)\}", {r"--effort\b": 1, r'--effort "?\$\{EFFORT:-\w+\}': 1})},
    "agents/players/playthrough.py": {
        "model": (r'add_argument\("--model", default="([\w.-]+)"', {r'add_argument\(\s*"--model"': 1, r'"--model",\s*["\']': 0}),
        "effort": (r'add_argument\("--effort", default="(\w+)"', {r'add_argument\(\s*"--effort"': 1, r'CLAUDE_CODE_EFFORT_LEVEL"\s*:\s*["\']': 0})},
    "agents/players/interview.py": {
        "model": (r'"--model", "([\w.-]+)"', {r"--model": 1}),
        "effort": (r'"CLAUDE_CODE_EFFORT_LEVEL": "(\w+)"', {r"CLAUDE_CODE_EFFORT_LEVEL": 1})},
}
ASSIGNED = r"(?:^|[\s;&|(])(?:export\s+)?(MODEL|EFFORT)=(?!\*)"  # a shell line that sets one of the two itself
PROPOSED = "models.proposed"  # no script may read the proposal
# Where the proposal's name is looked for: every file here that is not a document. A name put together from parts
# at run time is not found by reading files; the rule is that nothing reads the proposal, and this finds the plain case.
SCANNED = ("agents", "tests", "app/dev_scripts", ".githooks", ".claude", "showcase")
NOT_SCANNED = ("agents/runs/", "agents/saved_runs/", "agents/results/", "agents/config/", "agents/orchestrator/check_config.py",
               "agents/orchestrator/tests/")


def code_of(file: str, text: str) -> str:
    return "\n".join(line for line in text.split("\n") if not line.lstrip().startswith("#")) if file.endswith(".sh") else text


def seats(root: Path) -> tuple[str, list[str]]:
    """Role files, launchers and the guide's table say what agents/config/models.yaml says, and say it once."""
    checked = "agents/config/models.yaml against the role files, the launchers and agents/teams/README.md"
    try:
        settings = conf.load(root / "agents/config/models.yaml")
        table, launchers = settings["seats"], settings["launchers"]
        assert settings.get("in_force") is True, "agents/config/models.yaml: in_force is not true"
        assert all(isinstance(entry, dict) for entry in [*table.values(), *launchers.values()]), "a seat or a launcher is not a mapping"
    except (OSError, KeyError, TypeError, AttributeError, AssertionError, conf.ConfError) as error:
        return checked, [f"agents/config/models.yaml cannot be used: {error}"]
    faults = []
    by_file = {}
    for name, seat in table.items():
        file = seat.get("role_file")
        if file != "none" and file in by_file:
            faults.append(f"models.yaml: the seats {by_file[file][0]} and {name} name one role file: {file}")
        by_file.setdefault(file, (name, seat))
    for path in sorted((root / ".claude/agents").rglob("*.md")):
        name, text = path.relative_to(root).as_posix(), path.read_text()
        fields = {k: v.strip() for k, v in header(text).items()}
        if name not in by_file:
            faults.append(f"{name}: no seat in models.yaml names this role file")
            continue
        seat_name, seat = by_file[name]
        head = text.split("---\n")[1] if text.count("---\n") >= 2 else ""
        for field, key in (("name", None), ("model", "model"), ("effort", "effort"), ("maxTurns", "max_turns")):
            wanted = seat_name if key is None else seat.get(key)
            if fields.get(field) != str(wanted):
                faults.append(f"{name}: {field} is {fields.get(field)!r}, and models.yaml says {wanted!r} for the seat {seat_name}")
            if len(re.findall(rf"^{field}\s*:", head, re.M)) != 1:
                faults.append(f"{name}: its header says {field} {len(re.findall(rf'^{field}[ ]*:', head, re.M))} times, not once")
    for name, seat in table.items():
        if seat.get("role_file") != "none" and not (root / str(seat.get("role_file"))).is_file():
            faults.append(f"models.yaml: the seat {name} names a role file that is not there: {seat.get('role_file')}")
        if "launcher" in seat:  # a seat that a script starts runs with what that script writes
            said = launchers.get(seat["launcher"])
            if not said or said.get("seat") != name:
                faults.append(f"models.yaml: the seat {name} names the launcher {seat['launcher']}, which is not listed for it")
            elif (said.get("model"), said.get("effort")) != (seat.get("model"), seat.get("effort")):
                faults.append(f"models.yaml: the seat {name} says {seat.get('model')}, {seat.get('effort')}, and its launcher "
                              f"{seat['launcher']} is listed with {said.get('model')}, {said.get('effort')}")
    for file, said in launchers.items():
        if said.get("seat") not in table:
            faults.append(f"models.yaml: the launcher {file} is for the seat {said.get('seat')!r}, which is not a seat")
        if file not in WRITTEN or not (root / file).is_file():
            faults.append(f"models.yaml: the launcher {file} is not a file this check can read")
            continue
        code = code_of(file, (root / file).read_text())
        for what, (value, counts) in WRITTEN[file].items():
            found = re.findall(value, code)
            if not found or set(found) != {str(said.get(what))}:
                faults.append(f"{file}: its own {what} is {' and '.join(sorted(set(found))) or 'not found'!r}, and models.yaml says {said.get(what)!r}")
            for pattern, times in counts.items():
                if len(re.findall(pattern, code)) != times:
                    faults.append(f"{file}: its {what} is set in a way this check does not know "
                                  f"({len(re.findall(pattern, code))} of /{pattern}/, where {times} is right)")
    for file in sorted(set(WRITTEN) - set(launchers)):
        if (root / file).is_file():
            faults.append(f"models.yaml: the launcher {file} carries a model of its own and is not listed")
    for path in sorted((root / "agents/players").glob("*.sh")) if (root / "agents/players").is_dir() else []:
        name = path.relative_to(root).as_posix()
        for line in code_of(name, path.read_text()).split("\n"):
            if re.search(ASSIGNED, line):
                faults.append(f"{name}: a line sets MODEL or EFFORT itself: {line.strip()[:80]}")
    guide = (root / "agents/teams/README.md").read_text() if (root / "agents/teams/README.md").is_file() else ""
    rows = {name: re.findall(rf"`{re.escape(name)}`: (\w+), (\w+) effort", guide) for name, seat in table.items() if seat.get("role_file") != "none"}
    rows["player"] = re.findall(r"^\| Player \| (\w+), (\w+) effort", guide, re.M)
    for name, found in rows.items():
        wanted = (str(table.get(name, {}).get("model")).capitalize(), str(table.get(name, {}).get("effort")))
        if not found or set(found) != {wanted}:
            said = " and ".join(sorted({", ".join(row) for row in found})) or "nothing"
            faults.append(f"agents/teams/README.md: for the seat {name} it says {said}, and models.yaml says {', '.join(wanted)}")
    proposal = root / "agents/config/models.proposed.yaml"
    if proposal.is_file():
        try:
            if conf.load(proposal).get("in_force") is not False:
                faults.append("agents/config/models.proposed.yaml: it must say in_force: false")
        except (conf.ConfError, AttributeError) as error:
            faults.append(f"agents/config/models.proposed.yaml cannot be read: {error}")
    for folder in SCANNED:
        for path in sorted((root / folder).rglob("*")) if (root / folder).is_dir() else []:
            name = path.relative_to(root).as_posix()
            if path.is_file() and path.suffix != ".md" and not name.startswith(NOT_SCANNED) and "__pycache__" not in name and path.stat().st_size < 400_000:
                try:
                    if PROPOSED in path.read_text():
                        faults.append(f"{name}: it names {PROPOSED}.yaml, which nothing that runs may read")
                except (UnicodeDecodeError, OSError):
                    pass
    return checked, faults


RULES = [session_tools, seats]  # each takes the root and returns what it checked and the faults it found

if __name__ == "__main__":
    words = sys.argv[1:]
    only = words[words.index("--only") + 1] if "--only" in words else None
    words = [word for word in words if word not in ("--only", only)]
    if only and only not in [rule.__name__ for rule in RULES]:
        sys.exit(f"no rule {only}; there is: {' '.join(rule.__name__ for rule in RULES)}")
    root = Path(words[0]) if words else ROOT
    bad = 0
    for rule in [rule for rule in RULES if only in (None, rule.__name__)]:
        checked, faults = rule(root)
        for fault in faults:
            print(fault)
        print(f"checked {checked}: {len(faults)} faults")
        bad += len(faults)
    sys.exit(1 if bad else 0)
