# QA of the three campaign directions

*Round `ideas-1`, seat qa-release, Dec 31, 2026, 20:55 to 21:11 UTC, one agent started by hand (the script's step `qa` asks for a ticket's form). It wrote and reviewed none of the three papers. Its report, as handed in; only the paths are written out in full. After it: the three files it asks to store are `campaign/model-a-ladder.py.txt`, `campaign/model-c.py.txt` and `campaign/final-plan-b-one-in-ten.txt` beside this page, the credit of its must-fix 3 is corrected in A's annex, and the full table's simulator row is put right. B's and C's papers stay as their writers handed them in: a direction that QA finds not ready gets no further pass, and the owner sees it with the reasons.*

Papers read at commit `a633d2df`. During the check `HEAD` moved to `8e78583f` (adds only `directions-full-table.md`); the reviewed files did not change. I read the shared checkout, not a worktree of my own, and changed nothing in it. No build, emulator, story check or simulation was run.

All paths below are relative to `/home/user/pokeemerald-expansion/`; every path of the round is written in full.

## Summary

| Direction | Verdict | Main reason | Weight for the choice |
|---|---|---|---|
| A, full weight | **ready** | Its figures agree with the repository and with its own model; unknowns are named | One false credit in the annex, to strike; it bears on no choice |
| B, The Mending | **not ready** | Owner question 2 reports the balance rule backwards (says it points to 90; the rule points to 95) | Small for choosing a direction; large for that one question |
| C, The Long Weather | **not ready** | "The 27 cells fit the sixes at three quarters" is false | Medium: it makes C look balanced for the usual player, which no other paper claims |

The criterion: a false statement that bears on something the owner is asked to choose stops "ready". B needs two lines corrected and C one; the level tables under them hold.

### Must-fix

1. **C: false balance claim.** `agents/work/ideas-1/proposals-campaign-c.md` (line 56) "The 27 cells fit the sixes at three quarters (annex 3)", repeated at `agents/work/ideas-1/campaign/annex-levels-c.md` (line 98-99) ("they end 3 to 4 below the ace): the medium-fast six at three quarters (1 under to 4 above)"). The cells are at the ace, 1-2 below and 3-4 below; "above the ace" and "5 or more below" are outside them (`agents/sim/calibration/targets.json`). By the annex's own table the medium-fast six at three quarters stands above the ace at 10 of 17 fights (up to +4), and the slow six at three quarters is above at Roxanne and 5 under Juan. The parenthesis contradicts itself. What the table does support: within 4 of every ace, except a slow six at Juan (5 under).
2. **B: the balance rule misreported.** `agents/work/ideas-1/proposals-campaign-b.md` (line 100) "90 (their lead's rule: the forced six arrives under 92)". The rule (`agents/work/ideas-1/proposals-balance.md` (line 36)) is: change from League 1 (top 100) to League **2 (top 95)** if the forced six arrives under about 92. 95 is B's own ladder. `agents/work/ideas-1/campaign/annex-levels-b.md` (line 105) shows the cause: the writer says they did not read the proposal.
3. **A: unsupported credit about other hacks.** `agents/work/ideas-1/campaign/annex-levels-a.md` (line 129) "Dio Vento, of Pokémon Super Mariomon and Radical Red Stay Strong". Neither name is in `sources.csv`, `rights.csv`, `research/` or any other file of the round. The two addresses cited on that line are, by `agents/work/ideas-1/sources.csv`, Rutile Ruby & Star Sapphire (`/rrss/`) and Supernova Sun & Penumbra Moon (`/snspum/`). The repository is public and this credits a maker with games no stored source gives them. I did not fetch the pages.

### Should-fix

- **B: the ending answers a question B never asks.** `agents/work/ideas-1/proposals-campaign-b.md` (line 73) "Birch answers what he asked at the Pokédex". At the Pokédex today Birch says only that he wants to hear what the player learns about the type (`app/dev_scripts/monotype_boss_text.py` (line 465)). "Was it the type ... or the TRAINER?" is first asked after the credits (`app/data/scripts/monotype_story.inc` (line 257)). `agents/work/ideas-1/answer-text.md` (line 200) told all three writers it needs a first asking; A and C added one, B did not. B's sample also has Matt say "You told me in SLATEPORT. Bought me a soda": no Slateport scene with Birch exists or is in B's chapter table.
- **A: level 100 expectation cites the wrong page.** `agents/work/ideas-1/proposals-campaign-a.md` (line 19) cites `/snspum/` for "level 100 near the eighth Badge". The sentence is on `/rrss/` (quoted by `agents/work/ideas-1/review-campaign-a-another-team.md` (line 58)); `/snspum/` is the page that says League at 100.
- **A: work counts not marked as old.** `:92` "about 740 boxes ... about 28 coder tickets" are engineering's counts of the first draft (63 ids, Steven built). B and C say their counts are old; A does not.
- **All three: level figures rest partly on files that are not stored.** A: `ladder_a.py` (all party levels). C: `model_c.py` (all party levels); `annex-levels-c.md:9` and `final-plan-c.txt:3` say it is "beside" the file, and it is not. B: `final2-plan-b-one-in-ten.txt` (the 17-to-23-under figures). All three exist today only in this session's scratchpad (the writers' three scratch folders). Store them before it is cleared.

### Notes

- `python3 agents/orchestrator/research_check.py agents/work/ideas-1`: exit 0, "OK: rows in sources.csv: 707, in rights.csv: 63; proposals files: 7, addresses cited: 46, pieces for use: 0; not there: nothing". **No direction rests on outside art.** The check tests presence, not truth; it did not catch must-fix 3.
- The papers name their companions `final2-*`; they are stored as `final-*`. Each paper's head comment says so; the annexes do not, and annex B's commands (`:111-113`) fail as written.
- B `:96` "28 of 79 quest steps follow Badge 8" needs 26 new rows; `:78` says 25 (today 53 story rows plus 11 after the credits, `app/src/monotype/data/quests.h` (line 33)).
- A `:120` gives the border-strip point to LOOK; `answer-look.md` has no such point.
- C `:56` sets its forced six (7 to 12 under) against balance's "today 8 to 15". C's model uses the tool's lists, and the tool's today from Norman is 11 to 18 under. So C improves on today by about 3 to 6 levels; "as today" undersells it.
- C question 2 `:98` "(x1.2: three quarters 100, slow 99)": 99 is a slow six that fights everything; at three quarters it is 95 (annex, part 4). Read in one breath it misleads.

## A, the same Hoenn at full weight

**Verdict: ready.**

**Reviews' must-fix**

| Review | Finding | Now |
|---|---|---|
| first | Level wall after Juan | put right (rungs 72 to 91 in order) |
| first | Level-100 and low-team figures from the old ladder | put right |
| first | Level table lost many fights | put right (annex) |
| first | League asks nothing of a level-100 team | **partly**: honestly says "level alone, not shown" and names the job; still says what no room asks |
| first | Matt contradiction | put right |
| other team | M1 ladder; M3 gate counts; M5 low team; M6 counts | put right |
| other team | M2 thin level table, one wrong figure | put right (annex) |
| other team | M4 "level answers the demand" not shown | **partly**: claim withdrawn, nothing put in its place |

**Checked and held**
- The writer's `ladder_a.py`, run from scratch, reproduces the annex's whole level table: Sidney 92 medium-fast at half/three quarters/all, 78 forced; slow 74/87/91/95; 100 needs share 0.93; 479 optional and 77 required fights. `--today` gives the tool's own values.
- `level_curve.py --plan R/campaign/final-plan-a.txt`: Sidney 89/85/72 (all, 3/4, forced), slow 84/81/68. This is new fights only, as the annex says.
- 65 new ids (limit 929), 17 flags, 15.5 hours, 46 trainers as 12/10/12/12; `TRAINERS_COUNT_EMERALD` 864 (`app/include/constants/opponents.h` (line 879)); 278 flags (`app/README.md` (line 104)).
- "Today" levels against `app/src/data/trainers.party`, `rivals.h:45-59`, `legendary_spots.h:32`; `SootopolisCity/scripts.inc:10` (Juan's door); Underpass behind Badge 8 (`Route114_FossilManiacsTunnel/scripts.inc:7,16`); the meteorite quest (`quests.h:276-280`); the shift is added with no cap (`battle_setup.c` near 2293).

**Conflicts with the answers**
- Balance's answer called 86 to 90 about 6 too low; A moved to 92 to 96. Agrees.
- A's forced six arrives at 78, so the balance lead's rule would pick the 95 League **with its construction** (items on all 30, EVs). A tops at 96 (up to 98 with shifts) and changes levels only; it does not mention the rule.
- Engineering and maps: ids 63 became 65 with the two named fights; the Mach Bike floor on Mirage Tower is handled.

**For the owner's page**
1. New: the same story, with four short chapters (ash on Fallarbor, Magma's dig, Aqua's wreck, after the storm) and four places where the League's members wait behind 46 trainers, two of them required.
2. Biggest cost or risk: about 750 teams re-levelled by one rule nobody has run, so all balance moves at once; a team that fights only what it must meets Sidney 14 under (today 11).
3. League door (ace 92): a medium-fast six at 92 / 97 / 100 for half / three quarters / all optional fights; 100 needs 93%; a slow six stops at 95. By the writer's own model (not stored).
4. Work: about 28 coder tickets (5 hard), 740 text boxes. Engineering's count of the **first draft**, not the final plan.

## B, The Mending

**Verdict: not ready** (narrowly: correct `proposals-campaign-b.md:100` and `:73`, and it is).

**Reviews' must-fix**

| Review | Finding | Now |
|---|---|---|
| first | Tabitha written as a woman | put right |
| first | Level 100 from rematches, claimed as story | put right (stated, question 1) |
| first | Rematch tiers unspecified | put right (tiers removed) |
| first | Villains' goal and seals' stakes | put right |
| first | Seals and journeys against the chapter table | put right |
| other team | 1 chapter order and gates; 2 today's 14 fights; 3 spot Pokémon; 4 counts; 5 Tabitha; 6 forced caveat | put right |
| other team | 7 League in another scale than balance, whose rule speaks against B's pick | **partly**: scale adopted, Glacia and Drake fixed, rule misreported (must-fix 2) |
| other team | 8 slow growers; 9 dropped risk; 10 simulator claims | put right |

**Checked and held**
- `level_curve.py --plan R/campaign/final-plan-b.txt`: door before the last stretch 91/88/79 medium-fast (all, 3/4, forced), slow 86/84/74; every row of the level table.
- One-in-ten forced file (from the writer's scratch): door 66, 17 to 23 under. Extra-trainer, rematch-round, friendship and fluctuating figures in the annex.
- 90 ids (76 new, 14 reused), limit 940; 42 flags; about 6.1 hours added; 8 named fights and 7 Totem fights; 7 second-arc chapters plus 4b; the 9/7/2 split of types against themselves.

**Conflicts with the answers**
- Balance's answer called 92 to 96 workable for B. B now has 88 to 93, so a six at 100 would stand 7 to 12 above before shifts, close to the gap (8 to 18) it called "does not meet the goal". This matters if question 1 is answered with a way to 100; the paper only half says so.
- Text answer: Birch's first asking is missing (above).
- Maps' point on places shut until Badge 8 is handled (five gates moved to the story stage).

**For the owner's page**
1. New: after Juan a second arc closes six seals with the guardians; all six legendary spots become required chapter ends with Totem Pokémon of your type; the dismissed admins are the villains.
2. Biggest cost or risk: a long required arc behind the last Gym (28 of about 79 quest steps), a story stage beside the Badges, eight bosses built for 18 types.
3. League door (ace 88): a medium-fast six that fights everything arrives at 91 (slow 86 to 88), forced 79. **100 is not reached**; it is question 1. By the project's `level_curve.py` on the stored plan, rerun by me.
4. Work: about 46 tickets, 1,070 text boxes. Engineering's count of an **earlier plan**.

## C, The Long Weather

**Verdict: not ready** (must-fix 1; correct `proposals-campaign-c.md:56` and `annex-levels-c.md:98-99`).

**Reviews' must-fix**

| Review | Finding | Now |
|---|---|---|
| first | 100 claimed, plan gave 96 | put right |
| first | Stale level table and forced figures | put right |
| first | Guardians in the hall impossible | put right (the last keeper's three) |
| first | Ending, spots, Cave of Origin | put right |
| first | Premise false for Mewtwo, Genesect | put right |
| first | Wall of raised route trainers | put right |
| first | Levels that must move not stated | put right (annex 5) |
| first | League asks nothing | put right (one line a room) |
| first | No sketch or sample of the final plan | put right |
| other team | M1 to M5 | put right |

The first review's smaller point on which player stands inside the 27 cells was answered with the false sentence of must-fix 1.

**Checked and held**
- `level_curve.py --plan R/campaign/final-plan-c.txt`: 92/89/77 before the League (slow 88/85/73).
- `model_c.py` from the writer's scratch reproduces the figures: medium-fast 100 all, 96 at 3/4, forced 83; slow 95 and 91; 24 more trainers, 34, 71; friendship, legendary and roster rows; the "more of each new road required" line.
- 129 ids, 405 Pokémon (limit 993), 60 flags, 6.4 hours, 405,000 fights; no League ace passes 99 with shifts.
- "Route132 to Route134 behind the boat": a Surf walk with `agents/mcp/play/maps.py` from Slateport's side reaches no trainer's sight line (read from files, not played).

**Conflicts with the answers**
- Engineering's 65 tickets, 2,000 to 3,100 boxes and 32 Next Step rows are for the uncut plan; the paper says so.
- Balance: Wallace's limit is respected; its "a catch joins at most 4 under" objection is met by dropping the claim.
- Maps and text points (tower's upper floor, Birch's first asking) are handled.

**For the owner's page**
1. New: the story rebuilt around the keepers of one type each, the weather clash in the middle, the Leaders holding seven posts, a fourth trial, Juan's Badge last.
2. Biggest cost or risk: it rewrites the storm's state (29 files, engineering) and puts about 35 levels between Badge 7 and Badge 8; much of the work is not counted again.
3. League door (ace 93): 100 only for a medium-fast six that fights **every** optional trainer; 96 at three quarters; slow 95 (all) or 91 (3/4). By the writer's own `model_c.py` (not stored).
4. Work: 129 new trainers and 405,000 simulated fights belong to the final plan; 65 tickets and 2,000 to 3,100 boxes do **not**.

## Conflicts between the directions' claims

1. **Three different level models.** A raises every trainer in `ladder_a.py`; B uses the tool and raises nothing old; C raises some in `model_c.py`. "97 at three quarters" (A) and "96" (C) are not one measure.
2. **"Forced" is not one team.** A counts what the story requires (chapters 2 and 3 skipped), B and C require half of each new road, balance's list is a third. "Today" differs too: A 14 to 18 under from Winona to Juan and 11 at Sidney; C quotes 8 to 15; balance 9 at Sidney.
3. **The League question is asked in three scales.** A: aces before shifts (92 to 96, 86 to 90, ceiling). B: highest ace any type meets (90, 95, 100). C: the Champion's ace (90, 95, 97, 98).
4. **Simulator counts.** A's 61,600 is one pass (19 bosses x 3,240); C's 405,000 is a first fitting (25 x 16,200). Like for like: 61,600 against 81,000 a pass, about 308,000 against 405,000 to fit.
5. **No League above today's levels has been measured** in any direction; every claim about what 88 to 97 asks of a player is arithmetic.

### Seen in the owner's page while it was being written

Not part of my task; `agents/work/ideas-1/for-the-owner-directions.md` was untracked and unfinished.
- `agents/work/ideas-1/directions-full-table.md`, row "boss bands and the simulator", puts 61,600 beside 405,000 (point 4 above).
- A's "28 tickets, 740 text boxes" has no "first draft" caveat, while B's and C's do.
- B's level row gives only the medium-fast figure; A's and C's also name slow growers (B slow: 86 to 88).
- "The dearest in balance" (A) and "the dearest of the three" (C) stand side by side.
- The page does not repeat must-fix 1, 2 or 3 in the parts I searched.

## Not checked

- Any win rate, hours of play, fight length, or whether a player would like any of it.
- Nothing was built or walked: no new trainer placed, no layout tried, no gate moved; room for events in the named maps.
- No web page was read: other-hack claims were checked only against `sources.csv`, `research/` and the reviews.
- Engineering's ticket, box and hour counts (taken as their arithmetic); save-block sizes.
- Balance's own model (not stored) and its rows.
- The 18 types in the running game (`boss_teams.py` needs an emulator).
- Sample dialogue on screen: only line lengths were counted (none over 34 characters in spoken lines; one stage direction in C's sample is longer).
- The sketches were looked at, not checked square by square.
- `agents/work/ideas-1/checks.md` checks the audits and research, not these papers; I used it only where a paper leans on them.

My run scripts: `/tmp/claude-0/s/935132296579/scratchpad/qa3/`.
