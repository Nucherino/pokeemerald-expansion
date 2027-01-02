---
id: TLS-311
team: tools
owner_team: engineering
title: The story check's fight driver picks the next Pokemon when the game asks for one
status: complete
resume: -
priority: normal
needs_owner: yes
owner_yes: 2027-01-01: For TLS-311, fix the driver, with a test, and change nothing in what a run must show to pass [the owner's own words, Jan 1, 2027, about 18:00 UTC]
size: normal
seen: 1
found_by: orchestrator
evidence: -
depends_on: -
paths: tests/play/story_check.py, tests/play/check_harness.py, tests/README.md
assignee: coder-36
reviewer: merge.reviewer-3
tests: uv run tests/play/check_harness.py; uv run tests/play/story_check.py DRAGON
tokens: 0
---

## What
Found on Jan 1, 2027 when the thirteenth landing's story check failed for Dragon (17 types passed), on a check machine and again on the session's machine. A senior coder traced it: the game is right. In the rival's fight in Lilycove the rival's Ice team is drawn from the type's lists, which BAL-041 changed (base: Galarian Darmanitan, Minun, Jynx, Froslass; batch: Arctozolt, Jynx, Vanillish, Froslass). Rayquaza was paralysed, Froslass moved first with Destiny Bond, both fainted, and with a Pokemon of the rival's still to come the game asked for the player's next Pokemon (CB2_UpdatePartyMenu, Task_HandleChooseMonInput). Run.fight() in tests/play/story_check.py (about line 433) returns whenever the screen is not BattleMainCB2: it takes the party menu for the fight's end and never picks a replacement, so every later step fails. A real player picks one and the fight goes on (tried by hand: Axew chosen, fight won, scene ended). The probe stuck in 3 of 10 fights on the batch and 0 of 40 on the base, so a green rerun proves nothing.

## Expected outcome
A story run in which the player's Pokemon faints while the fight goes on does what a player does: it picks the next Pokemon that can fight and plays the fight to its end. What a run must show to pass is unchanged: no step is skipped, softened or retried for this.

## Proposed change
In Run.fight(): when the game waits in the party menu for a replacement during a fight, choose the first party member that can fight (not an Egg, HP above 0), confirm, and go on with the fight. If no member can fight, the fight is lost as the game has it. A test drives one staged fight in which the lead faints with another of the foe's to come, and fails without the change. This changes a check's script, so it is the owner's to allow, and at its landing the guard for check scripts asks a second party's word.

## Accepted when
The new test fails on the old driver and passes on the new one. uv run tests/play/story_check.py DRAGON passes on the variety batch's ROM in three runs out of three, and the probe that stuck in 3 of 10 fights sticks in none of 10. The story check's other steps and what they judge are unchanged (the diff shows no changed assertion). tests/README.md says in one sentence what the driver does when a Pokemon faints.

## Decided
2027-01-02: complete. QA's word ready at f8ba2de1 and a merge reviewer's accept at the same commit; on dev with the fifteenth landing (374c69dc)


## Log
- 2027-01-01, the orchestrator: section 'What' written.
- 2027-01-01, the orchestrator: section 'Expected outcome' written.
- 2027-01-01, the orchestrator: section 'Proposed change' written.
- 2027-01-01, the orchestrator: section 'Accepted when' written.
- 2027-01-01, the orchestrator: paths set to 'tests/play/story_check.py, tests/play/check_harness.py, tests/README.md' (it was '-').
- 2027-01-01, the orchestrator: tests set to 'uv run tests/play/check_harness.py; uv run tests/play/story_check.py DRAGON' (it was '-').
- 2027-01-01, the orchestrator: size set to 'normal' (it was 'small').
- 2027-01-01, the orchestrator: needs_owner set to 'yes' (it was 'no').
- 2027-01-01, the orchestrator: discovered to analyzed.
- 2027-01-01, the orchestrator: analyzed to proposed.
- 2027-01-01, the orchestrator: the owner's yes of 2027-01-01 recorded: "For TLS-311, fix the driver, with a test, and change nothing in what a run must show to pass [the owner's own words, Jan 1, 2027, about 18:00 UTC]"
- 2027-01-01, the orchestrator: proposed to approved.
- 2027-01-01, the orchestrator: assignee set to 'coder-36' (it was '-').
- 2027-01-01, the orchestrator: approved to implementing.
- 2027-01-01, coder-36: Built at bcd22755 (branch t/TLS-311; tests/README.md, tests/play/check_harness.py, tests/play/story_check.py; 97 lines added, 7 removed; no step or assertion changed). Run.fight(): off the battle screen it returns only when fight_goes_on() is false (gMain.inBattle off or gBattleOutcome set); otherwise send_next() waits, or in the send-out party menu sends the first Pokemon that is no Egg and has HP above 0; one added press of A answers the wild 'Use next Pokemon?' prompt. New test check_fight_sends_next in check_harness.py (Roxanne and a wild Regirock): the old driver fails it ('the driver left the fight at CB2_InitPartyMenu with outcome 0, wanted 1'). check_harness exit 0; story check DRAGON three times clean (831 s, 772 s, 696 s), WATER once clean (857 s); the Lilycove fight replayed ten times: 0 stuck, the lead fainted in 4, all 4 reached the party screen and won. tools_check 262 OK; the orchestrator's tests 1010 OK. Not run: the other 16 types. Not handled: a tag battle's party layout (none in the story check's list of bosses).
- 2027-01-01, the orchestrator: implementing to testing.
- 2027-01-01, the orchestrator: reviewer set to 'tools.reviewer-26' (it was '-').
- 2027-01-01, tools.reviewer-26: verdict accept for commit bcd2275521e860b1d0a86a4ddce1ecd8d45c576d: Review at bcd22755: accept, no must-fix. 'Nothing changed in what a run must show' holds: no assertion, step, expected value or exit path differs; the added A changes only how the driver plays (it answers 'Use next Pokemon?' with yes; without it the test's wild fight ends as ran away). The fight loop stays capped at 4000 steps; a loss still ends as outcome 2. Ran: check_harness ok; the old fight() fails the trainer and the wild case; scratch probes: an Egg is skipped, all fainted loses, a double battle refuses the partner already out and then wins; DRAGON -j 2 clean in 720 s; DRAGON rivals only, 6 runs clean, one with a faint, a replacement and a win; PSYCHIC rivals and bosses clean; tools_check 262 OK. Not must-fix: other screens in the middle of a battle (Revival Blessing, the move-learn summary) now wait out the cap and report 'a battle did not end'; a multi battle's layout differs (not reached by the story check); the test does not cover an Egg.
- 2027-01-01, the orchestrator: testing to review.
- 2027-01-01, qa-release: verdict ready for commit f8ba2de1f191edd228b3cf1cba8f9a123e5a66c1: QA at f8ba2de1 (agents/work/ideas-1/reviews/qa-tools15.md): ready. The batch's checks there: the orchestrator's tests 1100 OK, tools_check 275 OK, docs_check, reference pages, check_config and the ticket check clean.
- 2027-01-02, merge.reviewer-3: verdict accept for commit f8ba2de1f191edd228b3cf1cba8f9a123e5a66c1: Merge review at f8ba2de1: whole; only tests/README.md differs (TLS-161, DOC-068).
- 2027-01-02, the orchestrator: reviewer set to 'merge.reviewer-3' (it was 'tools.reviewer-26').
- 2027-01-02, orchestrator: review to complete. QA's word ready at f8ba2de1 and a merge reviewer's accept at the same commit; on dev with the fifteenth landing (374c69dc)
