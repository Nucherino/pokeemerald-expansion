// The rival's and Wally's fights: the rival's type by the player's TYPE_*, each fight's badges, level and team size
// (one row per fight), the level shifts (by fight, then the player's TYPE_*) and the trainers of each fight.
// agents/sim/floor.py and rival_shift.py rewrite the shifts between their BEGIN and END lines;
// showcase/showcase_data.py reads the types, fights and shifts.

// The rival and Wally have no fixed teams: theirs are built from the player's type. The rival picks the type
// that beats it, and Wally the same type, led by the Pokémon he catches in Petalburg instead of a starter.
static const u8 sRivalTypes[NUMBER_OF_MON_TYPES] =
{
    [TYPE_NORMAL] = TYPE_FIGHTING,
    [TYPE_FIGHTING] = TYPE_FAIRY,
    [TYPE_FLYING] = TYPE_ELECTRIC,
    [TYPE_POISON] = TYPE_PSYCHIC,
    [TYPE_GROUND] = TYPE_WATER,
    [TYPE_ROCK] = TYPE_STEEL,
    [TYPE_BUG] = TYPE_FLYING,
    [TYPE_GHOST] = TYPE_DARK,
    [TYPE_STEEL] = TYPE_FIRE,
    [TYPE_FIRE] = TYPE_ROCK,
    [TYPE_WATER] = TYPE_GRASS,
    [TYPE_GRASS] = TYPE_BUG,
    [TYPE_ELECTRIC] = TYPE_GROUND,
    [TYPE_PSYCHIC] = TYPE_GHOST,
    [TYPE_ICE] = TYPE_STEEL,
    [TYPE_DRAGON] = TYPE_ICE,
    [TYPE_DARK] = TYPE_FIGHTING,
    [TYPE_FAIRY] = TYPE_POISON,
};

// One fight: the team has grown to `size` from what could be caught with `badges` badges. The lead (the rival's
// starter) is 2 levels above `level` and comes out last. The same numbers for every type.
// `simLevel` stands in for a gym ace's level in the simulator, which samples players 1 to 3 levels below it.
struct TeamStage
{
    u8 badges;
    u8 level;
    u8 size;
    u8 simLevel;
    bool8 mega; // one Pokémon holds its Mega Stone, if any of them has a Mega
    // The owner, Dec 29 (BAL-034): what this one fight changes. The earlier fights' picks are made as before.
    s8 spread;  // the others this many levels nearer the lead (below 0: further under it)
    u8 fewer;   // comes without so many of its lowest Pokémon (of two alike the later one)
    bool8 bare; // its Pokémon hold nothing
};

static const struct TeamStage sRivalStages[] =
{
    {0, 5, 1, 8},   // Route 103: you have a starter at Lv5-7. The one Pokémon there is at this level itself (no lead's two on top)
    {1, 13, 2, 15}, // Rustboro (14 until real players won 56% of it; simLevel stays: they arrive the same)
    {2, 18, 3, 20}, // Route 110
    {5, 30, 4, 31, .spread = -2, .fewer = 1}, // Route 119: three fight, the others 28, the lead 32
    {6, 40, 5, 45, .spread = -1, .fewer = 1}, // Lilycove: four fight, the others 39, the lead 42 (players arrive at 48)
    {8, 64, 6, 63, .bare = TRUE}, // Ever Grande, before the League, the lead 66 (real players won 92% at 62): after the legendary spots and the rematches
};

static const struct TeamStage sWallyStages[] =
{
    {2, 19, 3, 22}, // Mauville, just before Wattson
    {8, 62, 6, 59, TRUE}, // Victory Road and his rematches there
};

// Levels the rival and Wally gain (or, below zero, give up) against each type of player, fight by fight. Like the
// gyms' swap pairs this is one rule for all 18 types: each cell is placed by that type's sim win rate, so a type
// its rival's type crushes meets a rival who is further behind. Written by agents/sim/rival_shift.py.
// Route 110 by hand since (the owner, Dec 27): lower for Normal, Fighting, Ghost and Grass, who lost it most in play.
// Against Normal the lead must stay under Lv20, a Riolu: as a Lucario it walls the type.
static const s8 sRivalLevelShifts[ARRAY_COUNT(sRivalStages)][NUMBER_OF_MON_TYPES] =
{
    // RIVAL SHIFTS BEGIN
    {[TYPE_FIGHTING] = -1, [TYPE_GHOST] = -1, [TYPE_DRAGON] = -1, [TYPE_DARK] = -1, [TYPE_STEEL] = -1, [TYPE_FIRE] = -2, [TYPE_GRASS] = -2, [TYPE_ELECTRIC] = -2, [TYPE_ICE] = -2, [TYPE_FAIRY] = -2, [TYPE_ROCK] = -2}, // the lower six lost 22 of 39 first tries at one level up or two
    {[TYPE_NORMAL] = 1, [TYPE_FIGHTING] = -2, [TYPE_FLYING] = -3, [TYPE_POISON] = -1, [TYPE_ROCK] = 2, [TYPE_STEEL] = 1, [TYPE_FIRE] = 1, [TYPE_GRASS] = -2, [TYPE_ELECTRIC] = 2, [TYPE_PSYCHIC] = -1, [TYPE_DARK] = 1, [TYPE_FAIRY] = 1},
    {[TYPE_NORMAL] = -1, [TYPE_FIGHTING] = -2, [TYPE_FLYING] = -4, [TYPE_POISON] = -3, [TYPE_GROUND] = -3, [TYPE_ROCK] = -1, [TYPE_GHOST] = -1, [TYPE_STEEL] = -3, [TYPE_FIRE] = -1, [TYPE_WATER] = -3, [TYPE_GRASS] = -3, [TYPE_PSYCHIC] = -1, [TYPE_ICE] = -1, [TYPE_DRAGON] = -3, [TYPE_DARK] = -1, [TYPE_FAIRY] = -1},
    {[TYPE_NORMAL] = 1, [TYPE_FIGHTING] = -4, [TYPE_FLYING] = -3, [TYPE_POISON] = -2, [TYPE_GROUND] = -1, [TYPE_ROCK] = 2, [TYPE_BUG] = 3, [TYPE_GHOST] = -2, [TYPE_STEEL] = 2, [TYPE_FIRE] = 1, [TYPE_WATER] = -1, [TYPE_GRASS] = -4, [TYPE_PSYCHIC] = -1, [TYPE_ICE] = 2, [TYPE_DARK] = -3, [TYPE_FAIRY] = 3, [TYPE_DRAGON] = -2},
    {[TYPE_GROUND] = 1, [TYPE_ROCK] = 1, [TYPE_BUG] = 1, [TYPE_STEEL] = 1, [TYPE_FIRE] = 1, [TYPE_WATER] = 1, [TYPE_GRASS] = -1, [TYPE_PSYCHIC] = 1, [TYPE_ICE] = 1, [TYPE_FAIRY] = 1},
    {[TYPE_NORMAL] = -3, [TYPE_FIGHTING] = -4, [TYPE_FLYING] = -4, [TYPE_ROCK] = -3, [TYPE_STEEL] = -2, [TYPE_FIRE] = -1, [TYPE_WATER] = -1, [TYPE_GRASS] = -2, [TYPE_ELECTRIC] = -2, [TYPE_PSYCHIC] = -3, [TYPE_ICE] = -3, [TYPE_DARK] = -2, [TYPE_FAIRY] = -1, [TYPE_BUG] = -2},
    // RIVAL SHIFTS END
};
static const s8 sWallyLevelShifts[ARRAY_COUNT(sWallyStages)][NUMBER_OF_MON_TYPES] =
{
    // WALLY SHIFTS BEGIN
    {[TYPE_FIGHTING] = 2, [TYPE_FLYING] = 2, [TYPE_POISON] = 2, [TYPE_GROUND] = -1, [TYPE_BUG] = 2, [TYPE_GHOST] = 2, [TYPE_FIRE] = 1, [TYPE_WATER] = 1, [TYPE_PSYCHIC] = -1, [TYPE_ICE] = 2, [TYPE_DARK] = 1, [TYPE_FAIRY] = 3},
    {[TYPE_NORMAL] = -5, [TYPE_POISON] = -3, [TYPE_ROCK] = -7, [TYPE_BUG] = 1, [TYPE_STEEL] = -7, [TYPE_WATER] = -5, [TYPE_GRASS] = -5, [TYPE_ELECTRIC] = -6, [TYPE_PSYCHIC] = -5, [TYPE_DRAGON] = 1, [TYPE_DARK] = -5, [TYPE_ICE] = -1},
    // WALLY SHIFTS END
};

#define RIVAL(place) {TRAINER_BRENDAN_##place##_MUDKIP, TRAINER_BRENDAN_##place##_TREECKO, TRAINER_BRENDAN_##place##_TORCHIC, \
                      TRAINER_MAY_##place##_MUDKIP, TRAINER_MAY_##place##_TREECKO, TRAINER_MAY_##place##_TORCHIC}
static const u16 sRivalTrainers[ARRAY_COUNT(sRivalStages)][6] =
{
    RIVAL(ROUTE_103), RIVAL(RUSTBORO), RIVAL(ROUTE_110), RIVAL(ROUTE_119), RIVAL(LILYCOVE),
    {TRAINER_BRENDAN_EVER_GRANDE, TRAINER_MAY_EVER_GRANDE},
};
static const u16 sWallyTrainers[ARRAY_COUNT(sWallyStages)][6] =
{
    {TRAINER_WALLY_MAUVILLE},
    {TRAINER_WALLY_VR_1, TRAINER_WALLY_VR_2, TRAINER_WALLY_VR_3, TRAINER_WALLY_VR_4, TRAINER_WALLY_VR_5},
};
#undef RIVAL
