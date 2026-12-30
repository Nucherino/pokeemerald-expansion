---
id: TLS-178
team: tools
owner_team: engineering
title: The seat probe counts a message once, and the cost script's opening text says what a row is
status: complete
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 2
found_by: The orchestrator, the audit of Dec 30: follow-ups from the builds and reviews of three tool fixes (TLS-145, TLS-168, TLS-169)
evidence: the review of TLS-168 (its Log, Dec 30, commit 76125cd9): `agents/orchestrator/seat_probe.py` adds `agent_cost.read_messages(path)["weighted"]` for each transcript of a seat (`entry_of`), so a seat whose agent was asked again would have the messages both transcripts hold counted twice; the first lines of `agent_cost.py` still say that every `agent-ID.jsonl` "is one agent", while an agent that is asked again has two; a row that lost its repeated messages still lists their models. A reader of the audit's records (DOC-008's Log, Dec 30): the same first lines, in the passage "Not read means", do not name three of the forms that the code leaves unread (a dash with spaces, `~`, a long dash). In the stored probe result of Dec 30 each seat was started once, so no stored number is wrong
depends_on: TLS-168
paths: agents/orchestrator/seat_probe.py, agents/orchestrator/tests/test_seat_probe.py, agents/orchestrator/agent_cost.py, agents/orchestrator/tests/test_agent_cost.py, docs/ops/reference/commands.md
assignee: coder-88
reviewer: code-reviewer
tests: python3 -m unittest agents/orchestrator/tests/test_seat_probe.py agents/orchestrator/tests/test_agent_cost.py; python3 agents/orchestrator/reference.py --check; python3 tests/docs_check.py
tokens: 0
---

## What
TLS-168 made `agent_cost.py` count each message once across all transcripts. The seat probe adds a seat's cost
on its own, one transcript after the other, and still counts a shared message twice. It only shows when a seat
has two transcripts, which the probe treats as a fault of that seat anyway, so the number is wrong only in a
result that already says "not passed". Three sentences of the cost script's opening text are behind its code.

## Expected outcome
A seat's cost is counted the way the whole count is, and the cost script's opening text says what its rows are.

## Proposed change
- `seat_probe.py` counts a seat's transcripts with the function that leaves repeated messages out.
- `agent_cost.py`'s opening text: a file is one transcript, not one agent; the `agents` column of `--by-ticket`
  counts transcripts; the passage "Not read means" names every form the code leaves unread; a row's model column
  may name a model whose messages were all counted in another row.
- The generated page of commands is written again by its script if the opening text feeds it.

## Accepted when
- A new test, failing without the change: a seat with two transcripts that share messages has them counted once.
- The opening text is true of the code, read by a reviewer line by line.
- The existing tests of both files pass unchanged.

## Decided
2026-12-30: complete. built, reviewed by an agent that did not build it, its documents written and reviewed by two others, merged as a5275e75, and found ready by QA on the merged state 0f5d5bf5


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-o.md.
- 2026-12-30, orchestrator: proposed to approved. a tool fix filed after the owner's answer O27 and of the kind it names; approved under CLAUDE.md (tool fixes are built without asking), and reported to the owner as outside the set that was put before them; its paths name no frozen surface of the audit (no game source, no fingerprinted simulator file, no calibration data, no saved game, no stored result, not .claude/settings.json).
- 2026-12-30, orchestrator: From QA of TLS-168 (Dec 30, at `dfb0de66`): when two transcripts hold the same message, the count keeps the copy of the first file by path. If two copies ever differed in their numbers, the first would win even when it is the smaller (QA made such a pair up: 10 kept over 100). No real pair differs (QA compared every repeated message of the session's folder). Say in the script's text which copy is kept, or keep the larger; with a test.
- 2026-12-30, orchestrator: From the review of TLS-170 (Dec 30, `86b039ea`), three points on `seat_probe.py` that are decided to be built here, since this ticket changes the script next. (1) A seat with two hand-backs, or with the object as words followed by a hand-back, still passes, although the ticket says a seat with two answers is a fault. The opening text promises 'answered once'. Names from both answers are still judged, so nothing withheld is hidden. A plain fix would break the existing test_every_hand_back_counts_not_only_the_last, which the ticket says must stay unchanged, so this needs an orchestrator decision. (2) An unplanned agent is a fault only if its answer is the exact object. A fenced answer, or an object followed by more words, from an agent that names no planned seat raises nothing, although the ticket says an answer for an unplanned seat is a fault. (3) 'A withheld name inside another name is a fault' is met only where a space, dot or similar separates them. These still pass: CronCreateTool, CronCreate_v2, my_CronCreate, mcp__otherplace__look-CronCreate, mcp__otherplace__x_CronCreate, and 'the Cron Create tool' (while 'the SendMessage tool' is refused). The mcp ones are legitimate shapes of another server's tool name. For (1): either two hand-backs become a fault of the seat, and then say in the report which existing expectation changes and why it was wrong, or the opening text says exactly what "answered once" covers; the reviewer of this ticket reads that choice.
- 2026-12-30, orchestrator: From the review of the documents of TLS-170 (Dec 30, at `d3d94019`), three more points for this ticket: (1) the sentence 'Every answer the seat handed back counts, not only the last' (docs/WORKFLOWS.md, 'The seat probe', and the script's opening text) is too wide: when one of several answers is not the object, the other answer's names are neither judged nor stored (the reviewer's made-up probe: a hand-back naming CronCreate, then a hand-back that is not the object, gave only 'not the one JSON object', with no refused names); the seat still fails, so nothing passes wrongly. Judge and store them, or say the limit. (2) The page says the underscore of `send_message` may be left out; the code also takes `createtrigger` and `createsession`. (3) The script's opening text says 'the seat answered once' and that a withheld name is found however it is spelled; two hand-backs pass, and `CronCreateTool` and 'the Cron Create tool' give nothing. The page states these limits since TLS-170's merge; the script's text does not.
- 2026-12-30, orchestrator: From QA of TLS-170 (Dec 30, at `5eaf2eb0`), four notes on `agents/orchestrator/seat_probe.py`: (1) prose beside the search call that names CronCreate passes and is not stored; (2) a transcript that names no seat and whose `addedNames` is not a list, or a refused hand-back nested 3000 deep, ends `collect` with "a fault this script does not know" and writes no result (QA calls both contrived); (3) `refused` stores any capitalised word from a list (QA got "Somebody"): read `seats.json` before one is committed; (4) `check` reads only `seats.json`, so the transcripts of Dec 30 were never judged by the new rules, and "25 of 25" says nothing about those.
- 2026-12-30, orchestrator: assignee set to 'coder-88' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, coder-88: TLS-178 built (00e5ef4f): a seat's two transcripts count a shared message once; names inside names, fenced or worded stranger answers and objects beside a bad answer are now caught; both opening texts corrected. 122 tests of the two files and 517 of the folder pass, stored probe check unchanged 25/25, reference and docs checks pass. Open: two hand-backs still pass (an existing test holds it); a stranger that only quotes the object now raises a fault.
- 2026-12-30, code-reviewer: verdict accept for commit 00e5ef4f92bf6265f491b118cd6011509543c4c2: 2026-12-30, reviewer: TLS-178 accepted at 00e5ef4f (122 tests and the folder's 517 OK; new tests fail when the change is broken). At the merge, docs/WORKFLOWS.md "The seat probe" must drop its now-false lines on CronCreateTool / "the Cron Create tool" passing and on fenced or worded stranger answers raising nothing. Notes: a stranger's object nested in a larger object is not seen; two clean hand-backs still pass, as the text says.
- 2026-12-30, orchestrator: The two lines above are the builder's (coder-88, `00e5ef4f`) and its reviewer's own (accept: 122 tests of the two files and 517 of the folder; the new tests fail when the change is broken; the stored probe still checks 25 of 25; agent_cost.py's code is the same by its syntax tree). Decided on the open points: two clean hand-backs, and the object as words before a hand-back, still pass: the opening text says what 'answered once' covers and an existing test holds it, so it stays. An agent that names no seat and only quotes the object now raises a fault: it errs towards a fault and the text says so; it stays. A stranger's object nested inside a larger object is not seen, before and after: a limit, named in the document. The two sections of docs/WORKFLOWS.md are written on the integration branch before the merge.
- 2026-12-30, code-reviewer: verdict accept for commit 4d6f103d39e6e5b66ea3a8e8200cfab0d153fdd5: Review of the documents of TLS-178 at 4d6f103d: accept; the seat probe and agent cost sentences match the code.
- 2026-12-30, orchestrator: The line above is the own line of the reviewer of this ticket's documents (written by doc-keeper-57 on the integration branch; the reviewer wrote none of it and built nothing). The writer added the limit the code's reviewer found (a stranger's object nested in a larger one is not seen). Merged on the audit's branch as `f5b26da9`: the code as its reviewer accepted it and the documents as accepted at `4d6f103d`; reference --check 0 differ, docs_check 0 missing, check_config 0 faults, the ticket check 0 faults and the evidence check 0 changed before the commit. The whole folder of the orchestrator's tests passed on the integration branch with all six fixes together (558 tests, at `a4ca1ef7`).
- 2026-12-30, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: implementing to testing. merged with its documents as f5b26da9; QA follows in a checkout of its own
- 2026-12-30, orchestrator: The move to `review` was refused once, rightly: this ticket's paths hold the generated page docs/ops/reference/commands.md, which on the integration branch (the documents' reviewed commit `4d6f103d`) already holds TLS-138's new usage line, and on the audit's branch does not until TLS-138 is merged. The ticket stays in `testing` until then and moves on with the commit that holds both.
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, qa-release: verdict ready for commit 0f5d5bf5cbea9ac17d53831ba782b66552bcf91e: QA of TLS-178 at f5b26da9: ready; 4 new seat_probe tests fail on the old script; shared message counted once; stored probe 25/25, same as old; agent_cost.py same syntax tree. Note: a one-field wrapper around a stranger's object is seen, unlike the doc's words.
- 2026-12-30, orchestrator: The line above is QA's own (the agent qa-d2, which built and reviewed none of the batch, in a checkout of its own at `0f5d5bf5`): every claimed result was reproduced, the new tests fail on the old code, and nothing that was refused before passes now. Two notes: the documents' sentence on an object inside a larger one is inexact for a larger object of one field (it is seen; DOC-031 puts it right); a message held by the transcripts of two seats counts for both, which is contrived and stays.
- 2026-12-30, orchestrator: review to complete. built, reviewed by an agent that did not build it, its documents written and reviewed by two others, merged as a5275e75, and found ready by QA on the merged state 0f5d5bf5
