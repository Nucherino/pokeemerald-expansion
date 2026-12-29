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


# How each launcher writes its own model and effort: the one group of each pattern is the value.
WRITTEN = {
    "agents/players/batch.sh": (r'--model "?\$\{MODEL:-([\w.-]+)\}', r'--effort "?\$\{EFFORT:-(\w+)\}'),
    "agents/players/playthrough.py": (r'add_argument\("--model", default="([\w.-]+)"', r'add_argument\("--effort", default="(\w+)"'),
    "agents/players/interview.py": (r'"--model", "([\w.-]+)"', r'"CLAUDE_CODE_EFFORT_LEVEL": "(\w+)"'),
}
PROPOSED = "models.proposed"  # no script may read the proposal


def seats(root: Path) -> tuple[str, list[str]]:
    """Role files, launchers and the guide's table say what agents/config/models.yaml says."""
    checked = "agents/config/models.yaml against the role files, the launchers and agents/teams/README.md"
    try:
        settings = conf.load(root / "agents/config/models.yaml")
        table, launchers = settings["seats"], settings["launchers"]
        assert settings.get("in_force") is True, "agents/config/models.yaml: in_force is not true"
    except (OSError, KeyError, TypeError, AssertionError, conf.ConfError) as error:
        return checked, [f"agents/config/models.yaml cannot be used: {error}"]
    faults = []
    by_file = {seat.get("role_file"): (name, seat) for name, seat in table.items()}
    for path in sorted((root / ".claude/agents").rglob("*.md")):
        name, fields = path.relative_to(root).as_posix(), {k: v.strip() for k, v in header(path.read_text()).items()}
        if name not in by_file:
            faults.append(f"{name}: no seat in models.yaml names this role file")
            continue
        seat_name, seat = by_file[name]
        for field, key in (("name", None), ("model", "model"), ("effort", "effort"), ("maxTurns", "max_turns")):
            wanted = seat_name if key is None else seat.get(key)
            if fields.get(field) != str(wanted):
                faults.append(f"{name}: {field} is {fields.get(field)!r}, and models.yaml says {wanted!r} for the seat {seat_name}")
    for name, seat in table.items():
        if seat.get("role_file") != "none" and not (root / str(seat.get("role_file"))).is_file():
            faults.append(f"models.yaml: the seat {name} names a role file that is not there: {seat.get('role_file')}")
    for file, said in launchers.items():
        if file not in WRITTEN or not (root / file).is_file():
            faults.append(f"models.yaml: the launcher {file} is not a file this check can read")
            continue
        text = (root / file).read_text()
        for what, pattern in zip(("model", "effort"), WRITTEN[file]):
            found = re.search(pattern, text)
            if not found or found[1] != said.get(what):
                faults.append(f"{file}: its own {what} is {found[1] if found else 'not found'!r}, and models.yaml says {said.get(what)!r}")
    for file in sorted(set(WRITTEN) - set(launchers)):
        if (root / file).is_file():
            faults.append(f"models.yaml: the launcher {file} carries a model of its own and is not listed")
    guide = (root / "agents/teams/README.md").read_text() if (root / "agents/teams/README.md").is_file() else ""
    for name, seat in table.items():
        if seat.get("role_file") != "none" and f"`{name}`: {str(seat['model']).capitalize()}, {seat['effort']} effort" not in guide:
            faults.append(f"agents/teams/README.md: no row says `{name}`: {str(seat['model']).capitalize()}, {seat['effort']} effort")
    player = table.get("player", {})
    if f"{str(player.get('model')).capitalize()}, {player.get('effort')} effort" not in guide:
        faults.append("agents/teams/README.md: the player's row does not say what models.yaml says")
    proposal = root / "agents/config/models.proposed.yaml"
    if proposal.is_file():
        try:
            if conf.load(proposal).get("in_force") is not False:
                faults.append("agents/config/models.proposed.yaml: it must say in_force: false")
        except conf.ConfError as error:
            faults.append(f"agents/config/models.proposed.yaml cannot be read: {error}")
    for folder in ("agents", "tests", "app/dev_scripts", ".githooks", ".claude"):
        for path in sorted((root / folder).rglob("*")) if (root / folder).is_dir() else []:
            name = path.relative_to(root).as_posix()
            if (path.suffix in (".py", ".sh", ".lua", "") and path.is_file() and "/tests/" not in name and name.split("/")[1] not in ("runs", "saved_runs", "results", "mcp")
                    and name != "agents/orchestrator/check_config.py" and path.stat().st_size < 400_000):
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
