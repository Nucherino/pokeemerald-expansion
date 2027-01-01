# QA's word on the variety batch, Jan 1, 2027, 23:14 UTC

*QA (seat qa-release) reported by reply, having no tool to write; the orchestrator wrote this paper from its report.
QA neither built nor reviewed these changes. Its own checkout stood at commit 3104a193, clean.*

**Verdict: ready to land. No must-fix in the game.**

## Checks, run again by QA

|Check|Result|
|-|-|
|`make -j4`|exit 0; ROM sha1 `471caba05431c275bfd52ed185915dc83b529e21`|
|`make check -j4`|`Tests TOTAL: 6300`, PASSED 5862, no FAILED line, exit 0 (18 known failing, 18 ASSUME, 393 to-do, 9 expect-failing)|
|Generators|exchange and Gym TMs change nothing; the Gym advice differs in 25 rows, none new (the batch's start differed in 35): the older drift of BAL-048|
|`uv run tests/play/smoke.py`|`55/55 passed in 95s`|
|`story_check.py DRAGON STEEL GROUND`|`3/3 types clean in 1511s`|
|`docs_check.py`, `ticket.py check`|`243 documents checked, 0 missing paths, 0 stale commands`; `596 tickets, 0 faults`|

One limit broken by QA and said by it: `smoke.py` runs six emulators at once by default, on a machine of four
cores, beside QA's own boss-team run. All ended.

## Tickets

Types and the claimed moves were read from the built ROM.

- **Ready:** BAL-038 (360 boss teams printed; the only doubles are BUG-027's two rematches), BAL-039, BAL-040,
  BAL-041, BAL-042, BAL-043, BAL-044 with Mudbray, BAL-045, BAL-046, BAL-050 (177 additions, as its test says).
- **Not met, and to be kept open:** the simulator lines under "Accepted when" of BAL-038 to BAL-046, where named.
  No simulation was run.
- `docs/DESIGN.md`'s family counts match the variety study's counter.

## Should-fix

- `showcase/index.html` is out of date: "30–60 families", "47 Pokémon with new types", Aggron as Steel/Rock. Its
  wording is the owner's.
- Valerie's box in Oldale and Fairy's advice row suggest Snubbull against Roxanne. Snubbull is now Fairy/Fire and
  takes double damage from Rock.
- Ground's advice before Roxanne sells Metal Claw for Sandshrew, which learns it at Lv12 (since changed by
  TXT-046, after QA's commit).
- BAL-039 to BAL-046 stood as `approved` (since moved to review).
- BAL-050's Log holds only a summary by type; the list by species is in
  `agents/results/builds/BAL-050.from-a93f8e40.json`.

## For the owner: what the type changes do to fights (by the type chart, not simulated)

- Electric's second trial, Eelektross: Electric attacks now do a quarter (were half). Much harder.
- Steel's second trial, Aggron: Steel attacks now do half (were normal). Harder.
- Ground's first trial, Mudsdale: Ground attacks now do double. Easier.
- Glacia's Lapras: Electric and Grass go from double to half; Dragon, Fairy and Steel are now double.
- Norman's rematch Zangoose: Fighting is no longer double.
- The Fortree Gym trainers Jared and Darius field Tropius, which is no longer Flying.
- A Dragon player can get Lapras, Aron or Tropius from the start.
- Older saves, by reading the code only: a Water, Rock or Flying run that holds Lapras, Aron or Tropius keeps it in
  the party but cannot take it back out of the PC.

## Not run or checked

The other 15 types of the story check; any simulation; the story's picture sheets; an old save; turning a type
back to see the new tests fail.

A note for tools: `agents/sim/boss_teams.py` opens an emulator and starts one battle a team; it is no simulator
job, but it is not "reading the ROM" either.
