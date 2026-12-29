---
id: TLS-093
team: tools
title: Tokens per agent and ticket are typed in by hand or missing: read them from the agents' own transcripts
status: approved
needs_owner: no
size: small
seen: 1
found_by: orchestrator, Dec 29 (the owner's directive, section 11)
evidence: agents/results/architecture-audit.md, section 14, rule 5
tokens: 0
---

## What
`agents/teams/README.md` asks for every ticket's tokens, and the owner's directive of Dec 29 for tokens per agent,
ticket, game and round. Today a coder reports its own number or nobody does (65 of 251 closed tickets have none),
and the three tickets of the first batch each got a third of a shared total. The numbers exist: every agent the
session starts leaves a transcript on the machine with its model and the tokens of every message.


## Proposed change
New `agents/orchestrator/agent_cost.py` (plain `python3`): reads the folder of one workflow run or of the
session's agents, and prints one row per agent: its label, its model as the runtime recorded it, messages, input,
cache-write, cache-read and output tokens, and the weighted sum the allowance counts (input 1, cache write 1.25,
cache read 0.1, output 5). `--by-ticket` adds up rows whose label ends with a ticket's id. No session id, agent id
or path of the machine is printed: the rows are meant for tickets and `agents/results/rounds.md`. Built by the
orchestrator, reviewed by an agent that did not build it.

## Accepted when
- `python3 -m unittest discover -s agents/orchestrator/tests` passes with a test that builds a made-up transcript
  folder (two agents, one message repeated as the stream repeats it) and checks the sums, the weights and that no
  id appears in the output.
- Run on the first batch's real transcripts, it gives the tokens of TLS-088, TLS-089 and DOC-003 each, and their
  three tickets get the real numbers.

## Paths
`agents/orchestrator/agent_cost.py`, `agents/orchestrator/tests/test_agent_cost.py`.


## Log
