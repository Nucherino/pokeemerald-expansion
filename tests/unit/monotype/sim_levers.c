// Monotype tests, the simulator's what-if switches of a controlled fight.
#include "monotype_test.h"

// --- BAL-029: the what-if switches of a controlled fight. ---

// A controlled fight that is on, with no switch set.
static struct MonotypeSimLevers *StartLevers(u32 type, u32 seed)
{
    memset(&gMonotypeSim, 0, sizeof(gMonotypeSim));
    gMonotypeSim.state = MONOTYPE_SIM_RUNNING;
    gMonotypeSim.controlled = TRUE;
    gMonotypeSim.seed = seed;
    VarSet(VAR_MONOTYPE, type);
    return &gMonotypeSim.levers;
}

static void EndLevers(void)
{
    memset(&gMonotypeSim, 0, sizeof(gMonotypeSim));
    VarSet(VAR_MONOTYPE, TYPE_NONE);
}

// Of two Pokémon: is everything the same but the level (and what hangs on it) and the held item?
static bool32 IsSameMon(struct Pokemon *a, struct Pokemon *b)
{
    for (u32 i = 0; i < MAX_MON_MOVES; i++)
    {
        if (GetMonData(a, MON_DATA_MOVE1 + i) != GetMonData(b, MON_DATA_MOVE1 + i))
            return FALSE;
    }
    return GetMonData(a, MON_DATA_SPECIES) == GetMonData(b, MON_DATA_SPECIES) && GetMonData(a, MON_DATA_PERSONALITY) == GetMonData(b, MON_DATA_PERSONALITY)
        && GetMonData(a, MON_DATA_ABILITY_NUM) == GetMonData(b, MON_DATA_ABILITY_NUM) && GetMonData(a, MON_DATA_IVS) == GetMonData(b, MON_DATA_IVS);
}

static bool32 IsSameParty(struct Pokemon *a, struct Pokemon *b)
{
    for (u32 i = 0; i < PARTY_SIZE; i++)
    {
        if (!IsSameMon(&a[i], &b[i]) || GetMonData(&a[i], MON_DATA_LEVEL) != GetMonData(&b[i], MON_DATA_LEVEL)
         || GetMonData(&a[i], MON_DATA_HELD_ITEM) != GetMonData(&b[i], MON_DATA_HELD_ITEM))
            return FALSE;
    }
    return TRUE;
}

static struct Pokemon *CopyFoes(void)
{
    struct Pokemon *copy = Alloc(sizeof(struct Pokemon) * PARTY_SIZE);

    memcpy(copy, gParties[B_TRAINER_OPPONENT_A], sizeof(struct Pokemon) * PARTY_SIZE);
    return copy;
}

TEST("Monotype sim levers: with none set the boss is the game's own, and none reaches a fight that is not controlled")
{
    struct Pokemon *foes = gParties[B_TRAINER_OPPONENT_A], *before;
    const struct Trainer *matt = &sGameTrainers[DIFFICULTY_NORMAL][TRAINER_MATT], *rival = GetTrainerStructFromId(TRAINER_BRENDAN_LILYCOVE_MUDKIP);

    for (u32 boss = 0; boss < 2; boss++)
    {
        struct MonotypeSimLevers *levers = StartLevers(TYPE_GRASS, 11);
        const struct Trainer *trainer = boss == 0 ? matt : rival;

        gMonotypeSim.controlled = FALSE; // as the usual mode builds it
        CreateNPCTrainerPartyFromTrainer(foes, trainer);
        before = CopyFoes();
        gMonotypeSim.controlled = TRUE;
        CreateNPCTrainerPartyFromTrainer(foes, trainer);
        EXPECT(MonotypeSim_ChangeFoes(foes));
        EXPECT(IsSameParty(foes, before));
        gMonotypeSim.controlled = FALSE; // all set, but the fight is not a controlled one
        *levers = (struct MonotypeSimLevers){.bossSpread = -3, .bossFewer = 2, .bossNoItems = TRUE, .bossNoRelief = TRUE, .bossPair = 2, .bossAi = MONOTYPE_SIM_AI_PLAIN};
        CreateNPCTrainerPartyFromTrainer(foes, trainer);
        EXPECT(MonotypeSim_ChangeFoes(foes));
        EXPECT(IsSameParty(foes, before));
        EXPECT(MonotypeSim_ChangeAiFlags(AI_FLAG_SMART_TRAINER) == AI_FLAG_SMART_TRAINER);
        Free(before);
    }
    EndLevers();
}

TEST("Monotype sim levers: boss_spread moves the others and not the ace, boss_size takes the lowest, boss_items the held items")
{
    static const struct { s8 spread; u8 levels[5]; } sSpreads[] = {{1, {39, 39, 39, 38, 39}}, {3, {39, 39, 39, 39, 39}}, {-2, {36, 36, 36, 35, 39}}};
    struct Pokemon *foes = gParties[B_TRAINER_OPPONENT_A], *before;
    const struct Trainer *matt = &sGameTrainers[DIFFICULTY_NORMAL][TRAINER_MATT]; // 38, 38, 38, 37, 39
    struct MonotypeSimLevers *levers = StartLevers(TYPE_GRASS, 11);
    u32 held = 0;

    CreateNPCTrainerPartyFromTrainer(foes, matt);
    for (u32 i = 0; i < PARTY_SIZE; i++) // (so that each has something to lose)
    {
        u16 item = ITEM_ORAN_BERRY + i;
        if (GetMonData(&foes[i], MON_DATA_SPECIES) != SPECIES_NONE)
            SetMonData(&foes[i], MON_DATA_HELD_ITEM, &item);
    }
    before = CopyFoes();
    for (u32 s = 0; s < ARRAY_COUNT(sSpreads); s++)
    {
        levers->bossSpread = sSpreads[s].spread;
        CreateNPCTrainerPartyFromTrainer(foes, matt);
        EXPECT(MonotypeSim_ChangeFoes(foes));
        for (u32 i = 0; i < 5; i++)
        {
            EXPECT_EQ(GetMonData(&foes[i], MON_DATA_LEVEL), sSpreads[s].levels[i]);
            EXPECT(IsSameMon(&foes[i], &before[i]));
        }
    }
    levers->bossSpread = 0;

    memcpy(foes, before, sizeof(struct Pokemon) * PARTY_SIZE);
    levers->bossFewer = 2; // the Lv37, and of the three at Lv38 the last
    EXPECT(MonotypeSim_ChangeFoes(foes));
    EXPECT(IsSameMon(&foes[0], &before[0]));
    EXPECT(IsSameMon(&foes[1], &before[1]));
    EXPECT(IsSameMon(&foes[2], &before[4]));
    EXPECT_EQ(GetMonData(&foes[2], MON_DATA_HELD_ITEM), GetMonData(&before[4], MON_DATA_HELD_ITEM));
    EXPECT_EQ(GetMonData(&foes[3], MON_DATA_SPECIES), SPECIES_NONE);
    levers->bossFewer = 3; // the ace alone would be left: enough for one, not for a double battle or for four fewer
    EXPECT(!MonotypeSim_ChangeFoes(foes));
    memcpy(foes, before, sizeof(struct Pokemon) * PARTY_SIZE);
    levers->bossFewer = 5;
    EXPECT(!MonotypeSim_ChangeFoes(foes));
    EXPECT(IsSameParty(foes, before)); // nothing is half done
    levers->bossFewer = 4;
    gBattleTypeFlags = BATTLE_TYPE_TRAINER | BATTLE_TYPE_DOUBLE;
    EXPECT(!MonotypeSim_ChangeFoes(foes));
    gBattleTypeFlags = BATTLE_TYPE_TRAINER;
    EXPECT(MonotypeSim_ChangeFoes(foes));
    EXPECT_EQ(GetMonData(&foes[0], MON_DATA_LEVEL), 39);
    levers->bossFewer = 0;
    levers->bossSpread = 1; // one Pokémon has no others to move
    EXPECT(!MonotypeSim_ChangeFoes(foes));
    levers->bossSpread = 0;

    memcpy(foes, before, sizeof(struct Pokemon) * PARTY_SIZE);
    levers->bossNoItems = TRUE;
    EXPECT(MonotypeSim_ChangeFoes(foes));
    for (u32 i = 0; i < 5; i++)
    {
        EXPECT(IsSameMon(&foes[i], &before[i]));
        EXPECT_EQ(GetMonData(&foes[i], MON_DATA_LEVEL), GetMonData(&before[i], MON_DATA_LEVEL));
        held += GetMonData(&foes[i], MON_DATA_HELD_ITEM) != ITEM_NONE;
    }
    EXPECT_EQ(held, 0);
    Free(before);
    EndLevers();
}

TEST("Monotype sim levers: the rival's others move with boss_spread, and boss_relief=0 takes back only what he eased")
{
    struct Pokemon *foes = gParties[B_TRAINER_OPPONENT_A], *before;
    const struct Trainer *rival = GetTrainerStructFromId(TRAINER_BRENDAN_ROUTE_110_MUDKIP), *first = GetTrainerStructFromId(TRAINER_BRENDAN_ROUTE_103_MUDKIP);
    struct MonotypeSimLevers *levers = StartLevers(TYPE_FLYING, 5); // four levels down on Route 110
    u32 kept = 0;

    EXPECT_EQ(MonotypeBuildGeneratedBoss(foes, rival), 3);
    EXPECT_EQ(GetMonData(&foes[0], MON_DATA_LEVEL), 14);
    EXPECT_EQ(GetMonData(&foes[2], MON_DATA_LEVEL), 16);
    before = CopyFoes();
    levers->bossSpread = 1;
    EXPECT_EQ(MonotypeBuildGeneratedBoss(foes, rival), 3);
    EXPECT_EQ(GetMonData(&foes[0], MON_DATA_LEVEL), 15);
    EXPECT_EQ(GetMonData(&foes[1], MON_DATA_LEVEL), 15);
    EXPECT(IsSameMon(&foes[2], &before[2]) && GetMonData(&foes[2], MON_DATA_LEVEL) == 16);
    levers->bossSpread = 0;
    levers->bossNoRelief = TRUE;
    EXPECT_EQ(MonotypeBuildGeneratedBoss(foes, rival), 3);
    EXPECT_EQ(GetMonData(&foes[0], MON_DATA_LEVEL), 18);
    EXPECT_EQ(GetMonData(&foes[2], MON_DATA_LEVEL), 20);

    for (u32 type = TYPE_NORMAL; type < NUMBER_OF_MON_TYPES; type++) // on Route 103 he left out what is super effective
    {
        if (GetMonotypeMentorName(type) == NULL)
            continue;
        for (u32 seed = 0; seed < 6; seed++)
        {
            StartLevers(type, seed);
            if (MonotypeBuildGeneratedBoss(foes, first) != 1 || GetMonData(&foes[0], MON_DATA_LEVEL) != 5)
                continue; // a level down: that is given back too
            memcpy(before, foes, sizeof(struct Pokemon) * PARTY_SIZE);
            levers->bossNoRelief = TRUE;
            MonotypeBuildGeneratedBoss(foes, first);
            EXPECT_EQ(GetMonData(&foes[0], MON_DATA_LEVEL), 5);
            EXPECT_EQ(GetMonData(&foes[0], MON_DATA_PERSONALITY), GetMonData(&before[0], MON_DATA_PERSONALITY));
            for (u32 i = 0; i < MAX_MON_MOVES; i++)
            {
                enum Move move = GetMonData(&foes[0], MON_DATA_MOVE1 + i);
                if (move != MOVE_NONE && !MonKnowsMove(&before[0], move))
                {
                    EXPECT_GT(GetTypeModifier(GetMoveType(move), type), UQ_4_12(1.0));
                    kept++;
                }
            }
        }
    }
    EXPECT_GT(kept, 0);

    StartLevers(TYPE_PSYCHIC, 0)->bossNoRelief = TRUE;
    EXPECT_EQ(GetMonotypeBossLevelShift(GetTrainerStructFromId(TRAINER_SIDNEY)), 0); // -4
    VarSet(VAR_MONOTYPE, TYPE_FLYING);
    EXPECT_EQ(GetMonotypeBossLevelShift(GetTrainerStructFromId(TRAINER_JUAN_1)), 0); // -3
    VarSet(VAR_MONOTYPE, TYPE_ICE);
    EXPECT_EQ(GetMonotypeBossLevelShift(GetTrainerStructFromId(TRAINER_ROXANNE_1)), 1); // harder is no relief
    Free(before);
    EndLevers();
}

TEST("Monotype sim levers: boss_pair fields the pair it names, boss_relief=0 no swaps, and the ace stays")
{
    static const struct { u8 row; u16 trainer; u8 pairs; } sRows[] =
    {
        {0, TRAINER_ROXANNE_1, 3}, {2, TRAINER_WATTSON_1, 3}, {4, TRAINER_NORMAN_1, 2}, {7, TRAINER_JUAN_1, 4}, {8, TRAINER_SIDNEY, 2},
        {11, TRAINER_DRAKE, 3}, {12, TRAINER_MAXIE_TERRA_CAVE, 0}, {13, TRAINER_ARCHIE_MARINE_CAVE, 0}, {14, TRAINER_WALLACE, 3},
    };
    u32 picks[PARTY_SIZE], plain[PARTY_SIZE];
    struct MonotypeSimLevers *levers = StartLevers(TYPE_GROUND, 0); // Wattson: his third pair and both swaps

    for (u32 r = 0; r < ARRAY_COUNT(sRows); r++)
    {
        const struct Trainer *trainer = &sGameTrainers[DIFFICULTY_NORMAL][sRows[r].trainer];

        EXPECT_EQ(CountMonotypeBossPairs(sRows[r].row, trainer), sRows[r].pairs);
        PickMonotypeBossParty(sRows[r].row, trainer, FALSE, TYPE_GROUND, plain, trainer->partySize);
        for (u32 pair = 1; pair <= sRows[r].pairs + 1; pair++)
        {
            u32 first = pair == 1 ? 0 : trainer->partySize + 2 * (pair - 2);

            levers->bossPair = pair;
            PickMonotypeBossParty(sRows[r].row, trainer, FALSE, TYPE_GROUND, picks, trainer->partySize);
            if (sRows[r].pairs != 0)
            {
                EXPECT_EQ(picks[0], first);
                EXPECT_EQ(picks[1], first + 1);
            }
            for (u32 i = 2; i < trainer->partySize; i++)
                EXPECT_EQ(picks[i], plain[i]); // the swaps are not its business
        }
        levers->bossPair = 0;
        levers->bossNoRelief = TRUE;
        PickMonotypeBossParty(sRows[r].row, trainer, FALSE, TYPE_GROUND, picks, trainer->partySize);
        if (sRows[r].pairs != 0)
            EXPECT(picks[0] == plain[0] && picks[1] == plain[1]); // nor the pair relief's
        for (u32 i = 2; i < trainer->partySize; i++)
            EXPECT_EQ(picks[i], i);
        levers->bossNoRelief = FALSE;
    }
    PickMonotypeBossParty(2, &sGameTrainers[DIFFICULTY_NORMAL][TRAINER_WATTSON_1], FALSE, TYPE_GROUND, plain, 4);
    EXPECT(plain[0] == 8 && plain[2] == 11 && plain[3] == 10); // as the game has it
    EXPECT(HasMonotypeBossPair(GetTrainerStructFromId(TRAINER_BRENDAN_LILYCOVE_MUDKIP), 1)); // the rival's own first two
    EXPECT(!HasMonotypeBossPair(GetTrainerStructFromId(TRAINER_BRENDAN_LILYCOVE_MUDKIP), 2)); // and no other pair
    EndLevers();
}

TEST("Monotype sim levers: boss_ai changes how a boss plays, and no set reads what it was not shown")
{
    const u64 unseen = AI_FLAG_OMNISCIENT | AI_FLAG_KNOW_OPPONENT_PARTY | AI_FLAG_ABILITY_OMNISCIENCE | AI_FLAG_ITEM_OMNISCIENCE | AI_FLAG_MOVE_OMNISCIENCE
                     | AI_FLAG_ASSUME_STAB | AI_FLAG_ASSUME_STATUS_MOVES;
    const u64 sidney = sGameTrainers[DIFFICULTY_NORMAL][TRAINER_SIDNEY].aiFlags;
    struct MonotypeSimLevers *levers = StartLevers(TYPE_FIRE, 0);
    u64 flags;

    EXPECT(MonotypeSim_ChangeAiFlags(sidney) == sidney);
    levers->bossAi = MONOTYPE_SIM_AI_PLAIN;
    flags = MonotypeSim_ChangeAiFlags(sidney);
    EXPECT(flags == (AI_FLAG_CHECK_BAD_MOVE | AI_FLAG_ACE_POKEMON));
    levers->bossAi = MONOTYPE_SIM_AI_SHARP;
    flags = MonotypeSim_ChangeAiFlags(sidney);
    EXPECT((flags & sidney) == sidney);
    EXPECT((flags & AI_FLAG_SMART_SWITCHING) && !(sidney & AI_FLAG_SMART_SWITCHING));
    EXPECT(!(flags & unseen));
    EXPECT(MonotypeSim_ChangeAiFlags(AI_FLAG_CHECK_BAD_MOVE) & AI_FLAG_CHECK_VIABILITY); // the rival in Rustboro
    EndLevers();
}

TEST("Monotype sim levers: the badge switches are impossible outside of 0 to 8 Badges")
{
    const struct Trainer *rival = GetTrainerStructFromId(TRAINER_BRENDAN_LILYCOVE_MUDKIP);

    StartLevers(TYPE_FIRE, 0);
    gMonotypeSim.badges = NUM_BADGES;
    EXPECT(MonotypeSim_GameHasLevers(&gMonotypeSim, rival));
    gMonotypeSim.levers.catchBadges = 1;
    EXPECT(!MonotypeSim_GameHasLevers(&gMonotypeSim, rival));
    gMonotypeSim.levers.catchBadges = 0;
    gMonotypeSim.levers.tmBadges = 1;
    EXPECT(!MonotypeSim_GameHasLevers(&gMonotypeSim, rival));
    gMonotypeSim.badges = 0;
    EXPECT(MonotypeSim_GameHasLevers(&gMonotypeSim, rival));
    gMonotypeSim.levers.tmBadges = 0;
    gMonotypeSim.levers.catchBadges = -1;
    EXPECT(!MonotypeSim_GameHasLevers(&gMonotypeSim, rival));
    EndLevers();
}

// The player's side. What a switch does not name stays the same Pokémon, move for move.
TEST("Monotype sim levers: advised and advised_tm take from the advice alone, tms and tm_moves change moves, catch who is caught")
{
    struct Pokemon *party = gParties[B_TRAINER_PLAYER], *bare = Alloc(sizeof(struct Pokemon) * PARTY_SIZE), *full = Alloc(sizeof(struct Pokemon) * PARTY_SIZE);
    const u32 size = sizeof(struct Pokemon) * PARTY_SIZE;
    u32 gym = 4, lostTms = 0, otherMoves = 0, moreMoves = 0, later = 0, earlier = 0;
    struct MonotypeSim sim;

    PARAMETRIZE { gym = 4; }
    PARAMETRIZE { gym = 6; }
    for (u32 type = 0; type < NUMBER_OF_MON_TYPES; type++)
    {
        const struct MonotypeGymAdvice *advice;
        u8 mons, tms, fullTms;

        if (GetMonotypeMentorName(type) == NULL)
            continue;
        advice = GetMonotypeGymAdvice(type, gym);
        ShapedSim(&sim, type, gym, PARTY_SIZE, type + 900);
        sim.controlled = TRUE;
        for (u32 i = 0; i < PARTY_SIZE; i++)
            sim.slots[i].tms = 1;
        MonotypeBuildShapedTeam(party, &sim, 40, advice);
        memcpy(bare, party, size);
        sim.mentor = MONOTYPE_SIM_ADVISED;
        MonotypeBuildShapedTeam(party, &sim, 40, advice);
        memcpy(full, party, size);
        MonotypeCountAdvice(party, advice, &mons, &fullTms);

        sim.levers.advisedMost = MONOTYPE_ADVICE_PICKS; // all of them, spelled out
        MonotypeBuildShapedTeam(party, &sim, 40, advice);
        EXPECT(IsSameParty(party, full));
        sim.levers.advisedMost = 1; // the first he names, and in the others' places the player's own
        MonotypeBuildShapedTeam(party, &sim, 40, advice);
        MonotypeCountAdvice(party, advice, &mons, &tms);
        EXPECT_EQ(mons, 1);
        for (u32 i = 1; i < PARTY_SIZE; i++)
            EXPECT(IsSameMon(&party[i], &full[i]) || IsSameMon(&party[i], &bare[i]) || advice[0].map == 0 || advice[1].map == 0);
        sim.levers.advisedMost = 0;

        sim.levers.noAdvisedTm = TRUE;
        MonotypeBuildShapedTeam(party, &sim, 40, advice);
        MonotypeCountAdvice(party, advice, &mons, &tms);
        for (u32 i = 0; i < PARTY_SIZE; i++)
            EXPECT_EQ(GetMonData(&party[i], MON_DATA_SPECIES), GetMonData(&full[i], MON_DATA_SPECIES));
        lostTms += fullTms - min(tms, fullTms);
        sim.mentor = MONOTYPE_SIM_ADVICE_TMS; // nothing to take
        MonotypeBuildShapedTeam(party, &sim, 40, advice);
        EXPECT(IsSameParty(party, bare));
        sim.mentor = 0;
        sim.levers.noAdvisedTm = FALSE;

        for (u32 way = 0; way < 2; way++)
        {
            sim.levers.tmBadges = way == 0 ? -3 : 0;
            sim.levers.tmMoves = way == 0 ? 0 : 1;
            MonotypeBuildShapedTeam(party, &sim, 40, advice);
            for (u32 i = 0; i < PARTY_SIZE; i++)
            {
                EXPECT_EQ(GetMonData(&party[i], MON_DATA_PERSONALITY), GetMonData(&bare[i], MON_DATA_PERSONALITY));
                EXPECT_EQ(GetMonData(&party[i], MON_DATA_SPECIES), GetMonData(&bare[i], MON_DATA_SPECIES));
                for (u32 m = 0; m < MAX_MON_MOVES; m++)
                    *(way == 0 ? &otherMoves : &moreMoves) += !MonKnowsMove(&bare[i], GetMonData(&party[i], MON_DATA_MOVE1 + m));
            }
        }
        sim.levers.tmMoves = 0;

        for (u32 way = 0; way < 2; way++)
        {
            sim.levers.catchBadges = way == 0 ? 1 : -(s32)gym; // back to no Badge: the test build does not shuffle, and what is caught late stands last
            EXPECT_EQ(MonotypeBuildShapedTeam(party, &sim, 40, advice), PARTY_SIZE);
            EXPECT(IsSameMon(&party[0], &bare[0])); // the starter is no catch
            for (u32 i = 1; i < PARTY_SIZE; i++)
            {
                EXPECT_EQ(GetMonData(&party[i], MON_DATA_LEVEL), GetMonData(&bare[i], MON_DATA_LEVEL));
                *(way == 0 ? &later : &earlier) += !IsSameMon(&party[i], &bare[i]);
            }
        }
    }
    EXPECT_GT(lostTms, 18);
    EXPECT_GT(otherMoves, 0);
    EXPECT_GT(moreMoves, 18);
    EXPECT_GT(later, 0);
    EXPECT_GT(earlier, 0);
    Free(bare);
    Free(full);
    VarSet(VAR_MONOTYPE, TYPE_NONE);
}
