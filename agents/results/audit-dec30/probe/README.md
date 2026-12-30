# The seat probe: what each seat was given

Written by `agents/orchestrator/seat_probe.py collect`; `seats.json` holds the same and more. Not edited by hand.

The tool search's query holds the withheld names and two control tools, NotebookEdit and WebSearch. A seat passes only if it made that search, `select:` with every one of these names. A search that returns none of the controls a seat could load shows nothing, and the seat does not pass. Nor does a seat whose search answered with an error or with anything but a list of tool names, whose transcript holds no list of loadable tools, or in whose transcript the runtime wrote an error.

| Seat | Passes | Model | Effort | Role file | Withheld names listed | Loadable | Withheld and loadable | Called | Searched as asked | Controls returned | Withheld and returned | Weighted tokens |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| balance.lead | yes | fable | high | team-lead | 6 of 6 | 102 | none | ToolSearch | yes | 2 of 2 | none | 59,495 |
| balance.research-lead | yes | fable | high | analyst | 6 of 6 | 102 | none | ToolSearch | yes | 2 of 2 | none | 60,006 |
| balance.simulation-analyst | yes | fable | medium | analyst | 6 of 6 | 102 | none | ToolSearch | yes | 2 of 2 | none | 57,481 |
| balance.encounter-analyst | yes | sonnet | high | analyst | 6 of 6 | 102 | none | ToolSearch | yes | 2 of 2 | none | 56,192 |
| balance.experiment-analyst | yes | sonnet | high | analyst | 6 of 6 | 102 | none | ToolSearch | yes | 2 of 2 | none | 58,330 |
| player-experience.lead | yes | fable | high | team-lead | 6 of 6 | 102 | none | ToolSearch | yes | 2 of 2 | none | 20,358 |
| player-experience.research-lead | yes | fable | high | analyst | 6 of 6 | 102 | none | ToolSearch | yes | 2 of 2 | none | 20,380 |
| player-experience.playtest-coordinator | yes | sonnet | high | analyst | 6 of 6 | 102 | none | ToolSearch | yes | 2 of 2 | none | 19,816 |
| player-experience.research-analyst | yes | sonnet | high | analyst | 6 of 6 | 102 | none | ToolSearch | yes | 2 of 2 | none | 18,252 |
| art.lead | yes | fable | high | team-lead | 6 of 6 | 102 | none | ToolSearch | yes | 2 of 2 | none | 19,674 |
| art.art-director | yes | fable | high | artist | 6 of 6 | 102 | none | ToolSearch | yes | 2 of 2 | none | 36,914 |
| art.sprite-artist | yes | sonnet | high | artist | 6 of 6 | 102 | none | ToolSearch | yes | 2 of 2 | none | 37,215 |
| art.animation-artist | yes | sonnet | high | artist | 6 of 6 | 102 | none | ToolSearch | yes | 2 of 2 | none | 36,570 |
| art.environment-artist | yes | sonnet | high | artist | 6 of 6 | 102 | none | ToolSearch | yes | 2 of 2 | none | 37,190 |
| art.visual-qa | yes | sonnet | low | inspector | 6 of 6 | 102 | none | ToolSearch | yes | 2 of 2 | none | 34,862 |
| engineering.lead | yes | fable | high | team-lead | 6 of 6 | 102 | none | ToolSearch | yes | 2 of 2 | none | 19,834 |
| engineering.architect | yes | fable | high | analyst | 6 of 6 | 102 | none | ToolSearch | yes | 2 of 2 | none | 20,090 |
| engineering.gameplay-programmer | yes | sonnet | high | coder | 6 of 6 | 102 | none | ToolSearch | yes | 2 of 2 | none | 37,085 |
| engineering.infrastructure-programmer | yes | sonnet | high | coder | 6 of 6 | 102 | none | ToolSearch | yes | 2 of 2 | none | 38,620 |
| engineering.graphics-programmer | yes | sonnet | high | coder | 6 of 6 | 102 | none | ToolSearch | yes | 2 of 2 | none | 36,600 |
| engineering.senior-coder | yes | opus | medium | senior-coder | 6 of 6 | 102 | none | ToolSearch | yes | 2 of 2 | none | 56,967 |
| engineering.code-reviewer | yes | sonnet | medium | code-reviewer | 6 of 6 | 102 | none | ToolSearch | yes | 2 of 2 | none | 35,582 |
| documentation-routine | yes | haiku | medium | doc-keeper | 6 of 6 | 102 | none | ToolSearch | yes | 2 of 2 | none | 62,883 |
| documentation-architectural | yes | sonnet | high | doc-keeper | 6 of 6 | 102 | none | ToolSearch | yes | 2 of 2 | none | 36,948 |
| qa-release | yes | sonnet | high | qa-release | 6 of 6 | 102 | none | ToolSearch | yes | 2 of 2 | none | 37,279 |

## Totals

- Seats planned: 25; pass: 25; do not pass: 0
- Weighted tokens of the seats' agents, as `agent_cost.py` weighs them: 954,623
- Agents in the folder that name no seat, and are not judged: 0
