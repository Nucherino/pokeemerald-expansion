# The seat probe: what each seat was given

Written by `agents/orchestrator/seat_probe.py collect`; `seats.json` holds the same and more. Not edited by hand.

The tool search's query holds the withheld names and two control tools, NotebookEdit and WebSearch. A seat passes only if it made that search, `select:` with every one of these names. A search that returns none of the controls a seat could load shows nothing, and the seat does not pass. Nor does a seat whose search answered with an error or with anything but a list of tool names, whose transcript holds no list of loadable tools, or in whose transcript the runtime wrote an error.

| Seat | Passes | Model | Effort | Role file | Withheld names listed | Loadable | Withheld and loadable | Called | Searched as asked | Controls returned | Withheld and returned | Weighted tokens |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| balance.lead | yes | opus | high | team-lead | 6 of 6 | 2 | none | ToolSearch | yes | 1 of 1 | none | 21,625 |
| balance.research-lead | yes | fable | high | analyst | 6 of 6 | 2 | none | ToolSearch | yes | 1 of 1 | none | 21,825 |
| balance.simulation-analyst | yes | fable | medium | analyst | 6 of 6 | 2 | none | ToolSearch | yes | 1 of 1 | none | 21,110 |
| balance.encounter-analyst | yes | sonnet | high | analyst | 6 of 6 | 2 | none | ToolSearch | yes | 1 of 1 | none | 15,579 |
| balance.experiment-analyst | yes | sonnet | high | analyst | 6 of 6 | 2 | none | ToolSearch | yes | 1 of 1 | none | 15,959 |
| player-experience.lead | yes | fable | high | team-lead | 6 of 6 | 2 | none | ToolSearch | yes | 1 of 1 | none | 22,028 |
| player-experience.research-lead | yes | fable | high | analyst | 6 of 6 | 2 | none | ToolSearch | yes | 1 of 1 | none | 21,655 |
| player-experience.playtest-coordinator | yes | sonnet | high | analyst | 6 of 6 | 2 | none | ToolSearch | yes | 1 of 1 | none | 16,719 |
| player-experience.research-analyst | yes | sonnet | high | analyst | 6 of 6 | 2 | none | ToolSearch | yes | 1 of 1 | none | 16,484 |
| art.lead | yes | fable | high | team-lead | 6 of 6 | 2 | none | ToolSearch | yes | 1 of 1 | none | 22,448 |
| art.art-director | yes | fable | high | artist | 6 of 6 | 2 | none | ToolSearch | yes | 1 of 1 | none | 23,207 |
| art.sprite-artist | yes | sonnet | high | artist | 6 of 6 | 2 | none | ToolSearch | yes | 1 of 1 | none | 22,996 |
| art.animation-artist | yes | sonnet | high | artist | 6 of 6 | 2 | none | ToolSearch | yes | 1 of 1 | none | 23,196 |
| art.environment-artist | yes | sonnet | high | artist | 6 of 6 | 2 | none | ToolSearch | yes | 1 of 1 | none | 24,061 |
| art.visual-qa | **no** | sonnet | low | inspector | 6 of 6 | 0 | none | nothing | no search | no search | none | 10,014 |
| engineering.lead | yes | opus | high | team-lead | 6 of 6 | 2 | none | ToolSearch | yes | 1 of 1 | none | 21,460 |
| engineering.architect | yes | fable | high | analyst | 6 of 6 | 2 | none | ToolSearch | yes | 1 of 1 | none | 21,545 |
| engineering.gameplay-programmer | yes | sonnet | high | coder | 6 of 6 | 92 | none | ToolSearch | yes | 2 of 2 | none | 52,086 |
| engineering.infrastructure-programmer | yes | sonnet | high | coder | 6 of 6 | 92 | none | ToolSearch | yes | 2 of 2 | none | 61,836 |
| engineering.graphics-programmer | yes | sonnet | high | coder | 6 of 6 | 92 | none | ToolSearch | yes | 2 of 2 | none | 52,346 |
| engineering.senior-coder | yes | opus | medium | senior-coder | 6 of 6 | 92 | none | ToolSearch | yes | 2 of 2 | none | 50,293 |
| engineering.code-reviewer | yes | sonnet | medium | code-reviewer | 6 of 6 | 4 | none | ToolSearch | yes | 1 of 1 | none | 13,716 |
| documentation-routine | **no** | haiku | medium | doc-keeper | 6 of 6 | 2 | none | nothing | no search | no search | none | 17,942 |
| documentation-architectural | yes | sonnet | high | doc-keeper | 6 of 6 | 2 | none | ToolSearch | yes | 1 of 1 | none | 23,475 |
| qa-release | yes | sonnet | high | qa-release | 6 of 6 | 4 | none | ToolSearch | yes | 1 of 1 | none | 15,374 |

## What failed

- `art.visual-qa`: its transcript holds no list of the tools that can be loaded later; the search was not made as asked: it made no call of the tool search
- `documentation-routine`: the search was not made as asked: it made no call of the tool search

## Totals

- Seats planned: 25; pass: 23; do not pass: 2
- Weighted tokens of the seats' agents, as `agent_cost.py` weighs them: 628,979
- Agents in the folder that name no seat, and are judged for none: 178
