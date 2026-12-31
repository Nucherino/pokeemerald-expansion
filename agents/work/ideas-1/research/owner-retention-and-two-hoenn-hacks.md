<!-- The owner's own research paper, handed to the session of Dec 31, 2026 with the words "a research doc ... for you to use in
conjunction with the NEXT SESSION prompt". Stored as received; one sentence of section 0 named a folder this repository does not
have and was reworded by the orchestrator so that the documents' check passes. Its sources stand in ../sources.csv with the note that
the owner's researcher read them, not this session. -->

# Pokémon ROM Hack Player Retention & Competitive Analysis

**Research date:** 2027-01-01  
**Purpose:** Translate player quit-moment reports and two Hoenn expansion projects into actionable development and test requirements for our `pokeemerald-expansion` game.  
**Status:** Evidence-based desk research; not a hands-on playthrough or an independent ROM audit.

---

## Executive summary

The strongest retention lesson is that **difficulty is not the same thing as friction**. Players in the PokéCommunity discussion describe quitting or approaching a quit point when they feel forced to grind, forced into one team or move choice, unable to understand a mechanic, punished for a route or puzzle mistake, or unable to trust the save. A demanding boss can be satisfying when the player can understand the rules, prepare using information available in the game, and recover without repeating large amounts of low-value content. A superficially easier game can still feel exhausting when it stretches battles, routes, dialogue, or progression without adding decisions.

The two comparison projects show complementary strengths:

- **Hoenn’s Last Wish (HLW)** is the stronger public example of a coherent Hoenn reimagining with a clear narrative premise, custom regional forms, documented Casual/Hard trainer teams, optional level caps, multiple challenge settings, side quests, rematches/raid bosses, and extensive quality-of-life options. Its main story is described as complete through the Elite Four (eight Gyms) at approximately 30–50 hours. The Battle Frontier and further postgame are still in development. The feature set is well documented, but the public pages do not establish completion rates, actual pacing telemetry, or the quality of every story beat.
- **Pokémon Emerald EX** is the stronger example of expanding vanilla Hoenn’s footprint: it advertises 16 Gyms, new towns/routes/areas/events, expanded towns/routes, and an expanded roster. A player’s partial badge-route notes show new gym checkpoints interleaved with familiar Hoenn locations. However, the precise Gym Leader order, teams, and complete cap curve are not published in the accessible documentation; launch feedback includes one report of a first boss 3–6 levels above the player and a need to grind, plus map, roster-variety, typo, and collision feedback. Its current HackDex listing is v1.0.5 (updated October 2026), whose changelog fixes several of the technical issues reported earlier. It is not possible to conclude from the public evidence that all 16 Gyms are mechanically distinct or that the added length is consistently content-dense.

For our game, the recommended approach is to **keep the existing Monte Carlo boss win-rate system unchanged** and add a separate player-experience measurement layer. The battle system should continue to answer “How hard is this encounter for this player model?” A companion campaign-quality layer should answer “How much time, grinding, backtracking, information gathering, resource expenditure, or repeated content does the player need to reach and recover from it?” These are different questions and should be reported separately.

### Highest-priority development actions

1. **Progression and XP-budget gate:** Prove that a normal mandatory route supplies enough experience and resources to reach an intended boss-level band without required wild grinding.
2. **Save, warp, collision, and softlock regression suite:** Make progress loss and inaccessible objectives release-blocking defects.
3. **Boss strategy-diversity and information gate:** Ensure encounters reward preparation and matchup knowledge without silently requiring one exact Pokémon, move, or external wiki lookup.
4. **Failure-recovery audit:** Measure how much content a player must repeat after a loss and how far they are from a reliable recovery point.
5. **Player-time QoL baseline:** Provide readable type/ability information, move recovery, sensible text and battle speed controls, and non-taxing field-move access where compatible with the intended design.

---

## 0. Research method and confidence rules

### Scope and limitations

- The matching PokéCommunity source was identified as **“What ‘Quit Moment’ made you drop a large Pokemon Fangame/Hack?”**, a five-page discussion started on December 1, 2023. Search and page retrieval exposed relevant posts from pages 1, 3, 4, and 5. Page 2 and some JavaScript-dependent page content could not be read reliably. This is a qualitative sample of public self-reports, not a representative survey or a complete coded census.
- The thread starter’s opening examples (bad grammar, forced grinding, long cutscenes, empty routes, poor puzzles) are **prompt examples**, not evidence that multiple players experienced those exact problems. They are not treated as recurring findings unless participant replies independently support them.
- HLW’s website, feature pages, trainer-team index, PokeCommunity release thread, HackDex listing, and a December 24, 2026 Reddit update were examined. Its public Google Sheets documentation did not render as a readable workbook. The interactive Pokédex and several team-detail widgets also rely on JavaScript, so individual Pokémon availability and every trainer set could not be audited from the text view.
- Emerald EX’s HackDex page and release discussion were examined. Its linked Master Doc spreadsheet and Level Up Learnsets Google Doc did not render as readable documents. A third-party ROM Hack Guides page exposes some of the creator-documented encounter data, but labels itself version 1.0.4 rather than the current HackDex v1.0.5. Its coverage and limitations are called out below.
- No ROM was downloaded, patched, or played. No claims below should be read as independent verification of in-game behavior.
- The current project repository was not mounted in this working environment. This report is prepared as a drop-in file for a research folder under the repository's documents; exact existing documentation conventions, build scripts, and simulation artifact paths could not be verified, and no Git commit was made.

### Evidence labels

| Label | Meaning |
|---|---|
| **Repeated signal** | Similar concern appears in more than one distinct participant report or in multiple independent examples. This is qualitative, not a frequency estimate. |
| **Isolated signal** | One participant or one project report. Worth testing, but not a claim about the community as a whole. |
| **Prompt example** | A hypothetical example from the thread starter, not a participant’s reported quit event. |
| **Confirmed feature** | Explicitly listed by the project’s own site, release page, or creator. Confirms the feature is advertised, not its quality or player benefit. |
| **Player feedback** | A player’s report or opinion. Useful for finding risks, but not proof of prevalence or current status. |
| **Unknown / unverified** | The relevant documentation, build behavior, or player outcome was not available to inspect. |

Confidence describes the **evidence for the statement**, not a score for the game. “High” means the feature or quoted report is directly visible in the cited source. “Medium” means the interpretation is supported but qualitative or version-limited. “Low” means evidence is anecdotal, incomplete, or dependent on unavailable documentation.

---

## 1. Player retention analysis: quit-moment discussion

### Overall interpretation

The thread shows no single universally preferred difficulty philosophy. Some players dislike being forced to grind; another dislikes level scaling because it removes the option to overlevel and overpower a difficult boss. Some players strongly value Exp. Share All, while others dislike routine Pokémon switching to distribute experience. The reliable design lesson is therefore **player agency and honest expectation-setting**, not “remove all grinding” or “always use level scaling.” Make progression legible, offer reasonable options, and avoid making one playstyle mandatory without warning.

### 1.1 Difficulty and progression

**Observed signal — repeated, with conflicting preferences.** Reports discuss awkward level caps, bosses that appear above the expected cap, large level gaps, level-scaling systems that remove the ability to overprepare, and fights that feel like a single-solution test. One player described a Pisces Gym Leader’s Lunatone as above the stated cap and a fight that could force a full replay of trainers and a puzzle. Another described a first Emerald EX boss whose team was 3–6 levels above their party. A different participant disliked Unbound’s trainer scaling because it prevented the player from grinding and returning stronger. A Run and Bun player felt that banning common mechanics reduced team-building to finding the one solution the designer expected.

- **Underlying problem:** The game’s implied preparation contract differs from the player’s available tools, or the boss removes too many viable solutions.
- **Why it frustrates:** The player cannot reliably predict whether they are underprepared, whether the cap is accurate, or whether an alternative team can win. Failure can feel like a hidden rule or a forced rebuild rather than a lesson learned.
- **Likely design mistake:** Balancing only around the intended ace level or one “correct” player team; applying a cap inconsistently; disabling mechanics without offering multiple viable alternatives; hiding the level expectation.
- **Prevention:** Define a target level band per mandatory boss and validate it against the mandatory XP path. Ensure a level cap never conflicts with the boss’s intended level. Keep multiple broad team archetypes viable, or clearly label a special challenge that intentionally tests a narrow mechanic. Publish optional caps and mentor guidance without requiring players to use them.
- **Validation:** Run the existing Monte Carlo matchup/advice/level/team-composition grid. Add static checks for cap-versus-boss-level mismatches and a “viable strategy diversity” report. Manually test a standard blind playthrough, a conservative team, and a player who deliberately overprepares.

### 1.2 Grinding and resource requirements

**Observed signal — repeated, but preference-dependent.** The thread contains complaints about slow early progression, XP curves, fights stretched by changes intended to lengthen battles, and the need to farm random encounters. It also includes a player who considers the absence of Exp. Share All after the first Gym a quit trigger, and another who dislikes having to rotate Pokémon solely to distribute small amounts of XP. In contrast, a player dislikes level-scaling trainers because it removes the option to grind and return overpowered; another argues that infinite XP/resource grinding is not interesting.

- **Underlying problem:** The game makes the player perform repetitive actions to satisfy an opaque progression threshold, or it removes a progression choice that some players enjoy.
- **Why it frustrates:** Grinding consumes time without adding new tactical or exploratory decisions. Conversely, aggressive level scaling can invalidate player effort and remove the power fantasy of becoming stronger.
- **Likely design mistake:** Setting boss levels without calculating mandatory XP; placing too many mandatory battles between healing points; requiring a six-Pokémon party to share insufficient XP; using scaling to erase all consequences of optional training; making scarce resources a repetitive farm rather than a meaningful choice.
- **Prevention:** Calculate XP earned from required trainers and expected required encounters for different party policies. Keep optional training meaningful but never mandatory for a reasonable route. Consider a configurable Exp. Share/party-XP policy or a bounded level-scaling policy rather than one universal rule. Provide clear, repeatable training alternatives only where deliberate grinding is part of the game’s identity.
- **Validation:** Compute XP deficit to the next boss target for one-, three-, and six-member parties under the intended experience policy. Convert any deficit into estimated wild encounters and report the expected and 90th-percentile grind burden. Check whether optional grinding still produces a noticeable but bounded advantage.

### 1.3 Storytelling and dialogue

**Observed signal — isolated reports, but high impact when it occurs.** One player said a future-Hoenn setting lost immersion when a familiar native Pokémon associated with a known character was replaced by a Fakemon without explanation. Another disliked the way Hoenn characters were written out of character. A separate report described a forced cave event that killed the protagonist and switched control to an underleveled second protagonist, creating a jarring and poorly prepared transition. The thread starter also mentions unskippable cutscenes and one-note writing as hypothetical examples; those are not counted as participant evidence by themselves.

- **Underlying problem:** Narrative changes break established character, regional, or player-character expectations without sufficient setup or payoff.
- **Why it frustrates:** Long-time players bring strong expectations about Hoenn’s people, places, Pokémon, and relationships. A deliberate subversion can work, but an unexplained substitution or forced perspective switch can feel like a continuity error.
- **Likely design mistake:** Treating familiar characters and Pokémon as interchangeable labels; failing to seed major plot reversals; writing dialogue without character-specific voice and motivation; making a long sequence mandatory after a failure.
- **Prevention:** Maintain a character/region continuity sheet. For every changed familiar Pokémon, relationship, or event, record the in-world reason and the scene where the player learns it. Foreshadow protagonist/party changes and preserve a meaningful way to understand the transition. Support text-speed control and safe cutscene skipping or acceleration.
- **Validation:** Human narrative review using a character-voice checklist; first-time-player comprehension tests; a script-level audit for long unskippable event chains and repeated dialogue after failure. Automated grammar checks help, but cannot judge voice or emotional payoff.

### 1.4 Route and dungeon design

**Observed signal — repeated.** One player dropped Clover after repeatedly getting lost in unintuitive maps and reaching a point where the objective was unclear. Another reported a potentially bugged Magikarp puzzle in Prism that could not be solved using the advice they received. Another account described being forced into a cave event and an abrupt character switch. The thread starter’s empty-space and time-wasting puzzle examples are prompt-only, but the replies independently reinforce navigation and puzzle-friction risks.

- **Underlying problem:** The player cannot infer the intended route or objective, or a puzzle consumes time without rewarding observation or decision-making.
- **Why it frustrates:** Navigation uncertainty becomes repeated backtracking. An unclear or broken puzzle can stop all story progress, while a long puzzle before a boss amplifies the cost of losing.
- **Likely design mistake:** Measuring dungeon difficulty by steps, dead ends, or obscure prerequisites; placing critical information in one missable line; not testing routes with players unfamiliar with the map; failing to provide a recovery or reset path.
- **Prevention:** Make the objective and major exits legible. Give puzzles a consistent clue language and optional progressive hints. Avoid dead ends that only add walking, and put recovery points before long challenge sequences. Make key items and route blockers visible in the map design and event logic.
- **Validation:** Map-graph reachability and dead-end analysis; automated item/warp reachability tests; first-time navigation tests that record time-to-objective, wrong turns, backtracking, and hint requests. Test puzzle reset and failure states.

### 1.5 Battle mechanics and RNG

**Observed signal — mechanics/framing complaints repeated; explicit RNG complaints not found in the retrieved sample.** Players objected to fights that banned major mechanics, demanded one specific trick, relied on surprising type/ability knowledge, or were deliberately lengthened by damage-system changes. One participant called an inverse-type Gym a hard quit point. The retrieved posts did not establish a recurring complaint about critical-hit, accuracy, or other RNG streaks specifically.

- **Underlying problem:** A battle feels decided by hidden information, arbitrary restrictions, or attrition rather than informed decisions.
- **Why it frustrates:** Players lose confidence that their own team-building skill matters. Excessive battle duration compounds frustration even if the encounter is technically winnable.
- **Likely design mistake:** Treating “more turns” or “fewer legal tools” as a substitute for meaningful tactical depth; using unfamiliar rules without teaching them; failing to measure damage variance and battle length.
- **Prevention:** Use varied, readable battle plans rather than hard counters alone. If a fight introduces a special rule, teach it before the decisive battle. Preserve multiple strategies unless the encounter is explicitly presented as a puzzle challenge. Review battle-duration targets as well as win rates.
- **Validation:** Existing simulator plus metrics for turns, action count, damage variance, reset/retry burden, and the number of viable team archetypes. Add seeded simulations for critical/accuracy/status variance; separately report tail outcomes rather than treating them as average difficulty.

### 1.6 Quality of life

**Observed signal — repeated.** Direct reports include forced HM move slots, missing move-deleter/egg-move-transfer convenience, lack of Exp. Share All, and vanilla text speed that one player considered intolerably slow. These preferences are not universal, but they repeatedly concern time, moveslot freedom, and avoidable menu friction.

- **Underlying problem:** The game makes the player spend attention on maintenance tasks instead of exploration and battles.
- **Why it frustrates:** A forced field move constrains team construction; relearning a move may require catching/training a replacement; slow text and repeated menu actions make every session feel longer.
- **Likely design mistake:** Keeping legacy restrictions by default without asking whether they support the intended experience; omitting common convenience controls; treating the player’s time as free.
- **Prevention:** Provide field-move access without a permanent moveslot tax where practical; keep move reminders accessible; make XP distribution and text/battle speed configurable; reduce repetitive confirmation and travel interactions.
- **Validation:** UI/input smoke tests; measure number of menu actions and frames for common tasks; playtest both defaults and toggles; ensure optional speed and XP settings do not break event triggers or balance assumptions.

### 1.7 Technical stability

**Observed signal — isolated reports, critical severity.** One player described a ROM whose normal saving did not work and required save states. Another thought a puzzle in an unfinished build might be bugged. The Emerald EX release discussion later records collision, movement-permission, event, and map-item defects. A single save defect can outweigh many good design decisions because it threatens the player’s progress.

- **Underlying problem:** The player cannot trust that progress will persist or that mandatory map/event states are reachable.
- **Why it frustrates:** Technical failure invalidates time investment and makes players fear continuing.
- **Likely design mistake:** Insufficient save/load regression, incomplete map-transition checks, or no automated test of event flags after loss/reload.
- **Prevention:** Treat save integrity, softlocks, inaccessible items, broken warps, and collision blockers as release blockers. Keep a deterministic smoke route through every critical progression transition.
- **Validation:** Save → power-cycle/reload → verify party, inventory, flags, position, and event progression. Automated warp graph checks, map collision audits, and scripted regression for known high-risk events.

### 1.8 Player freedom and accessibility

**Observed signal — repeated.** Forced HMs reduce team freedom; undocumented Fakemon typing forces trial-and-error damage; some difficulty modes prevent use of broad categories of moves or team strategies; level scaling can remove the player’s ability to prepare in their preferred way. The thread also contains opposing preferences about XP sharing and grinding, reinforcing the need for options rather than a universal assumption.

- **Underlying problem:** The game hides relevant information or silently narrows the set of legitimate ways to play.
- **Why it frustrates:** Players cannot make informed team decisions, or discover too late that their preferred strategy has been invalidated.
- **Likely design mistake:** Assuming players will use external wikis; removing tools without communicating the rule; confusing challenge with restriction; failing to expose meaningful configuration choices.
- **Prevention:** Make type, ability, move-category, and boss-rule information available in-game. Offer difficulty presets and optional level-cap/XP controls where the intended design allows them. Give mentor advice actionable information, not only flavor text.
- **Validation:** Audit the percentage of encountered species and boss mechanics covered by the in-game Dex/mentor system. Run blind-player tests without external references. Measure how many diverse team archetypes remain viable.

### Retention findings: what is recurring, isolated, or not established?

| Category | Evidence status | Interpretation |
|---|---|---|
| Difficulty / progression | **Repeated signal** | Level gaps, cap alignment, scaling, and one-solution encounters appear in multiple reports. Preferences about scaling differ. |
| Grinding / resources | **Repeated, polarized** | XP bottlenecks and repetitive battles are criticized; some players still want the option to overlevel or grind. |
| Story / dialogue | **Several isolated signals** | Character voice, regional continuity, and abrupt plot transitions can cause disengagement, but the sample does not establish a universal story complaint. |
| Route / dungeon design | **Repeated signal** | Lost navigation, unclear objectives, and potentially broken puzzles appear in multiple accounts. |
| Battle mechanics / RNG | **Mechanics complaints present; RNG not established** | Single-solution restrictions and excessive battle length are evidenced. No recurring RNG complaint was found. |
| Quality of life | **Repeated signal** | HMs, move recovery, XP distribution, and text speed show recurring time/agency concerns. |
| Technical stability | **Isolated but high impact** | Save and puzzle/route bugs are not frequent in the retrieved sample, but severity is high. |
| Player freedom / accessibility | **Repeated signal** | Information gaps and restrictions on team-building recur across different complaints. |

---

## 2. Hoenn’s Last Wish analysis

### 2.1 Confirmed project facts

| Area | Publicly confirmed information | Evidence status |
|---|---|---|
| Setting / premise | Alternate timeline in which Rayquaza failed to stop Groudon and Kyogre; Hoenn’s population has been displaced; Zinnia or Zenno travels back in time with Jirachi and Celebi to prevent the disaster. | Confirmed on project site. |
| Region / cast | Different version of Hoenn, new characters, different Gym Leaders, rival Luka, and Wish Forms. | Confirmed on project site and developer post. |
| Campaign | Main story described as complete through all eight Gyms and the Elite Four, including dozens of side quests; advertised estimate is roughly 30–50 hours. | Developer/project statement, not independently measured. |
| Postgame | Some legendary Raid Bosses and rematches are already available. Battle Frontier and additional postgame content remain in development. | Explicit current-status statement. |
| Pokémon | Exclusive Wish Forms and broad rebalance of stats, abilities, learnsets, and movepools; public site exposes Wish Dex, Buffed Dex, and Pokédex sections. | Features confirmed; detailed interactive availability data was not retrievable. |
| Difficulty | Casual and Hard modes, optional level caps, adjustable battle settings, Nuzlocke and randomizer options. Public trainer-team index compares Casual and Hard teams. | Confirmed advertised features. |
| Trainer encounters | Public indexes cover Gym Leaders, Elite Four/Champion, special battles, rivals, Team Magma, and Team Aqua. | Encounter documentation structure confirmed; not every individual team was manually inspected. |
| QoL | DexNav, HM use without teaching a move, infinite candy/level-cap support, accessible Move Reminder, portable PC access, reusable TMs, 2x/4x speed, auto-run, type/effectiveness hints, battle information, party-wide Exp. Share toggle, nature mints, Linking Cord evolutions, and additional controls. | Confirmed across project feature pages and developer post. |
| Training philosophy | EV training is removed; Pokémon remain at zero EVs, while vitamins raise IVs. The project describes this as a way to avoid repetitive EV grinding. | Confirmed on QoL page. |
| Optional sandbox | Wish Menu is an optional built-in sandbox/debug tool, disabled by default. Documentation warns that indiscriminate use can cause crashes, glitches, broken quests, or permanent save problems. | Confirmed, including explicit warning. |

### 2.2 Design evaluation

**Campaign structure and pacing.** Eight Gyms, Elite Four, side quests, and an advertised 30–50-hour main campaign provide a substantial but bounded story arc. The premise gives the expanded region a narrative reason to be different, rather than merely adding more towns and trainers. The public evidence confirms scope, but does not reveal actual time spent walking, fighting, reading dialogue, or backtracking. The 30–50-hour estimate is a project statement, not a measured median.

**Story and character development.** The strongest structural choice is that the altered Hoenn is tied to an understandable counterfactual: Rayquaza’s failure causes a future catastrophe, and the player returns to prevent it. Zinnia/Zenno, Jirachi, Celebi, Luka, and new Gym Leaders give the journey a cast and a reason to reinterpret recognizable places. This is a useful template for our game: preserve the identity of the original region, but make the expansion’s differences causally meaningful. The actual dialogue quality, character arcs, and scene-to-scene pacing are **not verified** by the accessible public text.

**Regional forms and Pokémon availability.** Wish Forms and extensive rebalance are central identity features. The tier-list page claims that every Wish Form has been balanced to be viable on Hard and that any Wish Form can comfortably clear Casual. This is a clear design intent toward broad viability. However, the JavaScript Pokédex and linked workbook did not render fully, so this research cannot verify how early each form is obtainable, whether the regional roster is distributed evenly across the campaign, or how often the player must rely on outside documentation.

**Gym and boss encounter design.** The public trainer index exposes teams by mode and category, and identifies Terra as the first Gym Leader and Rio as the eighth. The Elite Four page documents a distinctive Hard-mode rule: each Elite Four battle has a 50% chance to be a Double Battle, with duplicate Pokémon and held items disallowed within the challenge. Special story fights and optional encounters are listed with rewards. This is stronger transparency than a project that only says “trainer teams updated.” It also creates a test obligation: players should understand format constraints before committing to the challenge, and encounter variability should be measured for difficulty consistency.

**Difficulty customization.** Casual/Hard, optional level caps, battle settings, item-use settings, normal/hard Nuzlocke, randomizer, and candy options give players control over the experience. The PokeCommunity release thread also describes a menu with multiple modes, level-cap controls, battle items, and a Wish Menu. This supports distinct player intentions without forcing one difficulty style on everyone. The trade-off is configuration complexity: options need clear presets, descriptions, and safe defaults so players do not unknowingly invalidate the balance model.

**Quality of life.** HLW’s list directly addresses many quit-moment pain points: field HMs do not consume moveslots; move reminders, reusable TMs, party PC, DexNav, type/effectiveness information, speed controls, auto-run, and experience options remove repetitive maintenance. The decision to make many options configurable is especially useful: players can keep a familiar ruleset while opting into convenience. The no-EV-training system is a more fundamental rules change and should not be copied blindly; it changes the competitive/stat-training model rather than merely reducing menu friction.

**Side quests and optional content.** The project claims dozens of side quests and lists optional special battles with rewards. This is a strong model for giving players meaningful detours without turning every optional encounter into mandatory level padding. The exact quest quality, reward cadence, and percentage of optional content required by a typical run remain unverified.

**Rematches and postgame.** Legendary Raid Bosses and challenging rematches are available, while the Battle Frontier and further postgame are still in development. This shows a layered approach: finish the narrative campaign first, then expand competitive/repeatable systems. It also means the project is not fully complete as a total endgame package.

**Technical stability and completeness.** The public build has received multiple patches/hotfixes; the release discussion documents fixes to Nuzlocke functionality and a softlock involving an egg after a Hard Nuzlocke loss. A December 2026 developer post described the main story as complete through the Elite Four and noted that a hotfix had already been needed. This demonstrates active maintenance, not proof of zero remaining defects. The Wish Menu’s explicit warning about possible save problems should be treated as a real risk, even though it is optional and disabled by default.

### 2.3 Lessons worth borrowing

1. Make a changed region feel like a consequence of the story premise, not a disconnected new game using familiar names.
2. Publish trainer teams, format rules, rewards, and difficulty differences so preparation is based on in-game knowledge rather than guesswork.
3. Offer broad difficulty presets plus opt-in controls for level caps, items, or challenge rules.
4. Remove repetitive field and training chores without automatically removing all challenge.
5. Give optional side quests and rematches their own value; do not rely on mandatory trainer count to create campaign length.
6. Keep debug/sandbox features clearly optional, explain their effect on saves/progression, and do not use them as a substitute for normal-play balance.

### 2.4 Risks and unknowns

- **Scope risk:** 30–50 hours, new characters, forms, side quests, special fights, and optional systems create a large content/QA surface. No public completion telemetry was found.
- **Information risk:** interactive Dex/team details and the full documentation workbook could not be completely inspected here.
- **Configuration risk:** many toggles multiply the test matrix and may cause players to create combinations the team has not balanced.
- **Sandbox risk:** project documentation explicitly warns of crashes/glitches/permanent save problems from Wish Menu misuse.
- **Postgame completeness:** Battle Frontier and additional postgame remain in development; the campaign is complete, but the entire endgame suite is not.
- **Version-label risk:** public pages use slightly different labels (0.9.1 build, v0.9.1.2 in a December post, and a PokeCommunity thread title showing patch 0.9.1.6). Confirm the exact patch binary before comparative playtesting.

---

## 3. Pokémon Emerald EX analysis

### 3.1 Confirmed project facts

The current HackDex listing identifies **Pokémon Emerald EX v1.0.5**, updated in October 2026. The project describes itself as an expanded Emerald with new routes, towns, special areas and events; expanded routes and towns; 16 Gyms (eight additional Gyms); a 479-Pokémon expanded roster; updated learnsets, stats, abilities, and trainer teams; and a near-Vanilla difficulty goal. It is based on Pokémon Emerald and distributed as an XDELTA patch for a clean Emerald ROM.

The creator’s July 2026 release thread also lists a physical/special split and an in-game debug menu. The linked materials are a Master Doc spreadsheet and a Level Up Learnsets Google Doc, but neither was readable in the available browser view.

### 3.2 How the extra Gyms appear to be integrated

A player’s partial Nuzlocke notes list Gym checkpoints in this observed order: Rustboro, Petalburg Woods, Dewford, Slateport, Verdanturf, Mauville, Fallarbor, Lavaridge, Petalburg, Fortree, and Lilycove. The player explicitly says the list is incomplete because their run ended at the last listed Gym. This is **player-observed evidence, not an official route guide**, but it suggests that new badge checkpoints are interleaved with familiar Hoenn landmarks rather than simply appending eight Gyms after the vanilla Elite Four.

That is a promising regional-expansion pattern: retain recognizable towns and progression anchors while adding new settlements/areas that can host new challenges. It is not enough to prove that all eight additional Gyms have distinctive themes, story roles, or team mechanics. The accessible official listing confirms the count, but not the full Gym order or leader teams.

### 3.3 Campaign length and progression

The stated goal is to make Emerald feel much larger, with more wilderness between settlements. HackDex labels the game as 8+ hours, but that label is not a measured completion-time study and does not establish how much of that time is meaningful content. Sixteen Gyms should extend the badge progression, but the public data does not establish whether the extra checkpoints improve pacing or merely add encounters.

Player feedback is mixed in a useful way:

- One player said they enjoyed the larger routes and extra Gyms, but thought the large maps could use more interesting elevation and geography.
- Another player found early Pokémon variety repetitive before Watson and said the variety improved around Frozen Heights.
- One early player reported reaching the first boss with opposing Pokémon 3–6 levels higher and could see no path to catch up without random-wild grinding. Another reply criticized difficulty created by inflating Gym levels.

These are individual reports from the launch discussion, not proof that the current v1.0.5 build has the same issues. They identify test targets: early-game roster variety, level/XP budget, and large-map traversal value.

### 3.4 Pokémon availability and variety

The official HackDex listing advertises 479 Pokémon. A third-party route/encounter guide built from the creator’s documentation reports 485 Pokémon for v1.0.4 and 120 populated areas out of 132 listed. The six-Pokémon discrepancy and version difference are unresolved; do not treat the two counts as interchangeable. The third-party guide says the creator’s table contains encounter rates but no wild-level column, no trainer/Gym teams, no complete Gym order, and no official level-cap table. Four encounter tables are identified as unfinished in that version of the documentation.

The pre-Watson variety complaint is relevant even in an expanded Pokédex: **a large total dex does not guarantee meaningful variety at the point where players need it**. Early routes must provide enough viable choices for the early boss sequence, not merely a high overall species count.

### 3.5 Trainer progression and difficulty philosophy

“Near Vanilla” is the stated design aim, with updated trainer teams. However, the player report of a 3–6-level gap at the first boss is a notable discrepancy between stated intent and at least one player’s observed experience. The public documentation did not supply the full trainer teams, complete 16-Gym order, or level caps. A Nuzlocke player independently recorded the first 11 observed caps, but that list ends before the full campaign and should not be treated as an official source of truth.

This creates a transparency lesson: if a game uses caps or expects a defined boss level, publish them (optionally behind a spoiler toggle) and verify that the mandatory route supports them. “Near Vanilla” should be translated into measurable experience expectations, not left as a slogan.

### 3.6 Vanilla Emerald integration

The project retains Emerald as its base, preserves familiar route/town anchors, and expands the geography with new routes, towns, special areas, and events. The partial Gym sequence indicates that additions are woven into Hoenn’s recognizable progression. This is a plausible way to make the game feel like a larger Emerald rather than an unrelated region.

The risk is that more wilderness between settlements increases travel time. One player liked the longer routes, while another asked for richer elevation/geography. A separate player described early species variety as repetitive. These comments point to a content-density question: a longer route should reveal new geography, Pokémon, decisions, rewards, or story—not simply add more tiles.

### 3.7 Technical polish and release maturity

Launch feedback recorded typos, inconsistent capitalization, collision/movement-permission defects, a group of Aqua Grunts blocking a route with one stuck in trees, incorrect signage, missing flavor text, and inaccessible items. A separate comment described a Fallarbor Gym softlock in the 1.0.1 changelog. The current HackDex v1.0.5 changelog later lists typo fixes, Lavaridge door-animation fixes, collision fixes, Safari Zone item boundary corrections, a Rustboro Gym sign correction, and a secret-boss skip fix. That is evidence of active maintenance and several concrete fixes; it does not establish that every launch complaint was fixed.

### 3.8 Does 16 Gyms meaningfully improve the campaign?

**What can be concluded:** the creator deliberately adds eight Gym checkpoints and new Hoenn geography; at least one player liked the extra Gyms and the larger routes; the partial badge notes show new checkpoints placed among familiar Hoenn locations.

**What cannot be concluded from the available evidence:** whether each Gym has a distinct battle identity; whether new route/town segments contain enough unique exploration and story; whether the full level curve is smooth; whether the final 16-Gym campaign feels cohesive; or whether players complete more of the game because of the added content.

The right lesson is not “16 Gyms is better.” It is: **add a progression node only when it has a distinct gameplay or narrative purpose, a fair preparation path, and a reward that makes the extra detour feel earned.** Track content density and XP economy as the map grows.

---

## 4. Cross-project comparison matrix

This matrix uses qualitative evidence labels rather than numeric scores. The PokéCommunity source is a collection of player pain signals, not a game, so its column indicates what players report valuing or rejecting rather than rating a product.

| Criterion | PokéCommunity quit discussion | Hoenn’s Last Wish | Pokémon Emerald EX | Evidence / confidence |
|---|---|---|---|---|
| **Player retention** | Shows multiple quit/near-quit triggers around progression, route clarity, information gaps, QoL, and bugs. No retention rate. | Feature set is designed to reduce friction and support different playstyles; no completion or retention telemetry found. | Added Gyms/routes attract some positive interest; launch thread also has early difficulty and polish concerns. No retention telemetry. | **Medium** for player pain themes; **low** for comparative retention outcomes. |
| **Difficulty fairness** | Repeated complaints about level gaps, cap conflicts, hidden mechanics, scaling, and single-solution fights. Preferences differ. | Casual/Hard teams, optional caps, battle rules, Nuzlocke modes; teams are publicly indexed. No published win-rate data. | Near-Vanilla goal and updated teams; one early 3–6-level boss gap report; full public boss teams/caps unavailable. | **High** for advertised features; **medium/low** for actual fairness. |
| **Campaign pacing** | Reports cite slow early progression, forced grind, overly long battles, unclear route navigation, and repeat-heavy sequences. | Eight Gyms + E4 + side quests, estimated 30–50 hours; no per-segment pacing data. | 16 Gyms, new towns/routes and more wilderness; 8+ hour label; route density and full campaign time unverified. | **Medium** for scope; **low** for actual pacing quality. |
| **Story quality** | Individual reports cite out-of-character Hoenn cast, lost regional continuity, edgy tone, or abrupt protagonist transition. | Strongly integrated alternate-Hoenn premise and named cast; script/dialogue quality not independently reviewed. | Expansion retains vanilla Hoenn anchors; little public story detail available to judge character arcs. | **Medium** for premise/continuity structure; **low** for execution quality. |
| **Content density** | Complaints about mazelike/unclear maps, empty route space, long low-value battles, and puzzles without usable clues. | Dozens of side quests, optional special battles/rewards, and rematches; actual density not measured. | More wilderness and 16 Gyms; players disagree on large-route value and ask for more interesting geography. | **Medium** for content features; **low** for density outcome. |
| **Pokémon variety** | One player found an almost-all-Fakemon future Hoenn less immersive without lore explanation and undocumented types. | Wish Forms, rebalanced roster and public Dex index; complete availability/encounter schedule not verified. | 479 stated roster; third-party v1.0.4 guide counts 485; one player reports limited early variety before Frozen Heights. | **High** for advertised roster features; **medium/low** for encounter distribution. |
| **Player freedom** | Forced HMs, disabled strategy tools, hidden typing, and scaling that blocks overleveling reduce agency for some players. | Extensive toggles for difficulty, caps, items, XP, and sandbox; strong agency, with complexity/safety trade-offs. | Near-Vanilla goal and debug menu; less evidence of player-facing controls; detailed docs unavailable. | **High** for HLW configuration features; **low/medium** for comparative freedom outcomes. |
| **Quality of life** | Recurring requests/quit triggers include HM freedom, move recovery, Exp. Share, and faster text. | Very broad QoL menu: HM access, PC, reusable TMs, Move Reminder, speed, hints, DexNav, etc. | Debug menu; some current patch fixes and updated systems; complete convenience list not verified. | **High** for advertised HLW QoL; **medium** for EX. |
| **Technical polish** | Save failure and possibly broken puzzle are isolated reports but high severity. | Active patching and documented bug fixes; Wish Menu carries explicit save/crash warnings. No current defect audit. | Early player reports of collision, movement, text, item, and softlock issues; v1.0.5 changelog fixes several categories. | **Medium** for known issue/fix history; **low** for present defect rate. |
| **Replayability** | Players express interest in varied team-building; few measurable replay results. | Nuzlocke/randomizer, Wish Menu, raids, rematches; full Battle Frontier still in development. | 16-Gym campaign, expanded dex, and debug menu; postgame detail is limited in accessible sources. | **High** for HLW’s advertised replay systems; **low/medium** for realized long-term replay value. |

### Comparative takeaway

HLW is the better reference for **player-facing systems and transparent difficulty configuration**. Emerald EX is the better reference for **regional expansion and inserting new progression nodes into a familiar map**. The quit-moment thread is the better reference for **what to guard against**. None of these sources proves that feature quantity alone improves retention; our own playtests and telemetry must decide whether each feature earns the player’s time.

---

## 5. Player-retention risk register

| ID | Risk | Evidence signal | Severity if present | Confidence | Detection / mitigation |
|---|---|---|---|---|---|
| R-01 | Mandatory XP grind caused by a boss-level mismatch | Multiple discussion reports; Emerald EX early boss report | High | Medium | XP budget per mandatory route; simulate multiple party sizes; adjust boss level or XP sources. |
| R-02 | Level cap conflicts with boss ace or cap information is hidden | Pisces report; EX players requested cap documentation | High | Medium | Build-time cap/ace consistency check; spoiler-safe cap display; route XP validation. |
| R-03 | Boss requires one narrow team or disables common strategies | Run and Bun report; inverse-battle complaint | High | Medium | Strategy-diversity simulation; mentor advice; publish special rules; review counter accessibility. |
| R-04 | Important type/ability information requires external research | Fakemon typing/documentation complaint | High | Medium | In-game Dex/battle info coverage audit; blind-playtest without external wiki. |
| R-05 | Route or puzzle blocks progress through poor navigation or missing reset/hints | Clover navigation, Prism puzzle, cave sequence reports | High | Medium | Map graph checks, puzzle state tests, first-time navigation playtests, progressive hints. |
| R-06 | Story reversals break character/regional continuity | OOC cast and unexplained regional Pokémon replacement reports | Medium | Medium | Character/region bible, continuity review, comprehension playtest. |
| R-07 | Mandatory field/move/menu chores reduce team freedom | HM, move-relearner, XP-share, text-speed complaints | Medium | High for existence of complaints | QoL baseline and configurable settings; UI-task tests. |
| R-08 | Battle duration is increased without adding meaningful decisions | Long-battle criticism in thread | Medium | Medium | Track median/P90 turns and battle actions; remove damage/HP padding that only adds time. |
| R-09 | Save, warp, collision, or event bugs destroy progress | Save failure and puzzle reports; EX launch defects | Critical | Medium for defect examples, low for prevalence | Save/reload, warp reachability, collision and softlock tests as release gates. |
| R-10 | RNG variance creates unfair-feeling loss streaks | No recurring explicit RNG complaint found in retrieved thread | Medium if detected | Low / proactive only | Seeded variance analysis and tail-risk reporting; do not label this a demonstrated community theme. |
| R-11 | Large maps and added Gym count become filler | Prompt example; EX mixed map feedback | Medium | Low/medium | Track meaningful content density, route backtracking, encounter variety, and unique rewards. |
| R-12 | Optional debug/configuration features break progression or save integrity | HLW Wish Menu warning; EX debug menu advertised | High | High for HLW documented risk | Keep sandbox opt-in; isolate from normal progression; test every supported toggle combination. |

---

## 6. Recommendations for our project

Development costs are relative estimates because the repository and current task board were not accessible: **S** = small, **M** = medium, **L** = large. They are not person-day estimates.

### P0 — essential safeguards

| Recommendation | Problem addressed | Proposed implementation | Expected player benefit | Cost | Potential unintended consequences | Validation |
|---|---|---|---|---|---|---|
| **P0.1 — Mandatory-route XP and level-curve contract** | Bosses can be numerically unreachable without extra grinding, or caps can conflict with boss levels. | For every mandatory boss, record intended level band, ace level, optional cap, XP earned on the mandatory path, and expected party-size assumptions. Compute a minimum/typical/high XP budget for active-party and party-wide XP policies. Fail the build when the cap is below the boss ace or the XP deficit exceeds the agreed tolerance. | Players can prepare by playing the adventure rather than farming random encounters. | M | Overly generous XP can trivialize bosses; a single six-Pokémon assumption can misrepresent players who rotate teams. | Static progression report plus existing Monte Carlo runs for one-, three-, and six-member teams; blind-playtest the first two Gyms. |
| **P0.2 — Save/load, event-state, warp, and softlock release gate** | A save failure or inaccessible objective erases trust and progress. | Add scripted critical-path smoke tests: save before/after key flags, reload, verify player/party/items/flags, traverse every required warp, and test loss/retry paths. Add checks for reachable map exits, collision blockers, and required item access. | Players can trust the game and continue after failures. | M–L | Full map automation can be brittle if scripts or maps change frequently; tests need stable IDs and clear failures. | Run deterministic tests on every build/round and a short emulator-based hardware-compatible smoke route before release. |
| **P0.3 — Boss strategy-diversity and information gate** | A boss may accidentally require one specific Pokémon or an undisclosed type/ability interaction. | Extend the boss scenario manifest with legal counter options, available-before-boss species/moves/items, and mentor advice coverage. Simulate diverse team archetypes, not only “ideal counter” teams. Flag a boss if only one narrow composition clears the target win-rate band or if its decisive mechanic is undocumented. | Challenge feels earned through preparation and understanding, not trial-and-error or external wiki lookup. | M | More viable strategies can reduce intended encounter identity; advice can spoil some discovery. | Use existing matchup/advice/team-composition axes; add blind-playtest and in-game information-coverage checks. |
| **P0.4 — Failure and recovery burden audit** | A loss can force replay of a long route, puzzle, or trainer gauntlet. | For each boss and dungeon, record distance to last reliable heal/save point, repeatable mandatory battles, persistent flags, and resource cost after a wipe. Provide checkpoints or safe recovery where the repeat burden is excessive. | Players can retry a meaningful challenge without dreading the journey back to it. | M | Too many checkpoints can remove dungeon tension or make challenge-mode resource management trivial. | Automated event-state tests plus measured “time/content to retry” in manual playtests. |

### P1 — high-value experience improvements

| Recommendation | Problem addressed | Proposed implementation | Expected player benefit | Cost | Potential unintended consequences | Validation |
|---|---|---|---|---|---|---|
| **P1.1 — Player-facing progression and battle reference** | Players cannot tell what to prepare for, what a boss rule means, or where key Pokémon are available. | Publish a spoiler-aware guide with boss ace/cap, format rules, broad mentor hints, key encounter availability, and move/type/ability information. Keep exact teams optional behind a spoiler setting if desired. | Reduces external-wiki dependence while preserving discovery. | S–M | Too much exact information can make exploration feel solved. | Coverage audit: every mandatory boss rule and encountered custom species has an in-game information path; blind-player tests. |
| **P1.2 — Time-respecting QoL baseline** | Repetitive menus, moveslot taxes, slow text, and routine training chores consume time. | Prioritize reusable TMs or clear alternatives, accessible Move Reminder, fast text/battle speed options, useful field-move access, and an XP-distribution option compatible with the game’s balance model. | More time spent on team-building, exploration, and meaningful fights. | M | XP/speed toggles complicate balance; field-move convenience can reduce intended traversal gating. | Common-task action/frame timing; regression for toggle combinations; playtests with default and optional settings. |
| **P1.3 — Route density and navigation standard** | More tiles and trainers can create filler, backtracking, or unclear objectives. | For each route/dungeon, define its unique hook (geography, encounter set, reward, puzzle, story beat, or optional branch). Graph-check required path connectivity and manually test with a first-time player. Add signs/landmarks/hints for critical navigation. | Longer routes feel worth exploring rather than like empty travel. | M–L | Over-signposting can make exploration too linear; map density rules can force artificial content. | Record wrong turns, backtrack ratio, time-to-objective, optional discoveries, and player-rated route identity. |
| **P1.4 — Narrative continuity and dialogue QA** | Character drift, unexplained regional changes, typos, or forced transitions weaken investment. | Maintain character voice sheets, regional continuity notes, plot-foreshadowing checklist, and a proofreading pass. Ensure major party/protagonist changes are signposted and understandable. | Players understand why the expanded Hoenn is different and care about its characters. | M | Excessive exposition can slow the game; continuity rules should not prevent intentional subversion. | Human script review; first-time-player summary of major plot beats; text-length and grammar lint as supporting tools. |
| **P1.5 — Early-game roster and counter availability** | A high total Pokédex can hide a repetitive early roster or unavailable counters. | Build an encounter progression sheet mapping species, roles, typing, evolution timing, and move access to each boss. Ensure early routes offer meaningful team-building choices, not just many species with the same role. | Early bosses become strategy checks rather than roster-availability checks. | M | Too many early options can dilute starter/route identity or complicate onboarding. | Species-role diversity reports by route and boss; simulated team archetypes constrained to pre-boss availability. |

### P2 — optional polish and replayability

| Recommendation | Problem addressed | Proposed implementation | Expected player benefit | Cost | Potential unintended consequences | Validation |
|---|---|---|---|---|---|---|
| **P2.1 — Challenge presets and opt-in rules** | Different players want different levels of grinding, caps, item use, and challenge. | Offer a small number of tested presets (e.g. Story, Standard, Challenge) plus carefully scoped individual toggles. Store the chosen rules in save metadata and test combinations explicitly. | Players can choose their preferred experience without patching or external tools. | M–L | Combinatorial QA burden; some combinations may invalidate progression assumptions. | Preset regression matrix; compare player-experience metrics and win-rate distributions per preset. |
| **P2.2 — Meaningful rematches and optional endgame** | Completion can feel abrupt, while padded postgame can become repetitive. | Add rematches/raid-style bosses with distinct team plans, constraints, rewards, and optional difficulty variants. Use player-facing progression goals rather than repeating the same battles for levels. | Gives completionists replay value and competitive players a post-story target. | L | Can pull resources from finishing the main campaign; repetitive rematches become grind. | Measure unique team/mechanic coverage, rematch participation, and optional-content completion in playtests. |
| **P2.3 — Optional sandbox/debug tools** | Replays, experimentation, and testing require external cheats or repeated playthroughs. | Keep a clearly marked, disabled-by-default sandbox or debug menu with save warnings and a way to distinguish sandboxed runs. Do not depend on it for normal progression or difficulty testing. | Supports experimentation and replay without forcing it on first-time players. | M | Can corrupt progress or invalidate challenge runs; risks leaking internal/test-only features. | Test with separate save copies; verify sandbox flags, disable/enable behavior, and normal-run isolation. |

---

## 7. Integrating player-experience measurements with our existing Monte Carlo simulator

### 7.1 Preserve the existing battle-calibration system

Do **not** replace or collapse the current Monte Carlo system. Keep its existing dimensions intact:

- Player matchup strength.
- Availability and quality of mentor advice.
- Player level relative to the boss ace.
- Player preparation and team composition.

Continue to use it to answer the encounter-difficulty question and maintain the project’s established win-rate targets. Add a **separate player-experience sidecar** that consumes the same scenario manifest, build identifier, player archetype, and random seed. The sidecar should report campaign friction and battle burden without changing the battle win-rate calculation.

Recommended top-level separation:

1. `combat_balance`: win rate, win/loss distribution, battle turns, damage variance, viable team archetypes.
2. `preparation_burden`: XP deficit, estimated grind encounters, pre-boss counter availability, items/money needed, information coverage.
3. `campaign_friction`: steps/travel time, mandatory trainers, backtracking, time between meaningful encounters, healing/save access, retry distance.
4. `technical_reliability`: save/reload integrity, map graph reachability, event-state validity, collision/warp checks.

Do not combine these into one opaque “difficulty score.” A boss can have a good win rate while still being surrounded by an exhausting route or expensive retry loop. Conversely, a long route may be acceptable if it is varied, readable, and has meaningful optional discoveries.

### 7.2 Additional measurements

| Metric | Suggested definition | Why it matters | Collection method |
|---|---|---|---|
| **Expected battle duration** | Median and 90th-percentile turns/actions per encounter; optionally real elapsed time from controlled emulator runs. | Detects battles stretched by excessive HP, low damage, or redundant turns. | Existing simulator logs plus a small emulator timing harness. |
| **Retry burden** | Expected attempts to clear; probability of needing 2+ or 3+ attempts; content replayed before the next attempt. | Separates “hard but fair” from “hard and tedious.” | Simulated player adaptation plus route/recovery metadata. |
| **Resource consumption** | Expected potions, revives, status heals, PP, held-item use, and money spent per encounter/segment. | Detects bosses that require an unsustainable inventory or a money grind. | Instrument battle simulation and campaign event rewards/prices. |
| **Preparation requirement** | Count of usable counters, viable team archetypes, available pre-boss moves/items, and share of viable strategies that require optional content. | Measures whether preparation is accessible and diverse. | Pre-boss availability graph + team-composition simulations. |
| **Mandatory grinding** | XP needed to reach a target band minus XP available from mandatory progression; convert any deficit into estimated wild battles. | Detects hidden grinding before the player reaches the boss. | XP economy calculator using route trainer and encounter tables. |
| **Party-size sensitivity** | XP/viability results for one-, three-, and six-member parties, and for party-wide vs active-only experience. | Prevents balancing exclusively for one assumed team policy. | XP model and team-composition test profiles. |
| **Recovery accessibility** | Steps, rooms, warps, and mandatory fights from boss entrance to the nearest reliable heal/save point; same measurement after a loss. | Shows how much time is at risk after failure. | Map graph and event-state metadata. |
| **Time between meaningful encounters** | Steps, mandatory trainer fights, wild battles, dialogue/event count, and estimated traversal time between boss/story/quest/reward nodes. | Detects content deserts and overlong sequences. | Campaign progression graph plus observed playtest timings. |
| **Backtracking burden** | Ratio of repeated path segments to first-time path segments on the required route; include optional backtracking separately. | Distinguishes exploration from forced retracing. | Map graph simulation and player route traces. |
| **Information coverage** | Share of new species/boss mechanics for which type, ability, format rule, and relevant mentor hints are available in-game before they become decisive. | Reduces trial-and-error and external-wiki dependence. | Data audit over Dex, encounter, and mentor tables. |
| **Strategy diversity** | Number/share of team archetypes that remain viable at a given matchup/advice/level condition; identify cases where one species or move is mandatory. | Protects teambuilding freedom. | Existing Monte Carlo composition dimension, expanded with availability constraints. |
| **Technical progression integrity** | Save/reload pass rate, mandatory event/warp reachability, and absence of softlocks on critical paths. | Ensures that campaign quality is not undermined by defects. | Deterministic smoke, property-based state tests, and map graph checks. |

### 7.3 XP-deficit calculation

For each boss scenario, calculate:

`XP_deficit = max(0, XP_required_to_target_band - XP_awarded_by_mandatory_content)`

Then estimate:

`estimated_grind_encounters = XP_deficit / expected_XP_per_relevant_wild_encounter`

Run this with several party assumptions and experience policies. Use the result to identify **mandatory** grinding, not to forbid optional training. If a player can reach the boss at a reasonable level through required trainers and normal exploration, optional grinding can remain a legitimate preparation choice.

The target band should be derived from the existing difficulty calibration and playtest evidence, not chosen as a universal fixed number of levels below or above the boss ace.

### 7.4 Suggested per-scenario artifact

Keep the outputs machine-readable and reproducible. One run should emit separate records, for example:

```json
{
  "scenario_id": "gym_04",
  "build_id": "<commit-or-build-hash>",
  "seed": 123456,
  "difficulty_profile": "standard",
  "combat_balance": {
    "win_rate": 0.0,
    "median_turns": 0,
    "p90_turns": 0,
    "expected_attempts": 0,
    "items_consumed": 0
  },
  "preparation_burden": {
    "xp_deficit": 0,
    "estimated_grind_encounters": 0,
    "pre_boss_viable_archetypes": 0,
    "information_coverage": 0.0
  },
  "campaign_friction": {
    "steps_from_last_heal": 0,
    "mandatory_trainers_before_boss": 0,
    "estimated_retry_minutes": 0,
    "backtrack_ratio": 0.0,
    "meaningful_encounter_gap_steps": 0
  },
  "technical_reliability": {
    "save_reload_pass": true,
    "required_warps_reachable": true,
    "softlock_checks_pass": true
  }
}
```

The values above are schema examples, not project measurements. Use `null` or omit fields that a given harness cannot measure. Do not fill missing values with invented estimates.

### 7.5 Pipeline integration proposal

1. **Scenario manifest:** Reuse the existing boss manifest and add route linkage, expected player level band, mandatory XP sources, available species/moves/items, last heal/save location, and relevant information/mentor records.
2. **Combat run:** Keep the existing Monte Carlo engine and its four dimensions unchanged. Emit per-run turn/resource/team data where available.
3. **Experience sidecar:** Read the manifest and combat output; compute XP deficit, estimated grind, strategy diversity, battle duration, resource burden, recovery distance, and encounter gaps.
4. **Campaign/static tests:** Run map graph, save/load, warp, event progression, and in-game documentation coverage checks independently of battle outcomes.
5. **Review gate:** Produce separate pass/warn/fail outputs for combat calibration, preparation burden, campaign friction, and technical reliability. A good win rate must not hide a failed progression or save test.
6. **Evidence archive:** Store the manifest, build ID, seeds, raw outputs, summary, and reviewer notes together so the result can be re-simulated and audited by the orchestration/review workflow.

A plausible artifact layout (adapt to existing repo conventions):

```text
<existing-simulation-output>/
  <round-id>/
    <scenario-id>/
      manifest.json
      combat-runs.jsonl
      combat-summary.json
      experience-summary.json
      campaign-friction.json
      technical-checks.json
      reviewer-notes.md
```

### 7.6 Automated testing opportunities

| Test | Automated / manual | Release use |
|---|---|---|
| Boss ace vs cap consistency | Automated static data check | Hard fail |
| Mandatory XP budget by party size | Automated progression calculation | Fail or warn based on agreed tolerance |
| Pre-boss species/move/item availability | Automated data graph + simulation | Warn/fail for inaccessible counters |
| Mentor hint coverage and correctness | Automated presence check + manual content review | Fail for missing mandatory-rule explanation |
| Win rate and matchup/advice/level grid | Existing Monte Carlo | Existing calibration gate remains unchanged |
| Battle turns, resource use, retry attempts | Automated simulator metrics | Warn on outliers; compare to baseline |
| Map/warp graph connectivity | Automated map graph test | Hard fail for required unreachable content |
| Puzzle reset and event state after loss | Scripted regression + manual test | Hard fail for progression blockers |
| Save/reload across key events | Emulator smoke test | Hard fail |
| Route density/backtracking/time gap | Static route metrics + first-time playtest | Review gate, not a tile-count-only hard fail |
| Text length, speed options, grammar | Automated lint + human proofread | Warn/fail for critical readability defects |
| Custom species type/ability clarity | Data coverage audit + blind-playtest | Hard fail for mandatory hidden information |
| Difficulty-toggle combinations | Automated configuration matrix | Release gate for supported presets |

---

## 8. Unresolved research questions and required follow-up inputs

### Source documentation that needs to be supplied as files or exports

1. **Hoenn’s Last Wish full documentation workbook:** [HLW Documentation Google Sheet](https://docs.google.com/spreadsheets/d/1m-Odz6r7YLsyuA7sznMbcbzC6AvCG2SNT5GG7vP1MRg/edit?gid=1605379588). The workbook shell was visible, but its full contents and tabs did not render reliably. An XLSX/CSV export is needed to verify individual Wish Form stats, route availability, evolution, and full trainer details.
2. **Pokémon Emerald EX Master Doc:** [Master Doc Google Sheet](https://docs.google.com/spreadsheets/d/1PjqPF42jGx6NxhKohJjHr768_Cvd49kw/edit?usp=sharing). The spreadsheet did not render as a readable workbook. An XLSX/CSV export is needed to audit area-by-area encounters, Gym order, level curve, team rosters, and updated species data.
3. **Pokémon Emerald EX Level Up Learnsets:** [Level Up Learnsets Google Doc](https://docs.google.com/document/d/1fyvgYUryCfw085xRe0xaDi5sqCPIkzFAwDKNBWN6EPY/copy?usp=sharing). The document was inaccessible in the available reader. A PDF/DOCX/plain-text export is needed to audit move access and boss-counter timing.
4. **Player discussion excerpts:** The assignment did not include pasted excerpts. I located the matching PokéCommunity quit-moment thread and retrieved relevant pages/posts, but page 2 and some page content were unavailable. Supply any intended excerpts or a different target thread if the source was not this five-page discussion.

### Questions to resolve with the source owners / a hands-on playthrough

- What are the exact HLW patch version and build date used for a comparative run? Public pages use different version labels.
- How many Wish Forms and buffed species are available before each Gym, and can a first-time player discover their typings, abilities, and roles in-game?
- Are all HLW side quests optional in practice, or do some supply progression-critical XP/items? What is the actual completion-time distribution by playstyle?
- How often does the HLW Hard-mode Elite Four select Double Battle format in a real run, and is the format communicated before team selection?
- What is Emerald EX’s complete 16-Gym order, leader teams, ace levels, level caps, and mandatory XP path in v1.0.5?
- Which early Emerald EX launch complaints remain in v1.0.5, especially early roster variety and route geography? The changelog fixes several technical categories but does not answer every player report.
- Why does Emerald EX’s official listing say 479 Pokémon while the v1.0.4 third-party guide counts 485? Are forms, duplicates, or version changes responsible?
- How much of Emerald EX’s additional campaign time is spent on unique route exploration, story, optional quests, and distinct Gym mechanics versus repeat travel and ordinary trainer battles?
- What are our project’s current boss-manifest schema, output paths, thresholds, and regression harness conventions? Repository access is needed to adapt the proposed sidecar to the actual implementation rather than assume a path.
- What player archetypes should the simulation explicitly represent (e.g. blind story player, optimizer, rotating-team collector, Nuzlocke player, overleveling player)? These profiles should be chosen from the game’s intended audience and validated in playtests.

---

## 9. Source register

### Player retention discussion

- [PokéCommunity — “What ‘Quit Moment’ made you drop a large Pokemon Fangame/Hack?” (thread, started Dec 1, 2023)](https://www.pokecommunity.com/threads/what-quit-moment-made-you-drop-a-large-pokemon-fangame-hack.524956/)
- [Page 3 — additional player reports](https://www.pokecommunity.com/threads/what-quit-moment-made-you-drop-a-large-pokemon-fangame-hack.524956/page-3)
- [Page 4 — additional player reports](https://www.pokecommunity.com/threads/what-quit-moment-made-you-drop-a-large-pokemon-fangame-hack.524956/page-4)
- [Page 5 — additional player reports](https://www.pokecommunity.com/threads/what-quit-moment-made-you-drop-a-large-pokemon-fangame-hack.524956/page-5)

### Hoenn’s Last Wish

- [Official project website](https://hoennslastwish.pages.dev/)
- [Official Quality of Life page](https://hoennslastwish.pages.dev/quality-of-life)
- [Official Trainer Teams index](https://hoennslastwish.pages.dev/teams)
- [Gym Leader teams](https://hoennslastwish.pages.dev/gym-leaders)
- [Elite Four teams](https://hoennslastwish.pages.dev/elite-four)
- [Special Battles](https://hoennslastwish.pages.dev/special-battles)
- [Rival teams](https://hoennslastwish.pages.dev/rivals)
- [HackDex — Hoenn’s Last Wish](https://www.hackdex.app/hack/hoenns-last-wish)
- [PokéCommunity release thread — patch 0.9.1.6 title / complete through E4](https://www.pokecommunity.com/threads/pok%C3%A9mon-hoenns-last-wish-patch-0-9-1-6-complete-until-e4.541242/)
- [Reddit — developer feature overview v0.9.1.2, Dec 24, 2026](https://www.reddit.com/r/PokemonROMhacks/comments/1ysqt6l/pok%C3%A9mon_hoenns_last_wish_a_closer_look_at_the/)
- [HLW Documentation Google Sheet](https://docs.google.com/spreadsheets/d/1m-Odz6r7YLsyuA7sznMbcbzC6AvCG2SNT5GG7vP1MRg/edit?gid=1605379588) — not fully readable in this research environment.

### Pokémon Emerald EX

- [HackDex — Pokémon Emerald EX, current listing v1.0.5](https://www.hackdex.app/hack/pokemon-emerld-ex)
- [Reddit — creator’s release thread, July 31, 2026](https://www.reddit.com/r/PokemonROMhacks/comments/1vbx9nw/pokemon_emerald_ex_release/)
- [ROM Hack Guides — Emerald EX encounters and documented data limitations, version 1.0.4](https://romhackguides.com/hacks/emerald-ex/)
- [Emerald EX Master Doc Google Sheet](https://docs.google.com/spreadsheets/d/1PjqPF42jGx6NxhKohJjHr768_Cvd49kw/edit?usp=sharing) — not readable in this research environment.
- [Emerald EX Level Up Learnsets Google Doc](https://docs.google.com/document/d/1fyvgYUryCfw085xRe0xaDi5sqCPIkzFAwDKNBWN6EPY/copy?usp=sharing) — not readable in this research environment.

---

## Final development principle

A player should be challenged by decisions, not taxed by uncertainty. Before increasing the number of Gyms, routes, trainers, or battle turns, verify that each new segment adds a distinct choice, discovery, story beat, or reward. Preserve the player’s ability to prepare, understand the rules, recover, and choose a team they care about. Keep battle win-rate calibration and campaign-friction validation separate so that a numerically balanced boss cannot conceal a frustrating adventure around it.
