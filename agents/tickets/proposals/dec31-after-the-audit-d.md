# The orchestrator, Dec 31, after the audit's end: the trial, four documents, and the faults of the game that the idea round confirmed

The owner's answers of Dec 31, 12:16 to 12:43 UTC (the audit's ledger, O97 to O128) ask for the first three. The faults of the
game were found by the audits of the round `ideas-1` and looked up again by its three checkers. The game itself is not changed in
this session (the brief of Dec 30), so the tickets on it wait here for the next one.

## Three real games run as a trial, and the settings, the job list and their tests say so while it runs
team: tools
owner_team: engineering
priority: high
size: normal
seen: 1
needs_owner: yes
evidence: agents/results/audit-dec30/ledger.md, section 4, O99 and O126 (the owner's answers of Dec 31, 12:16 and 12:43 UTC); agents/results/audit-dec30/player-round-request.md, section 3 ("Commits that write an approval": the tests that hold the approval's state change in the same commit, and back when the round is over)
paths: agents/config/resources.yaml, agents/orchestrator/authorized_jobs.json, tests/tools_check.py, agents/orchestrator/tests/test_scheduler.py, agents/orchestrator/tests/test_locks.py, agents/orchestrator/tests/test_sim_jobs.py, docs/ops/reference/queue-and-locks.md, agents/results/trial-dec31/README.md
tests: python3 tests/tools_check.py; python3 -m unittest discover -s agents/orchestrator/tests; python3 agents/orchestrator/check_config.py; python3 agents/orchestrator/reference.py --check

### What
No real player has used the play-test tools since the audit changed them: the token bound, the end at a Badge, the saving first, the
interviewer's eight topics, the questions at a Badge and the authorized job were tried with stand-ins only. The owner said yes on Dec 31
to three real games on one cloud machine, today only.

### Expected outcome
The next session's first play test does not begin with a fault of the tools: what the trial showed is written down, with its cost, and
the approval is gone again when it is over.

### Proposed change
- An entry `trial-dec31` under `spending.rounds` (both kinds that start players, one machine, until Dec 31, 19:00 UTC, the owner's words)
  and one job, `trial-dec31`: three types, starter 0, Haiku at high effort, 2,500 thousand weighted tokens a game, the end at the 2nd
  Badge, a moment after which no session starts.
- The tests that hold the approval's state say the new state in the same commit; the reference page is written again.
- When the trial is over, the job and the entry leave, the tests go back to what they said, and `agents/results/trial-dec31/README.md`
  says how the games went, what of the tools worked, what did not, and what it cost.

### Accepted when
- `python3 agents/orchestrator/job_auth.py list` names the one job and, on its branch, that it could start; no other job can start.
- After the trial the settings, the list and the tests are byte for byte what they were before it.
- The trial's page names every fault it showed, each with its ticket.

## The design document says where the game is going
team: docs
owner_team: engineering
priority: high
size: small
seen: 1
needs_owner: yes
evidence: agents/results/audit-dec30/ledger.md, section 4, O118 (the owner's answer of Dec 31, 12:28 UTC); the exact text was shown to the owner in the conversation on Dec 31, 13:16 UTC, before it went in
paths: docs/DESIGN.md
tests: python3 tests/docs_check.py

### What
The owner's direction for the next version (a longer campaign, a League at level 90, a darker tone, no story after the League, all 18
types) stands only in the prompt for the next session.

### Expected outcome
Every session and every team finds it in the document the game's design lives in.

### Proposed change
A section "Where the game is going" in `docs/DESIGN.md`, after "The game", word for word as the owner saw it.

### Accepted when
- The section is there with the words shown, and says that nothing in it is built and that each change waits for the owner's yes.
- `python3 tests/docs_check.py`: 0 missing paths, 0 stale commands.

## Lines of the design, story and workflow pages that no longer hold are put right
team: docs
owner_team: engineering
priority: high
size: small
seen: 1
needs_owner: no
evidence: agents/work/ideas-1/audit/docs-for-the-design-phase.md and the word of the round's second checker on it (agents/work/ideas-1/checks.md): each line below was looked up in the code
paths: docs/DESIGN.md, docs/STORY.md, docs/WORKFLOWS.md
tests: python3 tests/docs_check.py

### What
Seven lines would lead a designer astray: that boss tuning is free (the owner's yes comes first, `CLAUDE.md`), that within 10 points of a
target is good enough (the targets are bands now), three spare pairs for every Gym (two, three or four), 8 under the ace for all three late
Leaders (10 for Juan), old win targets "until the new measurements replace it" (they exist), the worth of advice from a run before the last
boss change, and that all dialogue is generated (much of it is written by hand).

### Expected outcome
The three pages say what the game is on Dec 31, 2026.

### Proposed change
The checker's words, one line each, with the file that shows it.

### Accepted when
- Each of the lines is looked up in the code by the reviewer and holds.
- `python3 tests/docs_check.py`: 0 missing paths, 0 stale commands.

## The teams' guides hold the owner's answers of Dec 31
team: docs
owner_team: engineering
priority: high
size: small
seen: 1
needs_owner: yes
evidence: agents/results/audit-dec30/ledger.md, section 4, O111, O117, O119, O123 and O124 (the owner's answers of Dec 31, 12:24 to 12:33 UTC)
paths: agents/teams/README.md, agents/orchestrator/workflows/README.md, agents/players/README.md
tests: python3 tests/docs_check.py; python3 agents/orchestrator/check_config.py

### What
Five answers of the owner change how a round runs, and the guides still say the older rule or nothing: who plays a full test (six Haiku
games and one Sonnet game a type; a shorter round's model is asked for by name), what happens to an idea that is turned down (listed with
the reason, no second try, no ticket), who leads the documents in an idea round (the engineering lead), and when a simulation or a small
player test may run beside an idea round (only for a number nobody has; only where an idea cannot be judged without one, on its own yes).

### Expected outcome
An orchestrator who reads only the guides does what the owner decided.

### Proposed change
The sentences go where each rule lives; the older sentences go.

### Accepted when
- Each of the five answers is found in one place, with its date.
- `python3 tests/docs_check.py`: 0 missing paths, 0 stale commands; `python3 agents/orchestrator/check_config.py`: 0 faults.

## For 17 types the game still speaks of a green Pokémon in the sky
team: text
owner_team: player-experience
priority: high
size: small
seen: 3
needs_owner: no
evidence: agents/work/ideas-1/audit/story-1-plot.md, text-1-story-words.md and docs-for-the-design-phase.md; confirmed by two checkers: the type's own legendary takes Rayquaza's part for every type but Dragon (`gMonotypeLegendaries`, app/src/monotype/monotype.c), and a player of any type can reach the lines
paths: app/data/maps/SootopolisCity/scripts.inc, app/data/text/match_call.inc, app/data/maps/MtPyre_Summit/scripts.inc, app/data/maps/FortreeCity/scripts.inc
tests: make check -j4 TESTS=Monotype; python3 agents/tickets/ticket.py check

### What
"What is that green POKéMON?!" (SootopolisCity/scripts.inc:1520), "it's the green one that settles things!" (line 1564), "I saw a giant green
POKéMON" and "I saw this huge green POKéMON" (match_call.inc:2315 and 2329), the legend on Mt. Pyre ("shining a vivid green", "the green
POKéMON flew off", MtPyre_Summit/scripts.inc:635 to 638) and, least of them, a man in Fortree who saw it "squirm" (FortreeCity/scripts.inc:97)
describe Rayquaza. In 17 of 18 types another Pokémon comes down from the sky.

### Expected outcome
The lines fit whatever Pokémon the player's type brings.

### Proposed change
The colour and the squirming go: "What is that new POKéMON?!", "it's a third one that settles things!", "I saw a giant POKéMON flying high in
the sky.", "The POKéMON of the sky becalmed the two enraged POKéMON." Telling the legend with the type's own Pokémon would be a story change
and is not part of this.

### Accepted when
- No line of these four files calls the sky Pokémon green or describes its shape, and every changed line fits its box (the width tests).
- A picture of each changed box was looked at.

## Three lines the player can catch the game out on
team: text
owner_team: player-experience
priority: normal
size: small
seen: 2
needs_owner: no
evidence: agents/work/ideas-1/audit/text-1-story-words.md, confirmed by the round's first checker (agents/work/ideas-1/checks.md)
paths: app/dev_scripts/monotype_boss_text.py, app/src/monotype/data/story_lines.h, app/data/maps/CaveOfOrigin_1F/scripts.inc
tests: python3 app/dev_scripts/monotype_boss_text.py; make check -j4 TESTS=Monotype

### What
1. The mentor in the Totem Den says "Once you're CHAMPION, the GYM LEADERS give them [Bottle Caps] for rematches": rematches and their caps
   begin at the 8th Badge (RustboroCity_Gym/scripts.inc:6, monotype_trials.inc:431).
2. "A ICE-type TRAINER, are you?" and "Now a ELECTRIC type has to think twice": the article is wrong for Ice and Electric in Fallarbor and in
   the quest of the off-type move (six cases of type and foe).
3. A grunt in the Cave of Origin says "This cave woke the big ones once": in this story they woke in the Magma Hideout and the Seafloor Cavern.

### Expected outcome
The three lines are true and correct for every type.

### Proposed change
"With all eight BADGES, the GYM LEADERS give them for rematches…"; "Only {T} types, is it?"; "Now {W} types have to think twice."; "This cave is
where the big ones belong. One will wake here, and this time we'll be ready!" Which file each generated line lands in is looked up first; the
path of the generated file above is a guess of the orchestrator and is put right by whoever approves this.

### Accepted when
- The generated files are written by their script, and the width tests pass.
- Both lines with an article read right for ICE and ELECTRIC (a test or a picture of each).

## Water's mentor stands on dry floors as a swimmer in the water
team: sprites
owner_team: art
priority: normal
size: normal
seen: 2
needs_owner: yes
evidence: agents/work/ideas-1/audit/sprites-2-people-and-items.md; confirmed in the picture file by the round's third checker, not yet seen in the running game; app/src/monotype/mentor.c:77 (`OBJ_EVENT_GFX_SWIMMER_F`: head, shoulders and splashes in every frame)
paths: app/src/monotype/mentor.c, app/graphics/object_events/pics/people, app/src/data/object_events, app/include/constants/event_objects.h, app/spritesheet_rules.mk
tests: uv run tests/play/smoke.py WATER; a picture of the mentor in a Pokémon Center that was looked at

### What
Misty, the mentor of the Water type, is drawn with the sprite of a swimmer who is in the water: a head and shoulders with splashes, in the
middle of a Pokémon Center's floor. A land version of the swimmer lies in the repository, but it belongs to the FireRed part and is not
in this game's build, so it is not a change of one word.

### Expected outcome
She stands on the floor like everybody else.

### Proposed change
Three ways for the owner to pick from, as pictures: a standing person the game already has; the land swimmer brought into the build with its
colours; or, with the other mentors, a sprite of her own (the round's paper on sprites: which leaders have map sprites in the repository or
from makers who allow it).

### Accepted when
- The owner has picked from pictures, and she is seen standing in a Center, on a route and in a Gym town.

## Comments in the code name levels and pairs the game no longer has
team: bugs
owner_team: engineering
priority: low
size: small
seen: 1
needs_owner: no
evidence: agents/work/ideas-1/audit/docs-for-the-design-phase.md and tools-making-a-chapter.md; confirmed by the round's second checker
paths: app/src/monotype/trials.c, app/src/monotype/data/legendary_spots.h, app/src/monotype/data/bosses.h
tests: make -j4; make check -j4 TESTS=Monotype

### What
trials.c:257 calls the Totem Den's levels "that Gym's ace" and 66 "the Champion's ace" (they are its own levels; Wallace's ace is 72);
legendary_spots.h:32 names Juan's ace 53 (it is 59); bosses.h:8 says up to three pairs follow a boss's team (up to four do).

### Expected outcome
Whoever changes the levels for a longer campaign reads true comments beside them.

### Proposed change
The comments only; no number changes. The tables of levels that a longer campaign has to move together are listed in the round's digest.

### Accepted when
- The built ROM is byte for byte the same as before.
