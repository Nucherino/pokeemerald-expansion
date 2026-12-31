# Direction B, three ways: the brief

*Round `ideas-1`, the orchestrator, Dec 31, 2026, about 22:05 UTC. The owner chose direction B that evening and asked for different ways
to do it. Three writers each write one whole variant from this page. Nothing of the game changes.*

## What the owner said

In the owner's own words (Dec 31, 2026):

> Direction should be B, but I feel that the game would be too compact if we don't add extra places on the map for the user to
> explore when fighting the bosses after the gyms. I also feel like the bosses would be lower threat if the user already has the
> legendary, what are they threatening? Come up with some suggestions for different ways we can do the B method and pass them to me.

So two things are asked of every variant:

1. **Places.** The fights after the Gyms need places the player has not walked, with something to explore in them. B as written
   uses rooms the player mostly knows (three ruins, the emptied hideout, the storm caves, Mt. Pyre, the Cave of Origin's deep rooms).
2. **Threat.** The player holds their type's legendary before arc 2 begins (it joins at level 50 in the storm today; corrected at about 22:21 UTC by the third variant's writer: it ends the storm and then waits on the Sky Pillar at level 50, a fight the player may leave) and has just
   parted Groudon and Kyogre. What can dismissed admins still threaten, and why can the legendary not simply end it?

## What stands

Direction B as its writer handed it in: [`proposals-campaign-b.md`](proposals-campaign-b.md) with
[`campaign/annex-levels-b.md`](campaign/annex-levels-b.md) and the plan `campaign/final-plan-b.txt`. Its spine stays: Badges 1 to 8
as today, a second arc behind Juan, the dismissed admins as its villains, the guardians and the Totem state in it, the League last
and nothing required after the Champion, no new Gym, no cap, no faster experience, a new game. Read also
[`direction.md`](direction.md), [`campaign-facts.md`](campaign-facts.md) (part 3: where new content can stand; part 5: what one
new thing costs), [`answer-maps.md`](answer-maps.md) and [`answer-engineering.md`](answer-engineering.md) on B, both reviews of B
and [`qa-campaign-directions.md`](qa-campaign-directions.md).

Every variant puts right what QA found wrong in B:

- the balance team's rule points to a top ace of 95, not 90 (`proposals-balance.md`);
- Birch must ask his question (the type, or the Trainer?) in a scene before the ending answers it;
- Matt's line about a talk with Birch in Slateport needs that scene, or goes.

And every variant uses its new places for the gap B left open: B's story carries a medium-fast six that fights everything to
about 91 at the League's door, a slow six to 86 to 88. New places hold trainers. Say how far the variant's own plan carries the
six (`python3 agents/orchestrator/level_curve.py --plan FILE`, the tool's figure, not a model of your own) and what is still
missing to 100.

## The three variants

Each is one coherent game, not a list of options. The owner may still swap the places of one for the threat of another, so
write the two parts so that each can be read alone.

| | Places | Threat |
|---|---|---|
| **B1, the closed doors** | Only places that exist in the game's files and that the player cannot enter, or has no reason to enter, before the credits today: the closed islands and their ways, the unused rooms, the sea floor, the Safari's far areas, the caves behind the credits, and what else part 3 of the facts lists. No new map file beyond a door or a way in. | **What one Pokémon cannot guard.** The player keeps the legendary. The danger lies where it cannot be: six seals in six places, towns and people, the wild Pokémon of the player's own type, the guardians. Say exactly what is lost if the player is slow or loses, and show one loss that stays. |
| **B2, new ground** | Three to five new maps on squares of the region map that are empty today, built from tile sets the game has (no drawn tile), each with a look and a reason of its own: where the Holdouts went when they left. Name the squares, the ways in and what the map screen shows. | **They come for it.** The Holdouts' machine needs a legendary of the player's type. Decide what that means for the one the player holds: hunted, taken for a stretch of the arc and won back, or gone of itself to hold something shut. Say what the player fights with meanwhile, and answer the plain objection that a game should not take a Pokémon away. |
| **B3, the legendary last** | The writer's choice between places that exist and new maps, at least four that are new to the player, chosen for the story below. | **It has not joined yet.** In the storm the type's legendary parts the two and leaves. The second arc is the way to it; the Holdouts race the player there; it joins near the arc's end at the level of that stretch, not at 50. Say what changes in the storm's scenes today (`docs/STORY.md`), what the first arc loses by it, and what the 18 types meet. |

## What a variant paper holds

At most 1,500 words, in plain words, with the same headings as B's paper where they still fit. It must hold:

- **The threat in three sentences**: what the Holdouts want, what is lost if they get it, why the legendary does not end it.
- **The chapters** as a table: after what, where, what happens, the boss and its level, what is new to the player.
- **The places** as a table, one row for each place that is new to the player: its name (a map's name in backticks if it exists);
  where it is on the region map (column and row, as in `app/src/data/region_map/region_map_sections.json`; say if the square is
  empty today); its size in squares; the tile set it uses; the way in and what opens it; what the player finds there (fights with
  levels, items, a sight, a corner off the way); what it lacks today; and why a player would want to look around in it.
- **Compactness, in numbers**: how many maps are new to the player, how many of the arc's hours are spent walking and looking
  and how many fighting (your estimate, said as one), and how far apart on the map the chapters lie.
- **Levels**: the ladder of the arc and the six's arrival at each rung by the tool, with the plan file beside the paper.
- **What it costs**: new maps, doors, trainer ids, flags, layouts, anything drawn (each drawn thing is the owner's own yes and
  is named as a question), and what it adds to B's count of about 46 tickets (say that this count is of an earlier plan).
- **For all 18 types**: what differs by type and what does not.
- **What a player loses** against B as written, and the variant's biggest risk.
- **Three questions at most for the owner**, each with three options.
- **Marks for the map sketch**: a list of the variant's places for the owner's phone page, each as `label; place; column,row;
  boss or scene; new map, opened or known`.
- **Not verified**: what you did not check.

## Rules

Nothing in the repository is changed; you write only to the scratch folder you are given. No build, no emulator, no simulation,
no check that plays the game; `agents/sim/sim.py` is never imported or run. Read-only scripts may run (`level_curve.py --plan`,
`map_table.py`, `map_check.py`, grep). The web is not needed: what other hacks do is in `research/` and `sources.csv`, and a claim
about another hack names its row there. No invented number: where you estimate, say so. No ROM, patch or save of another game.
No piece of outside art is proposed for use.
