---
id: TLS-262
team: tools
owner_team: engineering
title: A round's reports, answers and lost places sorted by team, and what no game met
status: implementing
resume: -
priority: high
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 31: play tests that feed the Story and Art teams, after the owner's request of Dec 31 (what round 4's stored games hold, counted)
evidence: the stored games of round 4 (`agents/saved_runs/*-r4*/`, counted Dec 31): 2,186 reports in the `bugs.md` files (1,144 reviews, 619 on screens, 317 issues, 103 bugs, 3 ideas) and 206 lines of `hints.md`, none sorted by team; `agents/orchestrator/digest.py` counts interview answers by five themes and reads no report
depends_on: -
paths: agents/orchestrator/team_digest.py, agents/orchestrator/tests/test_team_digest.py
assignee: coder-220
reviewer: -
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


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-bg.md.
- 2026-12-31, orchestrator: proposed to approved. A script that only reads stored games and writes nothing stored; it changes no rule (the orchestrator approves such follow-ups itself, the owner's answer of Dec 30, 16:25 UTC), and the owner asked for it on Dec 31, 03:54 UTC.
- 2026-12-31, orchestrator: assignee set to 'coder-220' (it was '-').
- 2026-12-31, orchestrator: approved to implementing.
