// Monotype tests, the balance simulator's player teams.
#include "monotype_test.h"

// The sim's rules: the Gym TM of a team that lost once, guardians and legendaries in the League.
TEST("Monotype sim: the mentor's Gym TM is taught, and a League team has its guardians or legendaries")
{
    for (enum Type type = TYPE_NONE + 1; type < NUMBER_OF_MON_TYPES; type++)
    {
        u32 gym = type % NUM_BADGES, move, special = 0;

        if (!IsValidMonotype(type))
            continue;
        MonotypeBuildTeam(gParties[B_TRAINER_PLAYER], type, gym, 15 + gym * 5, 4, type % MONOTYPE_SIM_STYLES, FALSE, type);
        move = MonotypeSim_TeachGymTm(type, gym);
        for (u32 i = 0; i < 4; i++)
        {
            struct Pokemon *mon = &gParties[B_TRAINER_PLAYER][i];

            if (GetMonData(mon, MON_DATA_SPECIES) == SPECIES_NONE)
                continue; // an early pool can be short of four
            if (CanLearnTeachableMove(GetMonData(mon, MON_DATA_SPECIES), move))
                EXPECT(MonKnowsMove(mon, move));
            EXPECT_NE(GetMonData(mon, MON_DATA_MOVE1), MOVE_NONE);
        }

        MonotypeBuildPlayerTeam(gParties[B_TRAINER_PLAYER], type, NUM_BADGES, 62, 5, type % MONOTYPE_SIM_STYLES, FALSE, type, FALSE, 2, NULL);
        for (u32 i = 1; i < 5; i++)
        {
            enum Species species = GetMonData(&gParties[B_TRAINER_PLAYER][i], MON_DATA_SPECIES);
            bool32 found = species == gMonotypeLegendaries[type];

            for (u32 spot = 0; spot < MONOTYPE_SPOTS; spot++)
                found |= species == GetMonotypeSpotLegendary(type, spot);
            for (u32 stage = 0; stage < MONOTYPE_TRIALS; stage++)
                found |= species == GetMonotypeTrialInfo(type, stage, 1);
            special += found;
        }
        EXPECT_GE(special, 2);
    }
}

// Is `species` the Pokémon `from`, or something it evolves into?
static bool32 IsGrownFrom(enum Species species, enum Species from, u32 depth)
{
    const struct Evolution *evolutions = GetSpeciesEvolutions(from);

    if (species == from)
        return TRUE;
    for (u32 i = 0; depth < 3 && evolutions != NULL && evolutions[i].method != EVOLUTIONS_END; i++)
    {
        if (IsGrownFrom(species, evolutions[i].targetSpecies, depth + 1))
            return TRUE;
    }
    return FALSE;
}

// The sim's first try at a Gym: the Pokémon the mentor advises, each with its advised TM, and no Gym TM (BAL-023).
TEST("Monotype sim: at a Gym the team holds the advised Pokémon with their TMs, and the Gym TM only after a loss")
{
    static const struct { u16 type, gym, level; } sCases[] =
    {
        {TYPE_FIRE, 0, 13}, {TYPE_WATER, 0, 13}, {TYPE_FIRE, 2, 24}, {TYPE_WATER, 2, 24},
        {TYPE_POISON, 0, 13}, {TYPE_POISON, 4, 32}, {TYPE_FAIRY, 0, 13}, {TYPE_DRAGON, 7, 53},
    };
    struct MonotypeSim sim = {0};
    const struct MonotypeGymAdvice *advice;
    u16 moves[PARTY_SIZE][MAX_MON_MOVES];
    u32 c = 0, seed = 0, extra = 0;
    enum Move gymTm;

    for (u32 i = 0; i < ARRAY_COUNT(sCases); i++)
    {
        for (u32 j = 0; j < 2; j++) // with and without the trial guardians (bit 8 of the seed)
            PARAMETRIZE { c = i; seed = 12345 + j * 256; }
    }
    sim.type = sCases[c].type;
    sim.badges = sCases[c].gym;
    sim.partySize = sCases[c].gym == 0 ? 3 : sCases[c].gym == 2 ? 4 : 6;
    sim.style = MONOTYPE_SIM_STYLE_STAB;
    sim.seed = seed;
    VarSet(VAR_MONOTYPE, sim.type);
    advice = GetMonotypeGymAdvice(sim.type, sim.badges);

    sim.mentor = MONOTYPE_SIM_ADVISED;
    MonotypeSim_BuildTeam(&sim, sCases[c].level, TRAINER_CLASS_LEADER);
    EXPECT_EQ(CalculatePlayerPartyCount(), sim.partySize);
    for (u32 i = 0; i < MONOTYPE_ADVICE_PICKS && advice[i].species != SPECIES_NONE; i++)
    {
        u32 found = 0;

        for (u32 k = 0; k < sim.partySize; k++)
        {
            struct Pokemon *mon = &gParties[B_TRAINER_PLAYER][k];

            if (IsGrownFrom(GetMonData(mon, MON_DATA_SPECIES), advice[i].species, 0))
                found += MonKnowsMove(mon, GetItemTMHMMoveId(advice[i].tm)) ? 1 : 10;
        }
        EXPECT_EQ(found, 1); // one of it, and it knows the move
    }

    // Ignored advice: the team as it is sampled, with no TM taught by the sim.
    sim.mentor = 0;
    MonotypeSim_BuildTeam(&sim, sCases[c].level, TRAINER_CLASS_LEADER);
    for (u32 k = 0; k < PARTY_SIZE; k++)
    {
        for (u32 j = 0; j < MAX_MON_MOVES; j++)
            moves[k][j] = GetMonData(&gParties[B_TRAINER_PLAYER][k], MON_DATA_MOVE1 + j);
    }
    MonotypeBuildTeam(gParties[B_TRAINER_PLAYER], sim.type, sim.badges, sCases[c].level, sim.partySize, sim.style, FALSE, seed);
    for (u32 k = 0; k < PARTY_SIZE; k++)
    {
        for (u32 j = 0; j < MAX_MON_MOVES; j++)
            EXPECT_EQ(GetMonData(&gParties[B_TRAINER_PLAYER][k], MON_DATA_MOVE1 + j), moves[k][j]);
    }

    // Any other boss: the mentor has said nothing, so the flags change nothing.
    sim.mentor = MONOTYPE_SIM_ADVISED | MONOTYPE_SIM_GYM_TM;
    MonotypeSim_BuildTeam(&sim, sCases[c].level, TRAINER_CLASS_RIVAL);
    for (u32 k = 0; k < PARTY_SIZE; k++)
    {
        for (u32 j = 0; j < MAX_MON_MOVES; j++)
            EXPECT_EQ(GetMonData(&gParties[B_TRAINER_PLAYER][k], MON_DATA_MOVE1 + j), moves[k][j]);
    }

    // After a loss the Gym TM comes on top, and the advised TMs stay.
    sim.mentor = MONOTYPE_SIM_ADVISED;
    MonotypeSim_BuildTeam(&sim, sCases[c].level, TRAINER_CLASS_LEADER);
    gymTm = GetItemTMHMMoveId(GetMonotypeGymTm(sim.type, sim.badges)); // picked by what this team knows, as the sim does
    sim.mentor = MONOTYPE_SIM_ADVISED | MONOTYPE_SIM_GYM_TM;
    MonotypeSim_BuildTeam(&sim, sCases[c].level, TRAINER_CLASS_LEADER);
    for (u32 k = 0; k < sim.partySize; k++)
    {
        struct Pokemon *mon = &gParties[B_TRAINER_PLAYER][k];
        if (CanLearnTeachableMove(GetMonData(mon, MON_DATA_SPECIES), gymTm))
            EXPECT(MonKnowsMove(mon, gymTm));
        for (u32 i = 0; i < MONOTYPE_ADVICE_PICKS && advice[i].species != SPECIES_NONE; i++)
        {
            if (IsGrownFrom(GetMonData(mon, MON_DATA_SPECIES), advice[i].species, 0))
                extra += !MonKnowsMove(mon, GetItemTMHMMoveId(advice[i].tm));
        }
    }
    EXPECT_EQ(extra, 0);
    VarSet(VAR_MONOTYPE, TYPE_NONE);
}

TEST("Monotype sim: every type's advised Pokémon fit its team at every Gym and learn their TMs")
{
    static const u8 sLevels[NUM_BADGES] = {12, 17, 24, 30, 32, 40, 48, 53}, sSizes[NUM_BADGES] = {3, 4, 4, 5, 6, 6, 6, 6};
    u32 gym = 0, type;

    for (u32 i = 0; i < NUM_BADGES; i++)
        PARAMETRIZE { gym = i; }
    for (type = 0; type < NUMBER_OF_MON_TYPES; type++)
    {
        const struct MonotypeGymAdvice *advice;

        if (GetMonotypeMentorName(type) == NULL)
            continue;
        VarSet(VAR_MONOTYPE, type);
        advice = GetMonotypeGymAdvice(type, gym);
        // bit 8 of the seed: the trial guardians are taken, and must not push an advised one out
        MonotypeBuildPlayerTeam(gParties[B_TRAINER_PLAYER], type, gym, sLevels[gym], sSizes[gym], type % MONOTYPE_SIM_STYLES, FALSE, type + 256, FALSE, 0, advice);
        for (u32 i = 0; i < MONOTYPE_ADVICE_PICKS && advice[i].species != SPECIES_NONE; i++)
        {
            u32 found = 0;

            for (u32 k = 0; k < sSizes[gym]; k++)
            {
                struct Pokemon *mon = &gParties[B_TRAINER_PLAYER][k];

                found += IsGrownFrom(GetMonData(mon, MON_DATA_SPECIES), advice[i].species, 0) && MonKnowsMove(mon, GetItemTMHMMoveId(advice[i].tm));
            }
            EXPECT_EQ(found, 1);
        }
    }
    VarSet(VAR_MONOTYPE, TYPE_NONE);
}

// T2: the balance simulator's random teams must be ones a player could really have.
TEST("Monotype sim: every team is on-type, has no repeats, and every Pokémon has an attack")
{
    for (enum Type type = TYPE_NONE + 1; type < NUMBER_OF_MON_TYPES; type++)
    {
        if (!IsValidMonotype(type))
            continue;
        for (u32 badges = type % 4; badges <= NUM_BADGES; badges += 4) // a sample: each build takes a while
        {
            u32 level = 12 + badges * 5;
            u32 seed = type * 100 + badges;
            u32 count = MonotypeBuildTeam(gParties[B_TRAINER_PLAYER], type, badges, level, PARTY_SIZE, (type + badges) % MONOTYPE_SIM_STYLES, type % 2, seed);

            EXPECT_GE(count, 3); // the starter and both early mons at least
            for (u32 i = 0; i < count; i++)
            {
                struct Pokemon *mon = &gParties[B_TRAINER_PLAYER][i];
                enum Species species = GetMonData(mon, MON_DATA_SPECIES);
                bool32 attacks = FALSE;

                EXPECT(HasType(species, type));
                EXPECT_GE(GetMonData(mon, MON_DATA_LEVEL), level);
                for (u32 j = 0; j < i; j++)
                    EXPECT_NE(species, GetMonData(&gParties[B_TRAINER_PLAYER][j], MON_DATA_SPECIES));
                for (u32 j = 0; j < MAX_MON_MOVES; j++)
                {
                    enum Move move = GetMonData(mon, MON_DATA_MOVE1 + j);
                    if (move != MOVE_NONE && GetMoveCategory(move) != DAMAGE_CATEGORY_STATUS)
                        attacks = TRUE;
                }
                EXPECT(attacks);
                EXPECT_EQ(GetMonData(mon, MON_DATA_HELD_ITEM) != ITEM_NONE, type % 2);
            }
            if (type != TYPE_FIRE)
                continue;
            // The same request builds the same team.
            enum Species first = GetMonData(&gParties[B_TRAINER_PLAYER][count - 1], MON_DATA_SPECIES);
            MonotypeBuildTeam(gParties[B_TRAINER_PLAYER], type, badges, level, PARTY_SIZE, (type + badges) % MONOTYPE_SIM_STYLES, type % 2, seed);
            EXPECT_EQ(first, GetMonData(&gParties[B_TRAINER_PLAYER][count - 1], MON_DATA_SPECIES));
        }
    }
}

// BAL-024: the simulated player's team has the shape of a real one, place by place.
TEST("Monotype sim: each place of the player's team gets its Pokémon, level, effort values, friendship and item")
{
    static const struct MonotypeSimSlot sSlots[PARTY_SIZE] =
    {
        {MONOTYPE_SIM_SLOT_CATCH, -4, 60, 201, 0, 0, ITEM_NONE, 100},
        {MONOTYPE_SIM_SLOT_STARTER, 5, 85, 255, 1, 0, MONOTYPE_SIM_TYPE_ITEM, 50},
        {MONOTYPE_SIM_SLOT_GUARDIAN + 1, 1, 40, 180, 0, 0, MONOTYPE_SIM_MEGA_STONE, 100},
        {MONOTYPE_SIM_SLOT_LEGENDARY, 0, 20, 90, 0, 0, ITEM_LEFTOVERS, 0},
        {MONOTYPE_SIM_SLOT_GUARDIAN + 2, 0, 41, 220, 2, 0, ITEM_NONE, 100},
        {MONOTYPE_SIM_SLOT_LEGENDARY, -2, 10, 70, 0, 0, ITEM_NONE, 1},
    };
    struct Pokemon *party = gParties[B_TRAINER_PLAYER];
    struct MonotypeSim sim;
    u32 type = TYPE_FIRE;

    PARAMETRIZE { type = TYPE_FIRE; }
    PARAMETRIZE { type = TYPE_WATER; }
    PARAMETRIZE { type = TYPE_GHOST; }
    ShapedSim(&sim, type, NUM_BADGES, 0, 99);
    memcpy(sim.slots, sSlots, sizeof(sSlots));
    EXPECT_EQ(MonotypeBuildShapedTeam(party, &sim, 60, NULL), PARTY_SIZE);
    for (u32 i = 0; i < PARTY_SIZE; i++)
    {
        EXPECT_EQ(GetMonData(&party[i], MON_DATA_LEVEL), 60 + sSlots[i].level);
        EXPECT_EQ(GetMonData(&party[i], MON_DATA_FRIENDSHIP), sSlots[i].friendship);
        for (u32 stat = 0; stat < NUM_STATS; stat++)
            EXPECT_EQ(GetMonData(&party[i], MON_DATA_HP_EV + stat), sSlots[i].effort);
    }
    EXPECT_EQ(GetMonData(&party[0], MON_DATA_HP), GetMonData(&party[0], MON_DATA_MAX_HP));
    EXPECT_EQ(GetMonData(&party[1], MON_DATA_HP), GetMonData(&party[1], MON_DATA_MAX_HP) / 2);
    EXPECT_EQ(GetMonData(&party[3], MON_DATA_HP), 0);
    EXPECT_GT(GetMonData(&party[5], MON_DATA_HP), 0);
    EXPECT(IsGrownFrom(GetMonData(&party[1], MON_DATA_SPECIES), gMonotypeStarters[type][0], 0)
        || IsGrownFrom(GetMonData(&party[1], MON_DATA_SPECIES), gMonotypeStarters[type][1], 0)
        || IsGrownFrom(GetMonData(&party[1], MON_DATA_SPECIES), gMonotypeStarters[type][2], 0));
    EXPECT_NE(GetMonData(&party[1], MON_DATA_HELD_ITEM), ITEM_NONE);
    EXPECT_EQ(GetMonData(&party[2], MON_DATA_SPECIES), GetMonotypeTrialInfo(type, 1, 1));
    EXPECT_EQ(GetMonData(&party[2], MON_DATA_HELD_ITEM), GetMonotypeTrialInfo(type, 1, 2));
    EXPECT_EQ(GetMonData(&party[3], MON_DATA_HELD_ITEM), ITEM_LEFTOVERS);
    EXPECT_NE(GetMonData(&party[3], MON_DATA_SPECIES), GetMonData(&party[5], MON_DATA_SPECIES));
    EXPECT_EQ(GetMonData(&party[4], MON_DATA_SPECIES), GetMonotypeTrialInfo(type, 2, 1));
    VarSet(VAR_MONOTYPE, TYPE_NONE);
}

// Its moves are those a player keeps while a Pokémon grows up, not the best it could know.
TEST("Monotype sim: the player's Pokémon know moves of their level, and evolve by item only when it was used")
{
    struct Pokemon *party = gParties[B_TRAINER_PLAYER];
    struct MonotypeSim sim;
    u32 evolved = 0, tms;

    PARAMETRIZE { tms = 0; }
    PARAMETRIZE { tms = 1; }
    for (u32 seed = 0; seed < 12; seed++) // Brawly's time, Fire: Vulpix and Growlithe evolve by a stone
    {
        u32 count;

        ShapedSim(&sim, TYPE_FIRE, 1, 5, seed);
        for (u32 i = 0; i < 5; i++)
            sim.slots[i].tms = tms;
        sim.itemPercent = seed < 6 ? 0 : 100;
        count = MonotypeBuildShapedTeam(party, &sim, 16, NULL);
        for (u32 i = 0; i < count; i++)
        {
            enum Species species = GetMonData(&party[i], MON_DATA_SPECIES);
            u32 foreign = 0;

            for (u32 j = 0; j < MAX_MON_MOVES; j++)
            {
                enum Move move = GetMonData(&party[i], MON_DATA_MOVE1 + j);
                bool32 own = move == MOVE_NONE;

                for (enum Species form = species; form != SPECIES_NONE; form = GetSpeciesPreEvolution(form))
                {
                    const struct LevelUpMove *learnset = GetSpeciesLevelUpLearnset(form);

                    for (u32 k = 0; learnset[k].move != LEVEL_UP_MOVE_END; k++)
                        own |= learnset[k].move == move && learnset[k].level <= 16;
                }
                foreign += !own;
            }
            EXPECT_LE(foreign, tms);
            if (species == SPECIES_NINETALES || species == SPECIES_ARCANINE)
            {
                EXPECT_GE(seed, 6);
                evolved++;
            }
        }
    }
    EXPECT_GT(evolved, 0);
    VarSet(VAR_MONOTYPE, TYPE_NONE);
}

TEST("Monotype sim: every shaped team is on-type, full, and has attacks")
{
    struct MonotypeSim sim;

    for (enum Type type = TYPE_NONE + 1; type < NUMBER_OF_MON_TYPES; type++)
    {
        if (!IsValidMonotype(type))
            continue;
        for (u32 badges = type % 4; badges <= NUM_BADGES; badges += 4) // a sample: each build takes a while
        {
            u32 level = 12 + badges * 5, count, attackers = 0;

            ShapedSim(&sim, type, badges, PARTY_SIZE, type * 100 + badges);
            count = MonotypeBuildShapedTeam(gParties[B_TRAINER_PLAYER], &sim, level, NULL);
            EXPECT_EQ(count, PARTY_SIZE);
            for (u32 i = 0; i < count; i++)
            {
                struct Pokemon *mon = &gParties[B_TRAINER_PLAYER][i];
                bool32 attacks = FALSE;

                EXPECT(HasType(GetMonData(mon, MON_DATA_SPECIES), type));
                EXPECT_EQ(GetMonData(mon, MON_DATA_LEVEL), level);
                for (u32 j = 0; j < MAX_MON_MOVES; j++)
                {
                    enum Move move = GetMonData(mon, MON_DATA_MOVE1 + j);
                    if (move != MOVE_NONE && GetMoveCategory(move) != DAMAGE_CATEGORY_STATUS)
                        attacks = TRUE;
                }
                attackers += attacks;
            }
            EXPECT_GE(attackers, count - 1); // a cocoon caught as one has none
            if (type != TYPE_FIRE)
                continue;
            // The same request builds the same team.
            enum Species last = GetMonData(&gParties[B_TRAINER_PLAYER][count - 1], MON_DATA_SPECIES);
            MonotypeBuildShapedTeam(gParties[B_TRAINER_PLAYER], &sim, level, NULL);
            EXPECT_EQ(last, GetMonData(&gParties[B_TRAINER_PLAYER][count - 1], MON_DATA_SPECIES));
        }
    }
    VarSet(VAR_MONOTYPE, TYPE_NONE);
}

// The three ways a shaped team takes the mentor's advice differ in nothing else.
TEST("Monotype sim: a shaped team holds all the advised Pokémon with their TMs, as many as were played, or none")
{
    static const u8 sLevels[NUM_BADGES] = {12, 17, 24, 30, 32, 40, 48, 53}, sSizes[NUM_BADGES] = {1, 4, 4, 5, 6, 6, 6, 6};
    struct Pokemon *party = gParties[B_TRAINER_PLAYER];
    struct MonotypeSim sim;
    u32 gym = 0;

    for (u32 i = 0; i < NUM_BADGES; i++)
        PARAMETRIZE { gym = i; }
    for (u32 type = 0; type < NUMBER_OF_MON_TYPES; type++)
    {
        const struct MonotypeGymAdvice *advice;
        u32 count, held;

        if (GetMonotypeMentorName(type) == NULL)
            continue;
        ShapedSim(&sim, type, gym, sSizes[gym], type + 256);
        advice = GetMonotypeGymAdvice(type, gym);

        sim.mentor = MONOTYPE_SIM_ADVISED;
        count = MonotypeBuildShapedTeam(party, &sim, sLevels[gym], advice); // (a team of one grows for them)
        for (u32 i = 0; i < MONOTYPE_ADVICE_PICKS && advice[i].species != SPECIES_NONE; i++)
        {
            u32 found = 0;

            for (u32 k = 0; k < count; k++)
                found += IsGrownFrom(GetMonData(&party[k], MON_DATA_SPECIES), advice[i].species, 0) && MonKnowsMove(&party[k], GetItemTMHMMoveId(advice[i].tm));
            EXPECT_EQ(found, 1);
        }

        if (gym < 4)
            continue; // a type may have nothing but the mentor's Pokémon to catch so early
        for (u32 played = 0; played < 2; played++)
        {
            sim.mentor = played ? MONOTYPE_SIM_AS_PLAYED : 0;
            sim.slots[2].advised = played;
            EXPECT_EQ(MonotypeBuildShapedTeam(party, &sim, sLevels[gym], advice), PARTY_SIZE);
            held = 0;
            for (u32 k = 0; k < PARTY_SIZE; k++)
            {
                for (u32 i = 0; i < MONOTYPE_ADVICE_PICKS && advice[i].species != SPECIES_NONE; i++)
                {
                    if (IsGrownFrom(GetMonData(&party[k], MON_DATA_SPECIES), advice[i].species, 0))
                    {
                        held++;
                        break;
                    }
                }
            }
            EXPECT_EQ(held, played);
        }
    }
    VarSet(VAR_MONOTYPE, TYPE_NONE);
}

// A shape whose places are at these levels from the team's, the starter first; `down`: this one has no HP left.
static void ShapedLevels(struct MonotypeSim *sim, u32 type, u32 badges, u32 seed, const s8 *levels, u32 size, u32 down)
{
    ShapedSim(sim, type, badges, size, seed);
    sim->controlled = TRUE;
    for (u32 i = 0; i < size; i++)
    {
        sim->slots[i].level = levels[i];
        sim->slots[i].hp = i == down ? 0 : 100;
    }
}

// BAL-026: the median level of those that can fight is the one asked for, and the spread of the real team stays.
TEST("Monotype sim: a controlled team's median level is the one asked for, and it keeps its spread")
{
    static const struct { s8 levels[PARTY_SIZE]; u8 size, down; u8 expected[PARTY_SIZE]; } sCases[] =
    {
        {{4, -1, 0, -3, -2}, 5, PARTY_SIZE, {35, 30, 31, 28, 29}},        // the third of five
        {{5, 1, -1, -6}, 4, PARTY_SIZE, {35, 31, 29, 24}},                // between two: 1 and -1
        {{5, 2, -1, -6}, 4, PARTY_SIZE, {34, 31, 29, 23}},                // 2 and -1 have no whole level between them: -1 comes up one
        {{5, 1, 0, -8}, 4, 3, {34, 30, 29, 21}},                          // who cannot fight does not count
        {{7}, 1, PARTY_SIZE, {30}},
    };
    struct Pokemon *party = gParties[B_TRAINER_PLAYER];
    struct MonotypeSim sim;
    u32 c = 0, target = 0;

    for (u32 i = 0; i < ARRAY_COUNT(sCases); i++)
        PARAMETRIZE { c = i; target = 30; }
    for (u32 i = 0; i < ARRAY_COUNT(sCases); i++)
        PARAMETRIZE { c = i; target = 41; }
    ShapedLevels(&sim, TYPE_FIRE, 4, 77, sCases[c].levels, sCases[c].size, sCases[c].down);
    EXPECT_EQ(MonotypeBuildShapedTeam(party, &sim, target, NULL), sCases[c].size);
    for (u32 i = 0; i < sCases[c].size; i++)
        EXPECT_EQ(GetMonData(&party[i], MON_DATA_LEVEL), sCases[c].expected[i] + target - 30);
    VarSet(VAR_MONOTYPE, TYPE_NONE);
}

TEST("Monotype sim: a controlled team evolves by its new level, and a starter is never below the level it is given at")
{
    static const s8 sLevels[] = {0};
    struct Pokemon *party = gParties[B_TRAINER_PLAYER];
    struct MonotypeSim sim;
    enum Species low, high;

    ShapedLevels(&sim, TYPE_FIRE, 4, 77, sLevels, 1, PARTY_SIZE);
    MonotypeBuildShapedTeam(party, &sim, 10, NULL);
    low = GetMonData(&party[0], MON_DATA_SPECIES);
    MonotypeBuildShapedTeam(party, &sim, 40, NULL);
    high = GetMonData(&party[0], MON_DATA_SPECIES);
    EXPECT_NE(low, high);
    EXPECT(IsGrownFrom(high, low, 0));
    MonotypeBuildShapedTeam(party, &sim, 3, NULL);
    EXPECT_EQ(GetMonData(&party[0], MON_DATA_LEVEL), 5);
    VarSet(VAR_MONOTYPE, TYPE_NONE);
}

// The three partial ways. The rest of the team is the one without advice, wherever an advised Pokémon has not taken its place.
TEST("Monotype sim: partial advice is the Pokémon alone, the TMs alone, or one Pokémon with its TM")
{
    static const u8 sLevels[NUM_BADGES] = {12, 17, 24, 30, 32, 40, 48, 53};
    struct Pokemon *party = gParties[B_TRAINER_PLAYER];
    struct MonotypeSim sim;
    u32 gym = 4;
    u32 taughtTeams = 0, bare = 0, full = 0;

    for (u32 i = 4; i < NUM_BADGES; i++) // (before it a type may have nothing but the mentor's Pokémon to catch)
        PARAMETRIZE { gym = i; }
    for (u32 type = 0; type < NUMBER_OF_MON_TYPES; type++)
    {
        const struct MonotypeGymAdvice *advice;
        u16 plain[PARTY_SIZE], plainMoves[PARTY_SIZE][MAX_MON_MOVES];
        u32 picks = 0, held = 0, same = 0, able = 0, added = 0;
        u8 mons, tms, plainTms;

        if (GetMonotypeMentorName(type) == NULL)
            continue;
        ShapedSim(&sim, type, gym, PARTY_SIZE, type + 256);
        sim.controlled = TRUE;
        advice = GetMonotypeGymAdvice(type, gym);
        while (picks < MONOTYPE_ADVICE_PICKS && advice[picks].species != SPECIES_NONE)
            picks++;

        MonotypeBuildShapedTeam(party, &sim, sLevels[gym], advice);
        MonotypeCountAdvice(party, advice, &mons, &plainTms);
        EXPECT_EQ(mons, 0);
        for (u32 i = 0; i < PARTY_SIZE; i++)
        {
            plain[i] = GetMonData(&party[i], MON_DATA_SPECIES);
            for (u32 j = 0; j < MAX_MON_MOVES; j++)
                plainMoves[i][j] = GetMonData(&party[i], MON_DATA_MOVE1 + j);
        }

        sim.mentor = MONOTYPE_SIM_ADVICE_MONS;
        MonotypeBuildShapedTeam(party, &sim, sLevels[gym], advice);
        MonotypeCountAdvice(party, advice, &mons, &tms);
        EXPECT_EQ(mons, picks);
        bare += tms; // (some learn that move by level)
        sim.mentor = MONOTYPE_SIM_ADVISED;
        MonotypeBuildShapedTeam(party, &sim, sLevels[gym], advice);
        MonotypeCountAdvice(party, advice, &mons, &tms);
        EXPECT_EQ(mons, picks);
        EXPECT_GE(tms, picks);
        full += tms;

        sim.mentor = MONOTYPE_SIM_ADVICE_TMS;
        MonotypeBuildShapedTeam(party, &sim, sLevels[gym], advice);
        MonotypeCountAdvice(party, advice, &mons, &tms);
        EXPECT_EQ(mons, 0);
        for (u32 i = 0; i < PARTY_SIZE; i++)
        {
            EXPECT_EQ(GetMonData(&party[i], MON_DATA_SPECIES), plain[i]); // the player's own team
            for (u32 j = 0; j < picks; j++)
            {
                enum Move move = GetItemTMHMMoveId(advice[j].tm);
                bool32 knew = FALSE;

                for (u32 k = 0; k < MAX_MON_MOVES; k++)
                    knew |= plainMoves[i][k] == move;
                able += !knew && CanLearnTeachableMove(plain[i], move);
                if (MonKnowsMove(&party[i], move) && !knew)
                {
                    added++;
                    EXPECT(CanLearnTeachableMove(plain[i], move));
                    break;
                }
            }
        }
        EXPECT_LE(added, picks);
        if (able != 0 && plainTms == 0)
        {
            EXPECT_GE(tms, 1);
            taughtTeams++;
        }

        sim.mentor = MONOTYPE_SIM_ADVICE_ONE;
        MonotypeBuildShapedTeam(party, &sim, sLevels[gym], advice);
        for (u32 i = 0; i < PARTY_SIZE; i++)
        {
            same += GetMonData(&party[i], MON_DATA_SPECIES) == plain[i];
            for (u32 j = 0; j < picks; j++)
            {
                if (IsGrownFrom(GetMonData(&party[i], MON_DATA_SPECIES), advice[j].species, 0))
                {
                    held += MonKnowsMove(&party[i], GetItemTMHMMoveId(advice[j].tm)) ? 1 : 10;
                    break;
                }
            }
        }
        EXPECT_EQ(held, 1);
        EXPECT_GE(same, PARTY_SIZE - 1);
    }
    EXPECT_GT(taughtTeams, 0);
    EXPECT_LT(bare * 3, full);
    VarSet(VAR_MONOTYPE, TYPE_NONE);
}

// Away from the Gyms a controlled team carries the advice of the last one; the usual mode has none there.
TEST("Monotype sim: the rival meets a team with the last Gym's advice when it is controlled, and only then")
{
    struct MonotypeSim sim;
    const struct MonotypeGymAdvice *advice;
    u32 type, trainerClass;
    u8 mons, tms;

    PARAMETRIZE { type = TYPE_FIRE; trainerClass = TRAINER_CLASS_RIVAL; }
    PARAMETRIZE { type = TYPE_WATER; trainerClass = TRAINER_CLASS_CHAMPION; }
    PARAMETRIZE { type = TYPE_GHOST; trainerClass = TRAINER_CLASS_ELITE_FOUR; }
    ShapedSim(&sim, type, 6, PARTY_SIZE, 31);
    sim.mentor = MONOTYPE_SIM_ADVISED;
    sim.controlled = TRUE;
    sim.adviceGym = 6; // Winona, the sixth
    advice = GetMonotypeGymAdvice(type, 5);
    MonotypeSim_BuildTeam(&sim, 44, trainerClass);
    MonotypeCountAdvice(gParties[B_TRAINER_PLAYER], advice, &mons, &tms);
    for (u32 i = 0; i < MONOTYPE_ADVICE_PICKS && advice[i].species != SPECIES_NONE; i++)
    {
        u32 found = 0;

        for (u32 k = 0; k < PARTY_SIZE; k++)
            found += IsGrownFrom(GetMonData(&gParties[B_TRAINER_PLAYER][k], MON_DATA_SPECIES), advice[i].species, 0)
                  && MonKnowsMove(&gParties[B_TRAINER_PLAYER][k], GetItemTMHMMoveId(advice[i].tm));
        EXPECT_EQ(found, 1);
    }
    EXPECT_GE(mons, 2);
    EXPECT_GE(tms, 2);

    sim.adviceGym = 0; // nobody has advised this player
    MonotypeSim_BuildTeam(&sim, 44, trainerClass);
    enum Species controlled = GetMonData(&gParties[B_TRAINER_PLAYER][1], MON_DATA_SPECIES);
    sim.controlled = FALSE;
    sim.adviceGym = 6;
    MonotypeSim_BuildTeam(&sim, 44, trainerClass);
    EXPECT_EQ(GetMonData(&gParties[B_TRAINER_PLAYER][1], MON_DATA_SPECIES), controlled);
    VarSet(VAR_MONOTYPE, TYPE_NONE);
}
