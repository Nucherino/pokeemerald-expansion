---
id: TLS-322
team: tools
owner_team: engineering
title: The smoke test counts a first battle that the wild Pokémon flees as a fault
status: complete
resume: -
priority: normal
needs_owner: yes
owner_yes: 2027-01-02: Count it as passed when the wild Pokémon fled and the starter was at 20% HP or less, and print how often it happened (heavily recommended: the usual practice and the best fit)
size: small
seen: 1
found_by: bugs.reviewer-34
evidence: agents/results/builds/BUG-025.from-dbb1d40e.json, the review's findings: AI_FirstBattle (app/src/battle_ai_main.c) makes the wild Pokémon flee when the starter has 20% HP or less; smoke.py reports battle outcome 6 as a failure
depends_on: -
paths: tests/play/smoke.py, tests/README.md, tests/play/check_smoke.py
assignee: coder-65
reviewer: tools.reviewer-34
tests: uv run tests/play/smoke.py -j 4; python3 tests/docs_check.py; python3 tests/evidence_check.py
tokens: 0
---

## What
In the first battle the base game makes the wild Pokémon flee when the starter has 20% of its HP or less (AI_FirstBattle in app/src/battle_ai_main.c), so a new player cannot lose. tests/play/smoke.py counts every outcome but 1 (won) as a fault, so a run fails on bad luck now and then (one case in 12 runs of 55 on BUG-025's machine).

## Expected outcome
The smoke test passes a first battle that ended the way the game is built to end it, and shows how often that happened.

## Proposed change
In tests/play/smoke.py: battle outcome 6 (the wild Pokémon fled) counts as passed when the starter's HP at the end is 20% of its maximum or less; the case's line says 'fled' and the run's last lines print how many cases ended so. Outcome 6 with more HP than that, and every other outcome but a win, stays a fault as today. tests/README.md says it in one sentence.

## Accepted when
A test of the verdict's function (no emulator): won passes; fled at 20% passes and is counted; fled at 21% fails; lost fails. It fails on today's code. uv run tests/play/smoke.py -j 4 gives 55 of 55 and prints the count. python3 tests/evidence_check.py ends with '0 changed or missing'.

## Decided
2027-01-02: complete. Landed on dev with the seventeenth landing (19 checks here and five story parts on check machines, five guards' words from a second party); QA's ready and the reviewer's accept are on the ticket.


## Log
- 2027-01-02, the orchestrator: section 'What' written.
- 2027-01-02, the orchestrator: section 'Expected outcome' written.
- 2027-01-02, the orchestrator: section 'Proposed change' written.
- 2027-01-02, the orchestrator: section 'Accepted when' written.
- 2027-01-02, the orchestrator: paths set to 'tests/play/smoke.py, tests/README.md, tests/play/check_smoke.py' (it was '-').
- 2027-01-02, the orchestrator: tests set to 'uv run tests/play/smoke.py -j 4; python3 tests/docs_check.py; python3 tests/evidence_check.py' (it was '-').
- 2027-01-02, orchestrator: discovered to analyzed.
- 2027-01-02, orchestrator: analyzed to proposed.
- 2027-01-02, the orchestrator: the owner's yes of 2027-01-02 recorded: "Count it as passed when the wild Pokémon fled and the starter was at 20% HP or less, and print how often it happened (heavily recommended: the usual practice and the best fit)"
- 2027-01-02, orchestrator: proposed to approved. The owner's yes of Jan 2, 2027, on the question with its three options.
- 2027-01-02, the orchestrator: assignee set to 'coder-65' (it was '-').
- 2027-01-02, orchestrator: approved to implementing.
- 2027-01-02, coder-65: Built in a worktree of its own (8b8b2040, cherry-picked). verdict() passes outcome 1, or outcome 6 when 100 * hp // max_hp <= 20, rounded down like the game's GetHealthPercentage; the starter's HP is read at the battle's end, before Route 101 heals. tests/play/check_smoke.py passes and fails with the old verdict ('fled with 20% HP passes as fled'). smoke 55 of 55 twice with '0 of 54 ... fled'; a forced low-HP case in the real game gave 'ok fled: CHARMANDER Lv5 HP 2/19'. docs check and evidence check clean; test_pre_push 80, test_routing 32, tools_check 275 pass. Not done: the gate's table is untouched (no rule names check_smoke.py; it would go into agents/config/test-routing.yaml beside smoke.py's, which is the owner's).
- 2027-01-02, the orchestrator: reviewer set to 'tools.reviewer-34' (it was '-').
- 2027-01-02, tools.reviewer-34: verdict accept for commit fcad730b6c3be388c0bb2ea47db460cf4317e49e: Accept, no must-fix. The test's rule is the game's (AI_FirstBattle flees when the starter's 100*hp/maxHP, rounded down, is 20 or less); the flight is decided first in the turn, so the HP cannot change before the end; outcome 6 comes only from the wild side running, and any flight above 20% still fails; smoke.py reads the first party place before anything heals; other outcomes fail and are named; a fled case gets the same later checks as a win; the gate's patterns, last line and exit code are unaffected; check_smoke.py fails on five wrong variants. Not must-fix: the count's total includes cases that failed before their battle ended; check_smoke.py does not cover the HP read; no rule of the gate's table runs check_smoke.py (the owner's table).
- 2027-01-02, orchestrator: implementing to testing.
- 2027-01-02, orchestrator: testing to review.
- 2027-01-02, qa-release: verdict ready for commit df8628db233ee151e486784d74ff1dea2384edbe: Ready. check_smoke.py passes; smoke passes and prints the count. In a checkout of its own at df8628db: make ok (ROM sha1 db867522, equal to the main checkout's); Monotype tests 192 of 192; smoke 55 of 55 four times, 0 of 54 fled; check_server, check_play, check_harness, double-KO check pass; docs, evidence, config, reference and ticket checks clean; tools_check 275 with only the expected failure (the six play jobs).
- 2027-01-02, orchestrator: review to complete. Landed on dev with the seventeenth landing (19 checks here and five story parts on check machines, five guards' words from a second party); QA's ready and the reviewer's accept are on the ticket.
