---
id: TLS-314
team: tools
owner_team: engineering
title: A script raises all trainers of a stretch by a number of levels
status: complete
resume: -
priority: normal
needs_owner: yes
owner_yes: 2027-01-01: Yes build those tickets of campaign piece 1 that a player cannot see and that need no choice, art, map or words from you [the owner's own words, Jan 1, 2027, about 18:00 UTC; which tickets those are was taken from the corrected table of agents/work/ideas-1/campaign-piece-1.md]
size: normal
seen: 1
found_by: The engineering lead, campaign piece 1
evidence: agents/work/ideas-1/campaign-piece-1.md, CAMP-3; agents/work/ideas-1/story-1-campaign-v4.md, "The ladder"
depends_on: -
paths: agents/orchestrator/raise_stretch.py, agents/orchestrator/tests/test_raise_stretch.py, agents/orchestrator/README.md, docs/WORKFLOWS.md, docs/ops/reference/commands.md
assignee: coder-44
reviewer: merge.reviewer-3
tests: python3 -m unittest agents/orchestrator/tests/test_raise_stretch.py; python3 -m unittest discover -s agents/orchestrator/tests; python3 agents/orchestrator/reference.py --check; python3 agents/orchestrator/check_config.py; python3 tests/docs_check.py
tokens: 0
---

## What
Campaign piece 1, draft CAMP-3 (agents/work/ideas-1/campaign-piece-1.md). A new Gym in the middle of the road makes the player stronger, so everyone after it must rise. The plan's model raises 294 trainers, and each later piece does it again. By hand that is slow and easy to get wrong. This ticket builds the tool only; it raises nobody. Every real use is a balance change and needs the owner's own yes.

Waits for: nothing of this piece, and it can be built first or beside the others. It shares docs/WORKFLOWS.md with DOC-038, TLS-238, TLS-242, TLS-252, TLS-253 and TLS-307, and TLS-307 holds agents/orchestrator/ as a whole: build it when none of these is in a builder's hands.

## Expected outcome
One command names a stretch of the road (from one Leader to the next) and the levels to add. It prints each trainer with the old and the new levels, and writes only when told to.

## Proposed change
- A script beside agents/orchestrator/level_curve.py that uses its list of stretches, so both mean the same trainers.
- It changes only the lines "Level: N" of the chosen trainers in app/src/data/trainers.party. Without the word to write it changes nothing.
- The caller says which level the stretch's Leader has now. If the file says another, the script refuses: so a second run does nothing.
- Rematches and trainers placed elsewhere (the grunts at the legendary spots) are left out unless named, and the list says so. The rival and Wally are not in that file (app/src/monotype/data/rivals.h); the script names them as not raised.
- A level above 100 is refused with the trainer's name.

## Accepted when
- agents/orchestrator/tests/test_raise_stretch.py works on a small made-up copy, never on the game's file, and shows: the right trainers, the right levels, every other byte untouched; nothing written without the word; a second run refused; a level above 100 refused; a rematch left out and, when named, raised. It fails without the script.
- The command stands in docs/WORKFLOWS.md, in agents/orchestrator/README.md and on the reference page that reference.py writes.
- An old save loads and shows no difference to a player: no file under app/ changes in this ticket.

## Decided
2027-01-02: complete. QA's word ready at f8ba2de1 and a merge reviewer's accept at the same commit; on dev with the fifteenth landing (374c69dc)


## Log
- 2027-01-01, the orchestrator: filed as proposed from campaign-piece-1-first-four.md.
- 2027-01-01, the orchestrator: the owner's yes of 2027-01-01 recorded: "Yes build those tickets of campaign piece 1 that a player cannot see and that need no choice, art, map or words from you [the owner's own words, Jan 1, 2027, about 18:00 UTC; which tickets those are was taken from the corrected table of agents/work/ideas-1/campaign-piece-1.md]"
- 2027-01-01, the orchestrator: proposed to approved.
- 2027-01-01, the orchestrator: assignee set to 'coder-44' (it was '-').
- 2027-01-01, the orchestrator: approved to implementing.
- 2027-01-01, coder-44: Built on a machine (slot 1, from 4356d030, 10 minutes) and merged into the session branch. New agents/orchestrator/raise_stretch.py BOSS --leader LEVEL --add N [--also NAME ...] [--write], with its test and its lines in docs/WORKFLOWS.md, the orchestrator's README and the command reference. A stretch is level_curve.py's trainers up to BOSS, and BOSS; it changes only the digits of the Level lines, and only with --write; rematches, the grunts at the legendary spots and every trainer a script fights that is in no stretch are listed as left out. To know before a real use: the stretch to SIDNEY raises Sidney but not the other four of the League unless named; name everything in one run, a second is refused; the refusal above 100 looks at the file's levels only, not at the shifts by type. No trainer's level changed: run only on a scratch copy. test_raise_stretch 10 OK; test_reference 48 OK; the whole folder of the orchestrator's tests not run.
- 2027-01-01, the orchestrator: implementing to testing.
- 2027-01-01, the orchestrator: reviewer set to 'tools.reviewer-27' (it was '-').
- 2027-01-01, tools.reviewer-27: verdict accept for commit e5ca528f6bf6f391e273dfcd2336028c730eaa41: Review on the machine at 908d542e: accept after one fix round (must-fix, fixed: 36 trainers in no stretch were neither raised nor listed). Open, none must-fix: --also takes any trainer of the file without comment; the file is written in place, not atomically; the heading reads '1 levels up'.
- 2027-01-01, the orchestrator: testing to review.
- 2027-01-01, qa-release: verdict ready for commit f8ba2de1f191edd228b3cf1cba8f9a123e5a66c1: QA at f8ba2de1 (agents/work/ideas-1/reviews/qa-tools15.md): ready. The batch's checks there: the orchestrator's tests 1100 OK, tools_check 275 OK, docs_check, reference pages, check_config and the ticket check clean.
- 2027-01-02, merge.reviewer-3: verdict accept for commit f8ba2de1f191edd228b3cf1cba8f9a123e5a66c1: Merge review at f8ba2de1: whole; only WORKFLOWS.md differs (DOC-068).
- 2027-01-02, the orchestrator: reviewer set to 'merge.reviewer-3' (it was 'tools.reviewer-27').
- 2027-01-02, orchestrator: review to complete. QA's word ready at f8ba2de1 and a merge reviewer's accept at the same commit; on dev with the fifteenth landing (374c69dc)
