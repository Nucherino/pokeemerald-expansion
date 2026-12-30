---
id: TLS-215
team: tools
owner_team: engineering
title: The guard over the build's files: the data file and the scripts that the build turns into rules or runs
status: implementing
resume: -
priority: low
needs_owner: yes
owner_yes: 2026-12-30: Best for us: scripts only. The guard also names the scripts the build runs, not the music list; the limit is written where the guard is described (ticket TLS-215, built now). [The option the owner chose, as it was put to them on Dec 30; answered at 19:31 UTC.]
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: from an accident on the orchestrator's machine and from five reviews
evidence: TLS-199's Log (Dec 30): the builder's and the reviewer's notes and the orchestrator's decision (4); `app/audio_rules.mk` turns each line of `app/sound/songs/midi/midi.cfg` into a make rule and its options; the build runs `app/check_history.sh` and Python under `app/tools/`; `agents/config/test-routing.yaml`, the guard `gate-inputs`, names make files only
depends_on: -
paths: agents/config/test-routing.yaml, agents/orchestrator/tests/test_routing.py, docs/ops/reference/push-gate-checks.md
assignee: coder-175
reviewer: -
tests: cd agents/orchestrator/tests && python3 -m unittest test_routing test_pre_push test_reference; python3 agents/orchestrator/reference.py --check
tokens: 0
---

## What
Since TLS-199 a push that changes a make file of the game's build needs a second party's word. A line of
`app/sound/songs/midi/midi.cfg` becomes a make rule with its options, and the build runs a shell script and
Python tools of the repository: a change of one of these can change what the build does as a make file can,
and needs no second party's word.

## Expected outcome
The owner decides how far the guard reaches: the list of music (`midi.cfg`) changes whenever a song is added,
so a guard on it asks a second party's word for ordinary game work.

## Proposed change
One of three, the owner's choice: the guard also names `midi.cfg` and the scripts the build runs; or only the
scripts (not the music list); or nothing changes and the limit stays written in `docs/WORKFLOWS.md`.

## Accepted when
- The chosen files are in the guard and a test finds them from the build's own files, or the limit is
  written where the guard is described.
- No path asks for fewer checks or guards than before.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-ap.md.
- 2026-12-30, orchestrator: Filed from TLS-199's builder and reviewer (Dec 30). The owner's choice of three (the ticket's Proposed change): the list of music is changed by ordinary game work, so a guard on it asks a second party's word for every new song.
- 2026-12-30, the orchestrator: the owner's yes of 2026-12-30 recorded: "Best for us: scripts only. The guard also names the scripts the build runs, not the music list; the limit is written where the guard is described (ticket TLS-215, built now). [The option the owner chose, as it was put to them on Dec 30; answered at 19:31 UTC.]"
- 2026-12-30, orchestrator: proposed to approved.
- 2026-12-30, the orchestrator: paths set to 'agents/config/test-routing.yaml, agents/orchestrator/tests/test_routing.py, docs/ops/reference/push-gate-checks.md' (it was 'agents/config/test-routing.yaml, agents/orchestrator/tests/test_routing.py, docs/ops/reference/push-gate-checks.md, docs/WORKFLOWS.md').
- 2026-12-30, the orchestrator: assignee set to 'coder-175' (it was '-').
- 2026-12-30, orchestrator: approved to implementing. to coder-175 (fixer coder-176); the commands document's sentence is written by the batch's one writer, so that file leaves this ticket's paths
