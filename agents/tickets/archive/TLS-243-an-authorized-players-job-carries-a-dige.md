---
id: TLS-243
team: tools
owner_team: engineering
title: An authorized players' job carries a digest of its settings
status: complete
resume: -
priority: normal
needs_owner: yes
owner_yes: 2026-12-31: Heavily recommended: yes, today. Any change after your yes makes the entry invalid until you say yes again. [The option the owner chose, as it was put to them on Dec 31; answered at 12:21 UTC.]
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 31: follow-ups from QA of batch M and from the reviews of TLS-235, TLS-157 and DOC-035
evidence: the build and review of TLS-157 (Dec 31, its Log): a setting of an authorized play job (the Badge its games end at, the model, the token bound) changed in `agents/orchestrator/authorized_jobs.json` after the owner's yes is noticed by no script at run time: `job_auth.py` checks the entry's form, `scheduler.py authorize` writes no digest into it; what notices the change is the push gate's guard `approvals` on the way to `dev`; and the comment in `agents/players/fleet.sh` (the play branch, about line 52) "job_auth.py lets none of them fall to a default" no longer holds for the Badge
depends_on: TLS-216
paths: agents/orchestrator/job_auth.py, agents/orchestrator/scheduler.py, agents/orchestrator/tests/test_scheduler.py, tests/tools_check.py, agents/players/fleet.sh, docs/WORKFLOWS.md
assignee: infrastructure-programmer
reviewer: code-reviewer
tests: cd agents/orchestrator/tests && python3 -m unittest test_scheduler; python3 tests/tools_check.py
tokens: 0
---

## What
The owner's yes for a players' job names its settings: which games, which model, the token bound for one
game, where the games end. The entry in the authorized list holds them, but nothing ties the yes to them:
the same entry with other settings is run. Today only the second party's word at the push to `dev` stands
between a changed entry and a machine.

## Expected outcome
`scheduler.py authorize` writes a digest of the entry's settings beside the owner's words; the play line
refuses an entry whose settings no longer fit its digest, with a line that says so. An entry without a
digest is refused. The list on `dev` is empty, so no entry has to be written again.

## Proposed change
`scheduler.py authorize` and `job_auth.py`: the digest (over the settings, the games, the commit, the ROM
and the last day) is written and checked; `fleet.sh`: the one comment is put right. Tests with made-up
lists. It changes what authorizes a players' job: the owner's yes.

## Accepted when
- A made-up entry whose Badge, model, bound or games are changed after `authorize`: the play line refuses.
- An entry as written by `authorize` runs the stand-in as before.
- No real list is written; no player runs.

## Decided
2026-12-31: complete. the reviewer accepted it and QA said ready at this commit


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-ay.md.
- 2026-12-31, orchestrator: Needs the owner's yes (it changes what authorizes a players' job); listed for the owner in the audit's final report and the handoff. Not built before. Until it is built, the control is the push gate's guard `approvals` on agents/orchestrator/authorized_jobs.json: a second party reads every change of an authorized entry on its way to `dev`.
- 2026-12-31, orchestrator: From TLS-216's reviewer (Dec 31; tried with made-up files at 56032ed0): nothing compares the round an authorized players' entry names with the round of the queue's job. A queue job of round r7 whose command is `JOB=r6-fire` is planned, and the play line lets it start under r6's entry in `spending.rounds`; its slot is counted under r7. It cannot start players without any entry. The approval's earlier form had no rounds, so this is not looser than before. It belongs to this ticket's digest (the entry and the job would name the same round), or to a small ticket of its own if this one is not approved.
- 2026-12-31, orchestrator: the owner's yes of 2026-12-31 recorded: "Heavily recommended: yes, today. Any change after your yes makes the entry invalid until you say yes again. [The option the owner chose, as it was put to them on Dec 31; answered at 12:21 UTC.]"
- 2026-12-31, orchestrator: proposed to approved. the owner's yes of Dec 31, 12:21 UTC
- 2026-12-31, orchestrator: assignee set to 'infrastructure-programmer' (it was '-').
- 2026-12-31, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: approved to implementing. the trial's games have ended and its job has left the list
- 2026-12-31, orchestrator: implementing to testing. built in a worktree; its tests ran there
- 2026-12-31, code-reviewer: verdict accept for commit 18d386e6fe726b8e76ff62be02daea0a8c1aa3db: The three findings and the non-object entry note are put right in the same worktree; test_scheduler.Authorize ran 7 tests, all OK, and nothing else was rerun.
- 2026-12-31, orchestrator: The line above: the reviewer's own words. First look: fix (a queue on dev that is not UTF-8 crashed job_auth.py, the guide did not say that the digest is no signature, fleet.sh's comment misled about END_BADGE); all four points are put right. For whoever changes the list later: scheduler.py's event refuses to record the end of a players' job whose authorized entry names another round.
- 2026-12-31, the orchestrator: reviewer set to 'code-reviewer' (it was 'code-reviewer').
- 2026-12-31, orchestrator: testing to review. merged into the audit's branch; QA reads this commit
- 2026-12-31, qa-release: verdict ready for commit 18d386e6fe726b8e76ff62be02daea0a8c1aa3db: QA at 18d386e6: an entry written by authorize starts the stand-in; changed by hand (settings, games, commit, ROM, branch, days, round, words, digest) the play line refuses it. A round differing from the queue's is refused; a missing or unreadable queue adds no refusal. Tests fail without the change.
- 2026-12-31, orchestrator: The line above: QA's own words. QA's note: a missing, broken or non-UTF-8 queue on dev lets the round's comparison pass, by design (the digest and the spending approval still hold); a digest written by hand is accepted, as the guide says.
- 2026-12-31, orchestrator: review to complete. the reviewer accepted it and QA said ready at this commit
