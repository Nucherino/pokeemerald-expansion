---
id: DOC-003
team: docs
owner_team: documentation
title: Nine places where a document or comment no longer says what the code does
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: orchestrator, Dec 29 (audit K10, K14-K17, K19-K22)
evidence: agents/results/architecture-audit.md, section 8.1
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 996857
---

## What
Nine places where a document or a comment says something the code does not do (the audit's section 8.1):
- K10 `agents/sim/README.md` (near line 239): the `config` hash is said to cover the commit. It covers the ROM, the
  save, the team shapes, the emulator binary and two scripts, not the commit (`agents/sim/sim.py:463-475`).
- K14 `agents/teams/README.md`: every ticket records its tokens. 65 of the 251 closed tickets have none.
- K15 `agents/mcp/play_tools.py:9`: "Nothing here writes the game's memory." The tools write it: a boss at 1 HP
  after five losses, options, the clock, boulders.
- K16 the players are told to call `stop` when their run is over (`agents/mcp/play/books.py:261,263`), a tool they
  are not allowed (`agents/players/playthrough.py:57-58,69,186`).
- K17 `agents/README.md` and `docs/HANDOFF.md`: `agents/saved_runs/` holds the last round's games only (the handoff
  adds: without pictures). It holds round 4 (126 games) with 2,186 pictures, and nothing of round 5.
- K19 `docs/HANDOFF.md` says `check_double_ko.py` is not in the workflow, and `docs/WORKFLOWS.md` (line 64) leaves
  it out of the list of GitHub's checks. It is in `.github/workflows/ci.yml`.
- K20 `docs/DESIGN.md:369-372` describes the simulator's teams as before BAL-024, against lines 189-190 of the same
  file; line 190 says "within 5 points on average" where the report it names gives a mean gap of 6.
- K21 `docs/WORKFLOWS.md` (lines 32, 97) and `docs/DESIGN.md:359` give `screens.py OUT` without `--run`; its
  default saved run (`water-average-0-r3x54`, `tests/play/screens.py:387`) is not in the repository. `bosses.py`,
  `moves.py` and `grind.py` in `agents/players/` default to old round tags too.
- K22 `agents/players/README.md:20` lists `watch_usage.sh` as live. It only watches a tmux session named `agents`,
  which nothing creates: it ends at once and stops nothing.


## Proposed change
Put each right in the document or comment, in plain words, changing as little as possible:
- K10, K15, K17, K19, K20, K22: say what the code does. Check each against the code first; where the audit is
  wrong, say so in the log and leave the place alone.
- K14: say what is true (tokens are recorded from the round they were first asked for; older tickets and some the
  orchestrator built have none), not a rule nobody kept.
- K16: tell the players what they can do when their run is over (the wording only; do not change which tools they
  are allowed).
- K21: the documents give `screens.py OUT --run RUN` with a run that exists in `agents/saved_runs/`, and
  `screens.py`'s default becomes a run that exists, or no default with a clear message. For the three players'
  scripts, say in their help and in `agents/players/README.md` that the tag must be given; change a default only
  where the old one cannot work.
- `python3 tests/docs_check.py` passes. `docs/HANDOFF.md`'s top block (Dec 29, 17:30 UTC) is the orchestrator's:
  do not edit it; K19's line further down is yours.
- Do not touch `agents/sim/sim.py`, `agents/sim/real_teams.py` or `agents/results/architecture-audit.md`.


## Log
- coder, Dec 29: all nine places checked against the code and put right (K10, K14 to K17, K19 to K22). K16 is wording only: the players' last message no longer tells them to call `stop`. `screens.py` now defaults to `water-average-0-r4e`, which exists, and names a missing save before it makes a folder; `bosses.py`, `moves.py` and `grind.py` ask for the tag (their old defaults named rounds that are in no branch). K15 is wider than the audit said: two more places where the tools write the game's memory are listed.
- reviewer (an agent that did not build it), Dec 29: accepted; no test was asked for (documents, comments, small argument handling). Two notes: the 1 HP rule holds for any trainer lost to five times, not only bosses (wording put right by the orchestrator); nobody had taken pictures with the new default.
- orchestrator, Dec 29: read every line. On the built checkout, with TLS-089 merged too: smoke 55 of 55; `screens.py` with the new default: 96 pictures, none blank, exit 0; `story_check.py -j 4 --bosses FLANNERY_1 FIRE`: 1 of 1 type clean in 430 s (before TLS-089 the same line played all 18 types); `check_play.py` whole: passed (`books.py` changed); `docs_check.py`: 0 missing. Seen and left: `agents/README.md`'s row for `results/` still calls round 4's digests the last round's. Tokens: a third of the batch's 1,039,308 (see TLS-088).
- Dec 29, orchestrator: `tokens` corrected. The first number was a third of the batch's total as the workflow tool gave it, which is not what the allowance counts. Now: this ticket's own agents (builder, reviewer, fixer), weighted input 1, cache write 1.25, cache read 0.1, output 5, by `agents/orchestrator/agent_cost.py` (TLS-093).
