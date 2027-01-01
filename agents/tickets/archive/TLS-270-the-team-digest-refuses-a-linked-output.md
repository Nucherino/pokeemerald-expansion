---
id: TLS-270
team: tools
owner_team: engineering
title: The team digest refuses a linked output file and reads a damaged game file as damaged
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: 2026-12-31: Best for us: approved, parked. They stay approved with your yes, and one is built only when it blocks work on the game. [The option the owner chose, as it was put to them on Dec 31 for this ticket and eight others; answered at 12:26 UTC.]
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 31: the last follow-ups that reviewers passed on (the interviewer between two sessions, the team digest, a proposal round's guide, one sentence on the standing yes)
evidence: the reviewers of TLS-262 on Dec 31 (that ticket's Log, the orchestrator's line after the second look, and the look at the merged commit 8a2b1206); `agents/orchestrator/team_digest.py`, `MAPS_WORDS`, the screen row "the quest log (START, QUESTS)" with the pattern `quest`, and the lines that write `teams.json`
depends_on: -
paths: agents/orchestrator/team_digest.py, agents/orchestrator/tests/test_team_digest.py, agents/orchestrator/digest.py
assignee: coder-21
reviewer: tools.reviewer-7
tests: python3 -m unittest discover -s agents/orchestrator/tests -p "test_team_digest.py"
tokens: 0
---

## What
Six small faults of the script that sorts a play round by team, none of them met in round 4's stored games.
With `--out FOLDER` the script refuses a folder among the stored results, but a `teams.json` in another
folder that is a hard link to a stored file is written through, so a stored result could change. A game's
`status.json` whose list of places is a single string is read letter by letter. The screen "the quest log"
is found by the letters `quest`, which also match "question". The script ends with an error when its output
is piped into a command that stops reading early. Two phrases of the maps' words ("way through", "ladder")
match reports that are not about a place. The test of the maps' words does not hold each phrase.

## Expected outcome
The script cannot write through a link into the stored results, says so when a game's file is not in the
form it reads, and counts neither "question" as the quest log nor an unrelated report as a place.

## Proposed change
`team_digest.py` refuses an output file that is a link (hard or symbolic) or has more than one name; treats
a `status.json` whose places are not a list as a file not read (counted under "lines and files not read");
matches the quest log by whole words; ends quietly when its reader stops; the two noisy phrases are taken
out or narrowed. One test for each in `test_team_digest.py`, and the test of the maps' words names every
phrase.

## Accepted when
- A test with a `teams.json` that is a hard link to a file in a made-up stored folder: the script refuses and
  the file is unchanged.
- A test with a `status.json` whose places are one string: the game is counted as not read, no place of one
  letter appears.
- A test: a report that says "question" is not counted for the quest log.
- The script piped into `head -1` ends without an error.
- On round 4 (`python3 agents/orchestrator/team_digest.py r4`) the first line still reads 126 games and
  "lines and files not read: 0"; the ticket's Log names every count that changed and why.

## Decided
2027-01-01: complete. On dev with the fourteenth landing of Jan 1, 2027 (43d82578): the reviewer's accept and QA's ready stand for the files as landed.


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-bi.md.
- 2026-12-31, orchestrator: paths set to 'agents/orchestrator/team_digest.py, agents/orchestrator/tests/test_team_digest.py, agents/orchestrator/digest.py' (it was 'agents/orchestrator/team_digest.py, agents/orchestrator/tests/test_team_digest.py').
- 2026-12-31, orchestrator: Passed on from QA of the last batch at 7f5a8d94 (Dec 31; the Logs of TLS-262 and DOC-040 hold QA's own lines), to be built with this ticket: (1) the interviewer accepts an opener in any case and stores it as written, the digest expects a capital 'About', so such an answer counts as without an opener and reaches no team (QA's stand-in round: 'about your team: how?' gave no topic and no team); (2) 'every count is a floor' is not true of the word counts: QA read 20 reports a team and found 18 of story's, 17 of maps' and 17 of text's to belong, so a count can be too high; (3) for sprites, ui and maps the output's sentence 'a play round cannot show this: what a player wrote about a picture it was shown is evidence' reads as the opposite of what is meant; (4) --out refuses only the stored folders of the repository it reads, so from a worktree another checkout's stored results could be written into; (5) the pairing test compares the openers, not which teams read each topic; (6) the head of agents/orchestrator/digest.py still says the themes are the five things the interviewer's brief covers, and the brief has eight topics (the paths gain that file).
- 2026-12-31, orchestrator: proposed to approved. A follow-up that changes no rule (the owner, O29): approved by the orchestrator on Dec 31 with QA's six points added; to be built before the first play test's digests are read.
- 2026-12-31, orchestrator: Not built before the owner's answer to point 70 of agents/results/audit-dec30/owner-questions-4.md. The orchestrator approved this follow-up itself; on Dec 31 two reviewers that had approved none of the audit's follow-ups found that it brings a new fault of a check, a change of the push gate or a new refusal, or could not rule it out, and the owner's rule of Dec 30 (the ledger, O29) says such a follow-up is asked first. The ticket tool has no way back from approved to proposed, so this line and the handoff hold it. On the owner's yes: `set needs_owner yes`, then `yes` with the owner's words.
- 2026-12-31, orchestrator: the owner's yes of 2026-12-31 recorded: "Best for us: approved, parked. They stay approved with your yes, and one is built only when it blocks work on the game. [The option the owner chose, as it was put to them on Dec 31 for this ticket and eight others; answered at 12:26 UTC.]"
- 2027-01-01, the orchestrator: assignee set to 'coder-21' (it was '-').
- 2027-01-01, the orchestrator: approved to implementing.
- 2027-01-01, coder-21: Built on a machine of its own (branch claude/build-slot-10, b4b92b8f, 7 minutes): team_digest.py refuses a teams.json that is a link or has a second name, and the stored folders of another checkout; places in status.json that are not a list of names count as not read; the quest log is matched by whole words; a reader that stops reading ends it quietly; maps' words narrowed. Round 4 before and after (126 games, not read 0, unchanged): maps reports 169 to 160; reports under several teams 278 to 275; under no team 781 to 786; quest log ui reports 128 to 125. Unsure: one dropped report is about a blocked place ('the only way through'). For the merge, outside the paths: docs/WORKFLOWS.md near 1343 to 1349 and agents/teams/README.md line 295 ('every count is a floor').
- 2027-01-01, the orchestrator: implementing to testing.
- 2027-01-01, the orchestrator: reviewer set to 'tools.reviewer-7' (it was '-').
- 2027-01-01, tools.reviewer-7: verdict accept for commit b4b92b8f54d8a883ad7bc8299acdbcd84e5ddb96: The machine's reviewer: accept after 1 fix round (--out through a folder not yet made and then .. passed the link refusal, fixed). Not must-fix: one report of a blocked place is no longer counted for maps.
- 2027-01-01, the orchestrator: testing to review.
- 2027-01-01, qa-release: verdict ready for commit 137b041ae6c3cdeffec08292ae431332122e429a: QA of the joined batch (137b041a): ready; its 25 tests pass; the counts of the log hold. Should-fix: docs/WORKFLOWS.md line 1351 and agents/teams/README.md line 295 still say 'every count is a floor'.
- 2027-01-01, the orchestrator: review to complete. On dev with the fourteenth landing of Jan 1, 2027 (43d82578): the reviewer's accept and QA's ready stand for the files as landed.
