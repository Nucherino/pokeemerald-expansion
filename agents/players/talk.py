"""Read what an agent said, called and got back: python3 agents/players/talk.py RUN [FIRST LAST [WIDTH]]
RUN is a run's name (water-average-0-sonnet3), in runs/ or saved_runs/. FIRST and LAST count the lines over all its
sessions; a negative FIRST counts from the end (-40: the last 40). WIDTH cuts each line (400)."""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent  # agents/
name = sys.argv[1]
first, last, width = [int(a) for a in sys.argv[2:5]] + [-60, 10 ** 9, 400][len(sys.argv[2:5]):]
folder = next(f for f in (HERE / "runs" / f"{name}.sessions", HERE / "saved_runs" / name / "sessions") if f.exists())
lines = []
for path in sorted(folder.glob("session-*.json"), key=lambda p: int(re.findall(r"\d+", p.name)[0])):
    lines.append(f"##### {path.stem}")
    for line in path.read_text().splitlines():
        try:
            row = json.loads(line)
        except ValueError:
            continue
        if row.get("type") not in ("assistant", "user") or not isinstance(row["message"].get("content"), list):
            continue
        for part in row["message"]["content"]:
            if part["type"] == "text":
                lines.append("SAY " + part["text"][:width])
            elif part["type"] == "tool_use":
                lines.append(f"CALL {part['name'].removeprefix('mcp__gba__')} {json.dumps(part['input'], ensure_ascii=False)}"[:width])
            elif part["type"] == "tool_result":
                said = part["content"] if isinstance(part["content"], str) else " ".join(p.get("text", "[picture]") for p in part["content"])
                lines.append("  -> " + said[:width])
start = max(0, len(lines) + first) if first < 0 else first
for number, line in list(enumerate(lines))[start:last + 1]:
    print(number, line)
