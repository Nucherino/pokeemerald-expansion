// The tailored bosses: which pair or single Pokémon each trades against which types (one row per boss, types as a
// bit per TYPE_*), and the level shifts (a row per Gym or League fight, indexed by the player's TYPE_*).
// agents/sim/gym_round.py rewrites a boss's pair types; floor.py and rival_shift.py rewrite the shifts between their
// BEGIN and END lines; showcase/showcase_data.py reads all of it.

// Tailored bosses (2026-12-12). A boss's first two Pokémon are swap-in slots: against some types they are
// replaced by a pair the boss lists after its own team in trainers.party ("Party Size" says where the team
// ends; up to four pairs follow). By convention the first pair is harder (for types that beat the boss too
// easily), the second softer (for types the boss walls) and a third or fourth what that boss still needs. Every
// type is placed by the same rule, its win rate in the T2 simulator, not by the type chart alone: check the
// lists with agents/sim/bands.py after each run, and the real teams with agents/sim/boss_teams.py. A boss's own
// first two should be its strongest Pokémon after the ace, so that a soft pair takes real pressure off.
#define T(type) (1 << TYPE_##type)
static const struct
{
    u16 trainerId;
    u16 rematchId; // a Gym Leader's rematch team after the League: its pairs face the same types
    u32 pairTypes[4]; // the types that face the 1st, 2nd, 3rd and 4th pair
    u32 levelUpTypes; // the types its whole team is a level higher against (first fight; user, Dec 17: over 90%)
    bool8 rematchPairsOnly; // the first fight sends its own first two against every type (the owner, Dec 29); the
                            // pairs it lists are then the rematch's types' and the simulator's boss_pair's
} sMonotypeBosses[] =
{
    {TRAINER_ROXANNE_1, TRAINER_ROXANNE_5, {T(FIGHTING) | T(STEEL) | T(ROCK) | T(GRASS) | T(ICE), T(FLYING) | T(NORMAL), T(WATER) | T(GROUND) | T(DRAGON)}, T(ICE) | T(STEEL) | T(POISON), .rematchPairsOnly = TRUE},
    {TRAINER_BRAWLY_1, TRAINER_BRAWLY_5, {T(FLYING) | T(FAIRY) | T(BUG) | T(STEEL) | T(GRASS) | T(WATER), T(ROCK), T(POISON) | T(FIRE)}, T(FLYING) | T(FAIRY) | T(BUG) | T(PSYCHIC)},
    {TRAINER_WATTSON_1, TRAINER_WATTSON_5, {T(GRASS) | T(DRAGON) | T(ELECTRIC) | T(POISON) | T(BUG) | T(FIGHTING), T(FLYING) | T(WATER), T(GROUND)}},
    {TRAINER_FLANNERY_1, TRAINER_FLANNERY_5, {T(WATER) | T(DRAGON) | T(FAIRY), T(STEEL) | T(ICE) | T(BUG) | T(GRASS), T(ROCK)}},
    {TRAINER_NORMAN_1, TRAINER_NORMAN_5, {T(ROCK) | T(FIGHTING) | T(STEEL), T(PSYCHIC) | T(GROUND) | T(POISON), 0}},
    {TRAINER_WINONA_1, TRAINER_WINONA_5, {T(ELECTRIC) | T(ROCK) | T(STEEL) | T(ICE), T(GHOST) | T(PSYCHIC) | T(POISON) | T(FIGHTING), T(GRASS)}, .rematchPairsOnly = TRUE},
    {TRAINER_TATE_AND_LIZA_1, TRAINER_TATE_AND_LIZA_5, {T(DARK) | T(GHOST) | T(BUG), T(FIGHTING) | T(POISON) | T(DRAGON) | T(ROCK) | T(GROUND), 0}, .rematchPairsOnly = TRUE},
    {TRAINER_JUAN_1, TRAINER_JUAN_5, {T(GRASS) | T(WATER) | T(ICE) | T(BUG) | T(FIGHTING), T(ROCK) | T(FIRE) | T(GROUND), T(FAIRY), T(DRAGON)}},
    {TRAINER_SIDNEY, TRAINER_NONE, {T(FAIRY) | T(FIGHTING) | T(DRAGON) | T(BUG) | T(ICE), T(GHOST) | T(PSYCHIC) | T(GRASS), 0}},
    {TRAINER_PHOEBE, TRAINER_NONE, {0, T(PSYCHIC) | T(FIGHTING), 0}},
    {TRAINER_GLACIA, TRAINER_NONE, {T(BUG) | T(FIGHTING) | T(STEEL) | T(WATER), T(DRAGON) | T(FLYING) | T(GRASS) | T(GROUND), 0}},
    {TRAINER_DRAKE, TRAINER_NONE, {T(FAIRY), T(BUG) | T(FIRE) | T(FLYING) | T(ELECTRIC), 0}},
    {TRAINER_MAXIE_TERRA_CAVE, TRAINER_NONE, {0}}, // the weather caves: no pairs, only sMonotypeSwaps
    {TRAINER_ARCHIE_MARINE_CAVE, TRAINER_NONE, {0}},
    {TRAINER_WALLACE, TRAINER_NONE, {T(DRAGON), T(FAIRY) | T(GROUND) | T(ROCK) | T(STEEL), T(FIRE)}}, // Fire's own pair has no Rock moves and one Water move
    // Brandon (Ground) stands last until the road has a ninth Gym: the first NUM_BADGES rows are the Gyms that have level
    // shifts. His own pairs: Water, the types he walls, Grass and Ice, and Electric (two Pokémon that are not Ground).
    {TRAINER_BRANDON_1, TRAINER_NONE, {T(WATER), T(FIRE) | T(ROCK) | T(STEEL) | T(POISON) | T(GHOST) | T(PSYCHIC), T(GRASS) | T(ICE), T(ELECTRIC)}},
};

// More swaps: a boss that would have to be five or more levels down against a type instead trades
// one or two more Pokémon of its team (`slot`) for a spare, and its level shift stays within four. The spares stand at
// the end of its list in trainers.party, after the pairs: `spare` counts from the last one (0) backwards. With
// the pair that is up to four Pokémon traded; the ace stays, but a spare may be the ace with other moves. A Gym
// Leader's swaps are the first fight's alone: the rematch lists no spares.
static const struct
{
    u16 trainerId;
    u8 slot;
    u8 spare;
    u32 types;
} sMonotypeSwaps[] =
{
    // Wattson against teams that resist or ground Electric: his last two carry fangs of other types.
    {TRAINER_WATTSON_1, 3, 1, T(GRASS) | T(DRAGON) | T(GROUND)},    // Manectric with Bite, Fire Fang and Ice Fang
    {TRAINER_WATTSON_1, 2, 0, T(GRASS) | T(DRAGON) | T(GROUND)},    // Electrike with Fire Fang
    {TRAINER_SIDNEY, 3, 0, T(PSYCHIC)},                             // Crawdaunt -> Liepard
    {TRAINER_SIDNEY, 4, 1, T(PSYCHIC)},                             // Houndoom -> Skuntank
    {TRAINER_DRAKE, 2, 1, T(BUG) | T(FIRE) | T(FIGHTING) | T(FLYING) | T(STEEL) | T(ROCK) | T(GRASS)}, // Flygon -> Dragonair
    {TRAINER_DRAKE, 5, 0, T(BUG) | T(FIRE) | T(FIGHTING) | T(FLYING) | T(STEEL) | T(ROCK) | T(GRASS)}, // Salamence without Flamethrower and Earthquake
    {TRAINER_WALLACE, 3, 1, T(NORMAL) | T(FLYING) | T(POISON) | T(BUG) | T(PSYCHIC) | T(GROUND) | T(ROCK) | T(STEEL) | T(FIRE) | T(WATER)}, // Whiscash -> Seaking
    {TRAINER_WALLACE, 5, 0, T(NORMAL) | T(FLYING) | T(POISON) | T(BUG) | T(PSYCHIC) | T(GROUND) | T(ROCK) | T(STEEL) | T(FIRE) | T(WATER)}, // Gyarados without Waterfall and Earthquake
    {TRAINER_MAXIE_TERRA_CAVE, 1, 2, T(GRASS)},                                                  // Weezing -> Koffing
    {TRAINER_MAXIE_TERRA_CAVE, 3, 1, T(GRASS) | T(ELECTRIC) | T(FIRE) | T(POISON) | T(FLYING)}, // Torkoal -> Numel
    {TRAINER_MAXIE_TERRA_CAVE, 5, 0, T(GRASS) | T(ELECTRIC) | T(FIRE) | T(POISON) | T(FLYING)}, // Camerupt without Fire, Ground and Rock Slide
    {TRAINER_ARCHIE_MARINE_CAVE, 0, 1, T(GHOST) | T(PSYCHIC) | T(FIRE) | T(FLYING) | T(GRASS) | T(DARK) | T(GROUND)}, // Mightyena -> Grimer
    {TRAINER_ARCHIE_MARINE_CAVE, 5, 0, T(GHOST) | T(PSYCHIC) | T(FIRE) | T(FLYING) | T(GRASS) | T(DARK) | T(GROUND)}, // Sharpedo without Waterfall, Crunch and Ice Fang
    {TRAINER_BRANDON_1, 4, 0, T(FIRE) | T(ROCK) | T(STEEL) | T(POISON) | T(ELECTRIC)},          // Claydol without Earthquake or Ancient Power
};
#undef T

// How some first fights are played in place of what trainers.party says (the owner, Dec 29; MonotypeApplyBossAi).
// The rematches stay. Not written into trainers.party: a trainer's genders are drawn from a checksum of its entry
// there, AI flags included (GeneratePartySeed), so the teams that were measured would change.
static const struct
{
    u16 trainerId;
    u8 ai; // MONOTYPE_SIM_AI_*
} sMonotypeBossAis[] =
{
    {TRAINER_BRAWLY_1, MONOTYPE_SIM_AI_PLAIN},
    {TRAINER_BRENDAN_ROUTE_110_MUDKIP, MONOTYPE_SIM_AI_PLAIN}, {TRAINER_BRENDAN_ROUTE_110_TREECKO, MONOTYPE_SIM_AI_PLAIN},
    {TRAINER_BRENDAN_ROUTE_110_TORCHIC, MONOTYPE_SIM_AI_PLAIN}, {TRAINER_MAY_ROUTE_110_MUDKIP, MONOTYPE_SIM_AI_PLAIN},
    {TRAINER_MAY_ROUTE_110_TREECKO, MONOTYPE_SIM_AI_PLAIN}, {TRAINER_MAY_ROUTE_110_TORCHIC, MONOTYPE_SIM_AI_PLAIN},
    {TRAINER_WALLY_VR_1, MONOTYPE_SIM_AI_SHARP},
    {TRAINER_SIDNEY, MONOTYPE_SIM_AI_SHARP},
    {TRAINER_GLACIA, MONOTYPE_SIM_AI_SHARP},
};

// The Gyms' levels against the types that won too few of their fights (every type wins 65% or more
// against every boss, read with the sim's rules of that day: the boss's party size, the mentor's TM; and no boss
// is more than four levels down: past that it trades Pokémon or moves, see sMonotypeSwaps).
// The aim is first tries won by real players, for a good / even / countered type: Gyms 1 to 3 as they
// were, Gyms 4 to 6 75 / 65 / 50%, Gyms 7 and 8 70 / 55 / 40% (docs/DESIGN.md, "Win targets"). Rows follow
// sMonotypeBosses, Roxanne to Juan; the first fight only. Written by agents/sim/floor.py.
static const s8 sGymLevelShifts[][NUMBER_OF_MON_TYPES] =
{
    // GYM SHIFTS BEGIN
    {[TYPE_DRAGON] = -1, [TYPE_FIRE] = 1, [TYPE_FLYING] = 1, [TYPE_BUG] = 1},
    {[TYPE_FIGHTING] = -1, [TYPE_POISON] = -2, [TYPE_GROUND] = -1, [TYPE_ICE] = -3, [TYPE_DARK] = -1},
    {[TYPE_FLYING] = -1, [TYPE_ROCK] = -2, [TYPE_ICE] = -3},
    {[TYPE_NORMAL] = 2, [TYPE_FIGHTING] = 1, [TYPE_FLYING] = 2, [TYPE_GROUND] = 2, [TYPE_BUG] = 2, [TYPE_GHOST] = 1, [TYPE_WATER] = -2, [TYPE_PSYCHIC] = 2, [TYPE_FAIRY] = 1, [TYPE_POISON] = -1},
    {[TYPE_FIGHTING] = 1, [TYPE_ROCK] = 1, [TYPE_GHOST] = 1, [TYPE_STEEL] = 1, [TYPE_ELECTRIC] = 1, [TYPE_PSYCHIC] = -1, [TYPE_DRAGON] = 1, [TYPE_FAIRY] = 1},
    {[TYPE_NORMAL] = 3, [TYPE_FIGHTING] = 1, [TYPE_FLYING] = 1, [TYPE_POISON] = 3, [TYPE_ROCK] = 3, [TYPE_BUG] = -1, [TYPE_GHOST] = 3, [TYPE_STEEL] = 3, [TYPE_FIRE] = 3, [TYPE_WATER] = 3, [TYPE_ELECTRIC] = 3, [TYPE_PSYCHIC] = 3, [TYPE_ICE] = 3, [TYPE_DRAGON] = 3, [TYPE_FAIRY] = 3},
    {[TYPE_FIGHTING] = -1, [TYPE_FLYING] = -1, [TYPE_POISON] = 1, [TYPE_GROUND] = -1, [TYPE_ROCK] = 2, [TYPE_BUG] = 1, [TYPE_GHOST] = 3, [TYPE_STEEL] = 3, [TYPE_FIRE] = 1, [TYPE_WATER] = 1, [TYPE_GRASS] = 1, [TYPE_PSYCHIC] = -1, [TYPE_ICE] = 1, [TYPE_DARK] = 3, [TYPE_FAIRY] = 2},
    {[TYPE_FLYING] = -3, [TYPE_DARK] = -2, [TYPE_FIGHTING] = -1, [TYPE_GROUND] = -1, [TYPE_ROCK] = -4, [TYPE_FIRE] = -2, [TYPE_STEEL] = -4, [TYPE_BUG] = -1, [TYPE_PSYCHIC] = 1, [TYPE_ICE] = -1, [TYPE_DRAGON] = -2},
    // GYM SHIFTS END
};
STATIC_ASSERT(ARRAY_COUNT(sGymLevelShifts) == NUM_BADGES, EveryGymHasLevelShifts);

// The League's levels against each type of player: the rival's rule (sRivalLevelShifts in data/rivals.h), for
// the five fights that pairs alone cannot even out, because a Mega ace decides them. Each cell is placed by that
// type's sim win rate. Written by agents/sim/rival_shift.py.
// (the first five rows were halved after that script wrote them,
// so do not run rival_shift.py on them again)
// (Maxie and Archie in the weather caves are tailored per type like the League: the last two rows)
static const u16 sLeagueTrainers[] = {TRAINER_SIDNEY, TRAINER_PHOEBE, TRAINER_GLACIA, TRAINER_DRAKE, TRAINER_WALLACE,
                                      TRAINER_MAXIE_TERRA_CAVE, TRAINER_ARCHIE_MARINE_CAVE};
static const s8 sLeagueLevelShifts[ARRAY_COUNT(sLeagueTrainers)][NUMBER_OF_MON_TYPES] =
{
    // LEAGUE SHIFTS BEGIN
    {[TYPE_BUG] = 1, [TYPE_GHOST] = 1, [TYPE_STEEL] = 1, [TYPE_FIRE] = 1, [TYPE_WATER] = 1, [TYPE_GRASS] = 1, [TYPE_NORMAL] = 1, [TYPE_FIGHTING] = 1, [TYPE_FLYING] = 1, [TYPE_POISON] = 1, [TYPE_GROUND] = 1, [TYPE_ROCK] = 1, [TYPE_ELECTRIC] = 1, [TYPE_PSYCHIC] = -4, [TYPE_ICE] = 1, [TYPE_DRAGON] = 1, [TYPE_DARK] = 1, [TYPE_FAIRY] = 1},
    {[TYPE_BUG] = 1, [TYPE_GHOST] = 1, [TYPE_STEEL] = 1, [TYPE_FIRE] = 1, [TYPE_WATER] = 1, [TYPE_GRASS] = 1, [TYPE_NORMAL] = 1, [TYPE_FIGHTING] = 1, [TYPE_FLYING] = 1, [TYPE_POISON] = 1, [TYPE_GROUND] = 1, [TYPE_ROCK] = 1, [TYPE_ELECTRIC] = 1, [TYPE_PSYCHIC] = -4, [TYPE_ICE] = 1, [TYPE_DRAGON] = 1, [TYPE_DARK] = 1, [TYPE_FAIRY] = 1},
    {[TYPE_GHOST] = 1, [TYPE_STEEL] = 2, [TYPE_FIRE] = 2, [TYPE_WATER] = 1, [TYPE_GRASS] = -1, [TYPE_NORMAL] = -2, [TYPE_FIGHTING] = 2, [TYPE_FLYING] = -4, [TYPE_ROCK] = 2, [TYPE_ELECTRIC] = 2, [TYPE_PSYCHIC] = 1, [TYPE_ICE] = 2, [TYPE_DRAGON] = -2, [TYPE_DARK] = 2, [TYPE_FAIRY] = 1, [TYPE_POISON] = -1},
    {[TYPE_BUG] = 2, [TYPE_WATER] = 1, [TYPE_GRASS] = -1, [TYPE_FIGHTING] = -3, [TYPE_POISON] = -3, [TYPE_ROCK] = 2, [TYPE_ELECTRIC] = -3, [TYPE_PSYCHIC] = -1, [TYPE_ICE] = 2, [TYPE_DRAGON] = -2, [TYPE_FAIRY] = 2, [TYPE_DARK] = -1, [TYPE_STEEL] = 2, [TYPE_FLYING] = 1},
    {[TYPE_STEEL] = 1, [TYPE_FIRE] = -1, [TYPE_WATER] = -3, [TYPE_GRASS] = 2, [TYPE_NORMAL] = -1, [TYPE_FLYING] = -1, [TYPE_POISON] = 2, [TYPE_GROUND] = -2, [TYPE_ROCK] = -2, [TYPE_ELECTRIC] = 1, [TYPE_DRAGON] = -1, [TYPE_DARK] = -1, [TYPE_FAIRY] = 1, [TYPE_PSYCHIC] = -1, [TYPE_ICE] = -4, [TYPE_FIGHTING] = -2},
    {[TYPE_NORMAL] = -2, [TYPE_FIGHTING] = -3, [TYPE_FLYING] = -1, [TYPE_POISON] = -3, [TYPE_GROUND] = -1, [TYPE_BUG] = -4, [TYPE_GHOST] = -2, [TYPE_STEEL] = -4, [TYPE_FIRE] = -3, [TYPE_GRASS] = -4, [TYPE_ELECTRIC] = -4, [TYPE_PSYCHIC] = -3, [TYPE_ICE] = -2, [TYPE_DARK] = -3, [TYPE_FAIRY] = -2},
    {[TYPE_NORMAL] = -4, [TYPE_FIGHTING] = -2, [TYPE_FLYING] = -3, [TYPE_POISON] = -4, [TYPE_GROUND] = -1, [TYPE_ROCK] = -4, [TYPE_BUG] = -3, [TYPE_GHOST] = -1, [TYPE_STEEL] = -4, [TYPE_FIRE] = -4, [TYPE_WATER] = -4, [TYPE_GRASS] = -4, [TYPE_ELECTRIC] = -4, [TYPE_PSYCHIC] = -2, [TYPE_ICE] = -4, [TYPE_DRAGON] = -2, [TYPE_DARK] = -4, [TYPE_FAIRY] = -4},
    // LEAGUE SHIFTS END
};
