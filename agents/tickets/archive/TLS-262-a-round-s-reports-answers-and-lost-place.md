---
id: TLS-262
team: tools
owner_team: engineering
title: A round's reports, answers and lost places sorted by team, and what no game met
status: complete
resume: -
priority: high
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 31: play tests that feed the Story and Art teams, after the owner's request of Dec 31 (what round 4's stored games hold, counted)
evidence: the stored games of round 4 (`agents/saved_runs/*-r4*/`, counted Dec 31): 2,186 reports in the `bugs.md` files (1,144 reviews, 619 on screens, 317 issues, 103 bugs, 3 ideas) and 206 lines of `hints.md`, none sorted by team; `agents/orchestrator/digest.py` counts interview answers by five themes and reads no report
depends_on: -
paths: agents/orchestrator/team_digest.py, agents/orchestrator/tests/test_team_digest.py, docs/ops/reference/commands.md
assignee: coder-220
reviewer: code-reviewer
tests: cd agents/orchestrator/tests && python3 -m unittest test_team_digest
tokens: 0
---

## What
A play round leaves, for each game, the player's reports (`bugs.md`), its interview answers (`interview.md`),
the places where it asked a friend where to go (`hints.md`), where the tools found no way (`stops.log`) and
the places it entered (`status.json`). Nothing sorts them by team: the interview digest knows five themes and
reads no report. A lead of the Story or the Maps team would have to read everything, which the teams' rule
forbids (leads read digests, never raw logs), and nobody sees what the round's games never met. The owner
asked on Dec 31 that play tests give the Story and Art teams what they need and that no part of the game is
overlooked.

## Expected outcome
After a round, each team's lead gets its own part of what the players left, as counts and as places to read,
and a list of what no game of the round met. It costs no tokens and changes nothing stored.

## Proposed change
A new script: `python3 agents/orchestrator/team_digest.py ROUND [--team TEAM] [--out FOLDER]`. It reads the
round's manifest (`agents/results/rounds/ROUND/manifest.json`, as `digest.py` does) and the listed games'
files under `agents/saved_runs/`, and it only reads.

Sorting, by fixed rules that its docstring and its output state (it does not understand a report: a floor):
- An interview answer goes by its question's opener: a question that begins with "About X:" has the topic X.
  A table in the script says which teams read which topic: the fight, your team and training: balance; the
  story: story; the words: text; the places: maps; the pace: balance and story; what you saw: sprites, ui and
  maps. An answer whose question has no opener (every answer of a round before the openers) is counted as
  such, never dropped.
- A report goes by its kind and by a few fixed words, each list a named constant: kind `ui` to ui; kind `bug`
  to bugs; any kind also to story, text, maps, sprites, animation or balance where its words say so. A report
  can stand under several teams or under none; both numbers are printed.
- A line of `hints.md` goes to story and to maps, with its place and Badge. `stops.log` is counted by place
  for maps and tools.
- A line that cannot be read is counted as not read and named, never dropped.

What no game met:
- places: for every place a game entered, how many games entered it; and the maps of
  `app/data/maps/map_groups.json` that no game entered, by group;
- topics: for every topic and every Badge count, the number of answers; a topic without any is said;
- screens: of the screens the Badge note names (`UI_SCREENS` in `agents/mcp/play/books.py`), how many `ui`
  reports name each by a fixed word; one that none names is said;
- pictures: how many reports keep a picture, by team, and how many sheets `agents/results/album/` holds;
- a fixed table of what a play round cannot show a team, printed with the team's part: no player sees motion
  or hears sound, so nothing in a round speaks for or against an animation; what a player wrote about a
  picture it was shown is evidence, the pictures themselves go to an inspector.

Without options it prints the counts by team and the headlines of what no game met. `--team TEAM` prints that
team's entries, each as game, file and line with its first words. `--out FOLDER` also writes `teams.json`
there (everything it sorted, as game, file and line); a FOLDER under `agents/saved_runs` or `agents/results`
is refused: stored evidence is never added to by this script.

A test holds the pairing with the interviewer: every opener of `TOPICS` in `agents/players/interview.py` has a
row in this script's table. That table arrives with another ticket of this file; until it is merged the test
is skipped and says why.

## Accepted when
- On a made-up round (as `agents/orchestrator/tests/test_digest.py` builds one): the counts by team are what
  the made-up lines give; a report under several teams is counted under each, and the number of such reports
  is printed; a line that cannot be read is counted and named; answers with an opener are sorted by it and
  those without are counted as such; a map no game entered is listed; a topic without an answer is said.
- On round 4's stored games, read only: the script ends with 0, names 126 games and 959 answers, and every
  line of every `bugs.md` is either sorted, counted under no team, or counted as not read; `git status
  --short` shows nothing new afterwards.
- `--out` under `agents/saved_runs` or `agents/results` ends with 2 and a plain sentence; nothing is written.
- The docstring says what the script is not, as `digest.py`'s does.
- Each test fails without the behaviour it holds. A second party's word is recorded for the guard over test
  folders at the push.

## Decided
2026-12-31: complete. QA's ready at 7f5a8d94 (Dec 31); no must-fix; two should-fix points and three notes passed on to TLS-270 (approved).


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-bg.md.
- 2026-12-31, orchestrator: proposed to approved. A script that only reads stored games and writes nothing stored; it changes no rule (the orchestrator approves such follow-ups itself, the owner's answer of Dec 30, 16:25 UTC), and the owner asked for it on Dec 31, 03:54 UTC.
- 2026-12-31, orchestrator: assignee set to 'coder-220' (it was '-').
- 2026-12-31, orchestrator: approved to implementing.
- 2026-12-31, coder-220: coder-220: built agents/orchestrator/team_digest.py and its test (978c5c6b, 04c95a9d). test_team_digest 13 OK (1 skipped: no TOPICS yet), test_digest OK, check_config 0 faults (208 scripts), evidence_check 0 changed. r4: 126 games, 959 answers (all without an opener), 2186 reports, 0 lines unread. Unsure: balance words take 31.5% of reviews, near the one-third bound.
- 2026-12-31, code-reviewer: verdict accept for commit 04c95a9d66b3dfc84612ac91776b0aa65cc67bc7: Reviewer: accept at 04c95a9d. Both checks pass, round 4's counts add up (1439 reports under a team + 747 under none + 0 not read = 2186), five breaks each failed a test, and only the two ticket files changed; the tests write only in their own temporary folder. Should-fix: --team groups stops by place although the docstring says each entry is listed; the maps words 'layout' and 'puzzle*' are noisy (about half of 20 sampled entries concern places).
- 2026-12-31, coder-223: coder-223: two review points put right (0c6734be): team_digest.py's docstring says stops are counted by place under --team; "puzzle" and "layout" alone no longer send a report to maps (r4: 251 to 169 maps reports); 14 + 9 tests, check_config and evidence_check pass; make and the whole test folder not run.
- 2026-12-31, code-reviewer: verdict accept for commit 0c6734be7981cb26b45fc5f8bde4f0a70e0d3994: Review of the fixes (0c6734be): accept. Both should-fix findings are fixed, the new test fails on the old word list, test_team_digest (14, 1 skipped) and test_digest (9) pass, check_config and evidence_check show no faults, round 4's line counts add up, and only the ticket's two files changed. Second party's word for the test folder: the tests write only to temporary folders and only read the real repository.
- 2026-12-31, orchestrator: The four lines above are the agents' own: the builder (coder-220), a code-reviewer that built none of it, the fixer of its two should-fix points (coder-223, not the builder) and the reviewer's second look; each in the worktree of branch t/TLS-262. Two things differ from the ticket's text and are accepted by the orchestrator: `--team` counts the stops by place with the first stop's file and line (round 4 holds 1,799 stops; `teams.json` lists each), and the settings check counts 208 tracked scripts, one more, since it leaves out the test folders (the ticket's notes said two more). The script's document entries and the quoted count in two documents are DOC-040's. Left as notes for a later ticket, none of them reachable without a file made on purpose or a damaged one: a `teams.json` that is a hard link to a stored file is written through; a `status.json` whose list of maps is a string is read letter by letter; `quest` also counts `question` among the screens' words (128 against 125 on round 4); output cut off by `head` ends in a traceback.
- 2026-12-31, orchestrator: paths set to 'agents/orchestrator/team_digest.py, agents/orchestrator/tests/test_team_digest.py, docs/ops/reference/commands.md' (it was 'agents/orchestrator/team_digest.py, agents/orchestrator/tests/test_team_digest.py').
- 2026-12-31, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: implementing to testing. Merged as one commit (28d525da343e528806ff6f9babcb8539197edf43: the three commits of branch t/TLS-262, both files as at its tip 0c6734be) after the reviewer's accept at the second look; the generated page of commands follows in 8a2b12067a16aea2aa51259a83e0a50d822d2111.
- 2026-12-31, orchestrator: On the merged state (8a2b1206), run by the orchestrator in the main checkout: `cd agents/orchestrator/tests && python3 -m unittest test_team_digest test_digest`: Ran 23 tests, OK (skipped=1: the pairing with the interviewer's table, which waits for TLS-261's merge; the orchestrator runs it again then and records it here). `python3 agents/orchestrator/check_config.py`: five lines, each ending in 0 faults; the second counts 208 scripts. `python3 tests/evidence_check.py`: 0 changed or missing. `python3 tests/docs_check.py`: 91 documents checked, 0 missing paths, 0 stale commands. `python3 agents/orchestrator/reference.py --check` said 1 page differs right after the merge: the generated page of commands lacked the new script. Written anew by `reference.py` and committed (8a2b1206; the page's path is added to this ticket); the check then: 6 reference pages checked, 0 differ. The builder's worktree had not run that check: the page is generated from the scripts' own first lines. `python3 agents/orchestrator/team_digest.py r4` (it only reads): 126 games; 959 interview answers, 2186 reports, 206 hints, 1799 stops; lines and files not read: 0; `git status --short` showed nothing new after it. Not run here: the whole test folder of the orchestrator (once for the batch, before QA), the build, anything that plays the game.
- 2026-12-31, code-reviewer: verdict accept for commit 8a2b12067a16aea2aa51259a83e0a50d822d2111: Looked at 8a2b1206: it only adds team_digest.py's section to the generated commands page, the section matches the script's usage line and two options, the script and its test are unchanged since 0c6734be, and `reference.py --check` reports 0 differing pages; verdict accept.
- 2026-12-31, orchestrator: The line above is the reviewer's own: a code-reviewer the orchestrator started for the one commit that came after the accept (the generated page), because the ticket tool counts a verdict only for the commit it names once a ticket's paths were set after it. It ran six read-only commands in the main checkout and changed nothing; 43,415 tokens by the tool's count.
- 2026-12-31, orchestrator: testing to review.
- 2026-12-31, orchestrator: The pairing test of this ticket (the team digest's table of openers equals the interviewer's table) was skipped while the interviewer's change was not merged. On the merged state f7e22ac8 (Dec 31, 04:40 UTC, the orchestrator's run in the main checkout): `python3 -m unittest test_team_digest test_digest`: Ran 23 tests, OK, none skipped.
- 2026-12-31, qa-release: verdict ready for commit 7f5a8d94b389220280b983f45a2e4719b253691e: QA of TLS-262 at 28d525da: ready; r4 recounted 2186/959/206/1799, 0 unread, every line under a team or none; --out refusals and no-write hold. Should-fix: an opener the interviewer accepts in other case is sorted to no team; word counts include false matches, so 'floor' overstates.
- 2026-12-31, orchestrator: The line above is QA's own at 7f5a8d94: ready, with two points that lose no line. Both, and three notes, are passed on to TLS-270, approved today with them: an opener in another case reaches no team; 'floor' overstates for the word counts; one sentence reads as its opposite; --out and another checkout's stored folders; the pairing test.
- 2026-12-31, orchestrator: review to complete. QA's ready at 7f5a8d94 (Dec 31); no must-fix; two should-fix points and three notes passed on to TLS-270 (approved).
