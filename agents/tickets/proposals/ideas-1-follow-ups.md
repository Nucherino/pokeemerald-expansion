# The orchestrator, round ideas-1: follow-ups found by the reviewers of Dec 31

## In-game trades say "a ODDISH", "a ELECTRIKE" and "a EKANS"
team: text
priority: normal
size: small
needs_owner: no
evidence: agents/results/ideas-1/review-player-experience.md, the finding on the line check; app/data/maps/RustboroCity_House1/scripts.inc, lines 39 and 47
paths: app/data/maps/RustboroCity_House1/scripts.inc, app/data/maps/FortreeCity_House1/scripts.inc, app/data/maps/PacifidlogTown_House3/scripts.inc, app/data/maps/BattleFrontier_Lounge6/scripts.inc, app/dev_scripts/, tests/unit/monotype.c

### What
The people who offer a trade speak the species' name after a fixed "a": "a {STR_VAR_1}". Since the trades were given a species for each type, the name can begin with a vowel, and the game then prints "a ODDISH", "a ELECTRIKE" or "a EKANS". Read in the scripts by the reviewer of the text proposals on Dec 31; not seen on screen.

### Expected outcome
No trade line prints "a" before a name that begins with a vowel, for any type's trade.

### Proposed change
Reword the lines so that no article stands before the placeholder (as TXT-035 did for the boss lines), in the script that makes them where one makes them.

### Accepted when
A test in tests/unit/monotype.c or a step of the line check fails on "a " before a trade species that begins with a vowel and passes after; a picture of one such line was looked at.

## Three more lines call the type's legendary a flying or a Dragon-type Pokémon
team: text
priority: low
size: small
needs_owner: yes
evidence: agents/tickets/open/TXT-034-characters-call-the-type-s-legendary-an-a.md, the reviewer's notes in its Log; app/data/maps/SootopolisCity/scripts.inc, lines 1658 and 1681; app/data/maps/LilycoveCity/scripts.inc, line 732; agents/results/ideas-1/audit/text-1-story-words.md, "Emerald lines that no longer fit"
paths: app/data/maps/SootopolisCity/scripts.inc, app/data/maps/LilycoveCity/scripts.inc, app/data/maps/PacifidlogTown_House4/scripts.inc

### What
TXT-034 took "ancient" and "sky" out of the lines about the type's legendary in four files. Its reviewer found lines outside them that still fit only Rayquaza: "that flying POKéMON" and "flew down" in Sootopolis, "a DRAGON-type POKéMON flying way up" in Lilycove, and a house in Pacifidlog that speaks of a sky POKéMON. None was seen on screen.

### Expected outcome
No character describes the type's legendary by something that is true of Rayquaza only.

### Accepted when
The owner has said yes to the new words; each changed line fits its box (a picture was looked at) and reads true for the legendaries of at least Fire, Ice and Dragon.

## The design page says "a few types" meet a League member above the next; it is 15 of 18
team: docs
priority: low
size: small
needs_owner: no
evidence: docs/DESIGN.md, line 236; agents/tickets/open/BUG-020-the-league-s-rising-order-does-not-hold-f.md, the reviewer's notes in its Log; app/src/monotype/data/bosses.h, the League's shifts
paths: docs/DESIGN.md, agents/sim/gym_round.py, app/src/monotype/monotype.c

### What
Three sentences are out of date, found by BUG-020's reviewer. docs/DESIGN.md says a few types meet one or two League members that stand above the next one; counted from the shifts it is 15 of the 18 types. The head of agents/sim/gym_round.py says a boss has up to three pairs. A comment at app/src/monotype/monotype.c near line 310 says "not the aces" where "not always the aces" is exact.

### Expected outcome
The three sentences say what the tables hold.

### Accepted when
Each sentence is checked against the table it describes; the ROM is the same before and after (a comment and two documents).
