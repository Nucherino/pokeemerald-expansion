# The evidence of `ideas-1`, and how far it holds

Made by scripts on Dec 31, 2026, from the game's files and from round 4's 126 stored games. Round 4 was played before the boss changes of
Dec 29, by AI players that travel with Fly, read text at once and see no motion: what they say is a hint, not a public's opinion.

| File | What it holds | What to mind |
|---|---|---|
| `maps.csv` | one row for each of the 519 maps (`python3 agents/orchestrator/map_table.py --round r4`): size, tilesets, music, connections, doors, people, trainers, items, signs, wild lists with levels, games | `games` counts the games in which a tool call of the player ended on the map. It is a floor: a map only walked through is not recorded, so 0 does not say that nobody went there. `people` also counts boats, boxes and dolls; objects a story flag hides are counted; the wild levels are the files', before the hack's own rules in play |
| `places_r4.csv` | the same count with the order of first records and the trainers of each map | the same floor |
| `trainers.csv` | the trainers a script names: levels, class, and where they are named | The rival's and Wally's parties are placeholders here (the game builds them from `app/src/monotype/data/rivals.h`); a boss's swap pairs count as team members; the shifts by type of the player are not in it |
| `badges_r4.md` | hours, levels and trainers beaten at each Badge | play time on the game's clock, with instant text and Fly |
| `r4-*.txt` | round 4's reports sorted by team (`team_digest.py r4 --team TEAM`), each line with game, file and line | sorted by fixed words, so every count is a floor; round 4's interviews had no openers and stand under no team |
