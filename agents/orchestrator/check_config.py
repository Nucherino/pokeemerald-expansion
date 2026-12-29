#!/usr/bin/env python3
"""Checks the settings of the agents' roles: python3 agents/orchestrator/check_config.py [ROOT]

Only the orchestrator starts cloud sessions or scheduled tasks. So every role file in .claude/agents/ has to
withhold, in its header, the tools that start them. Exit code 1 names each file that does not, and what is wrong.
ROOT is the folder to check (this repository when not given).

The header line is a setting, not yet a proof. This reads what a file asks for. Whether the runtime really
withholds the tools (also those loaded later through a search) is shown only by starting each role once, which
waits for the owner's yes.
"""
import re
import sys
from pathlib import Path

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


RULES = [session_tools]  # each takes the root and returns what it checked and the faults it found

if __name__ == "__main__":
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT
    bad = 0
    for rule in RULES:
        checked, faults = rule(root)
        for fault in faults:
            print(fault)
        print(f"checked {checked}: {len(faults)} faults")
        bad += len(faults)
    sys.exit(1 if bad else 0)
