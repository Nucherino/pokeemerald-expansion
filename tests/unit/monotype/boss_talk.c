// Monotype tests, what bosses and the mentor say around a fight, and who is remembered from a lost one.
#include "monotype_test.h"

TEST("Monotype: bosses have a line for every type, and it fits the message box")
{
    static const u16 bosses[] = {TRAINER_WALLACE, TRAINER_MAY_RUSTBORO_TORCHIC, TRAINER_BRENDAN_RUSTBORO_MUDKIP, TRAINER_WALLY_VR_1,
                                 TRAINER_ROXANNE_1, TRAINER_TATE_AND_LIZA_1, TRAINER_MAXIE_MAGMA_HIDEOUT, TRAINER_MATT};

    StringCopy(gSaveBlock2Ptr->playerName, COMPOUND_STRING("WWWWWWW"));
    StringCopy(gStringVar1, COMPOUND_STRING("ELECTRIC"));
    for (u32 type = TYPE_NORMAL; type < NUMBER_OF_MON_TYPES; type++)
    {
        if (gMonotypeStarters[type][0] == SPECIES_NONE)
            continue;
        for (u32 i = 0; i < ARRAY_COUNT(bosses); i++)
        {
            const u8 *line = GetMonotypeBossLine(bosses[i], type);
            EXPECT(line != NULL);
            if (line != NULL)
                EXPECT(TextFits(line));
        }
    }
    EXPECT(GetMonotypeBossLine(TRAINER_ROXANNE_1, TYPE_WATER) != GetMonotypeBossLine(TRAINER_ROXANNE_1, TYPE_FIRE)); // edge / behind
    EXPECT(GetMonotypeBossLine(TRAINER_MAY_ROUTE_110_TORCHIC, TYPE_WATER) == NULL);
    EXPECT(GetMonotypeBossLine(TRAINER_CALVIN_1, TYPE_WATER) == NULL);
}

// Everyone who has the VS screen and speaks in the fight, beside the rival.
static const u16 sSpeakers[] =
{
    TRAINER_ROXANNE_1, TRAINER_BRAWLY_1, TRAINER_WATTSON_1, TRAINER_FLANNERY_1, TRAINER_NORMAN_1, TRAINER_WINONA_1, TRAINER_TATE_AND_LIZA_1, TRAINER_JUAN_1,
    TRAINER_ROXANNE_5, TRAINER_BRAWLY_5, TRAINER_WATTSON_5, TRAINER_FLANNERY_5, TRAINER_NORMAN_5, TRAINER_WINONA_5, TRAINER_TATE_AND_LIZA_5, TRAINER_JUAN_5,
    TRAINER_MAXIE_MOSSDEEP, TRAINER_ARCHIE, TRAINER_SIDNEY, TRAINER_PHOEBE, TRAINER_GLACIA, TRAINER_DRAKE, TRAINER_WALLACE,
};
#define RIVALS(place) TRAINER_BRENDAN_##place##_MUDKIP, TRAINER_BRENDAN_##place##_TREECKO, TRAINER_BRENDAN_##place##_TORCHIC, \
                      TRAINER_MAY_##place##_MUDKIP, TRAINER_MAY_##place##_TREECKO, TRAINER_MAY_##place##_TORCHIC
static const u16 sRivalFights[] = // Route 103 first
{
    RIVALS(ROUTE_103), RIVALS(RUSTBORO), RIVALS(ROUTE_110), RIVALS(ROUTE_119), RIVALS(LILYCOVE), TRAINER_BRENDAN_EVER_GRANDE, TRAINER_MAY_EVER_GRANDE,
};
#undef RIVALS

TEST("Monotype: the Leaders, the rival, Maxie at the Space Center, Archie in his cavern and the League have the VS screen")
{
    u32 league = 0;

    for (u32 i = 0; i < ARRAY_COUNT(sSpeakers); i++)
    {
        if (sGameTrainers[DIFFICULTY_NORMAL][sSpeakers[i]].mugshotColor != MUGSHOT_COLOR_NONE)
        {
            league++; // from trainers.party, which the tests' own trainers stand in front of
            continue;
        }
        TRAINER_BATTLE_PARAM.opponentA = sSpeakers[i];
        EXPECT_EQ(GetTrainerBattleTransition(), B_TRANSITION_MUGSHOT);
    }
    for (u32 i = 0; i < ARRAY_COUNT(sRivalFights); i++)
    {
        TRAINER_BATTLE_PARAM.opponentA = sRivalFights[i];
        EXPECT_EQ(GetTrainerBattleTransition(), B_TRANSITION_MUGSHOT);
    }
    EXPECT_EQ(league, 5); // the Elite Four and Wallace
    EXPECT_EQ(GetMonotypeVsColor(TRAINER_CALVIN_1), MUGSHOT_COLOR_NONE);
    EXPECT_EQ(GetMonotypeVsColor(TRAINER_MAXIE_MT_CHIMNEY), MUGSHOT_COLOR_NONE);
    EXPECT_EQ(GetMonotypeVsColor(TRAINER_NONE), MUGSHOT_COLOR_NONE);
}

// The bosses' lines are one box: two lines, which TextFits measures.
static bool32 SlideFits(const u8 *line, const u8 *typeName)
{
    u32 breaks = 0;

    if (!TextFits(line) || !TextContains(gStringVar4, typeName))
        return FALSE;
    for (const u8 *text = gStringVar4; *text != EOS; text++)
        breaks += *text == CHAR_NEWLINE || *text == CHAR_PROMPT_CLEAR || *text == CHAR_PROMPT_SCROLL;
    return breaks <= 1;
}

TEST("Monotype: a boss's lines during the fight name the player's type and fit one box, for every type and moment")
{
    u32 type;

    PARAMETRIZE { type = TYPE_NONE; }
    for (u32 j = TYPE_NORMAL; j < NUMBER_OF_MON_TYPES; j++)
    {
        if (gMonotypeStarters[j][0] != SPECIES_NONE)
            PARAMETRIZE { type = j; }
    }
    if (type == TYPE_NONE) // no type, no lines
    {
        EXPECT(GetMonotypeSlideLine(TRAINER_ROXANNE_1, TRAINER_SLIDE_SELF_LAST_SWITCHIN, TYPE_NONE) == NULL);
        return;
    }
    VarSet(VAR_MONOTYPE, type);
    BufferMonotypeSlideTypes();
    u8 name[16];
    StringCopy(name, gStringVar1);
    for (u32 i = 0; i < ARRAY_COUNT(sSpeakers); i++)
    {
        const struct Trainer *trainer = &sGameTrainers[DIFFICULTY_NORMAL][sSpeakers[i]];
        const u8 *mega = GetMonotypeSlideLine(sSpeakers[i], TRAINER_SLIDE_SELF_MEGA_EVOLUTION, type);
        bool32 hasMega = FALSE;

        for (u32 j = 0; j < max(trainer->partySize, trainer->poolSize); j++)
            hasMega |= gItemsInfo[trainer->party[j].heldItem].holdEffect == HOLD_EFFECT_MEGA_STONE;
        EXPECT(SlideFits(GetMonotypeSlideLine(sSpeakers[i], TRAINER_SLIDE_DEFENDER_TAKES_FIRST_SUPER_EFFECTIVE_HIT, type), name));
        EXPECT(SlideFits(GetMonotypeSlideLine(sSpeakers[i], TRAINER_SLIDE_SELF_LAST_SWITCHIN, type), name));
        EXPECT_EQ(mega != NULL, hasMega);
        if (mega != NULL)
            EXPECT(SlideFits(mega, name));
    }
    for (u32 i = 0; i < ARRAY_COUNT(sRivalFights); i++)
    {
        u32 fight = GetMonotypeRivalFight(sRivalFights[i]);
        const u8 *hit = GetMonotypeSlideLine(sRivalFights[i], TRAINER_SLIDE_DEFENDER_TAKES_FIRST_SUPER_EFFECTIVE_HIT, type);
        const u8 *last = GetMonotypeSlideLine(sRivalFights[i], TRAINER_SLIDE_SELF_LAST_SWITCHIN, type);
        const u8 *mega = GetMonotypeSlideLine(sRivalFights[i], TRAINER_SLIDE_SELF_MEGA_EVOLUTION, type);

        EXPECT_EQ(hit != NULL, fight != 0); // Route 103: a first lesson, and one Pokémon
        EXPECT_EQ(last != NULL, fight != 0);
        EXPECT_EQ(mega != NULL, fight == 5);
        if (fight != 0)
            EXPECT(SlideFits(hit, name) && SlideFits(last, name));
        if (mega != NULL)
            EXPECT(SlideFits(mega, name));
    }
    VarSet(VAR_MONOTYPE, TYPE_NONE);
}

TEST("Monotype: a boss's line during the fight follows the matchup; ordinary trainers and the simulator have none")
{
    static const u8 moments[] = {TRAINER_SLIDE_DEFENDER_TAKES_FIRST_SUPER_EFFECTIVE_HIT, TRAINER_SLIDE_SELF_LAST_SWITCHIN};

    for (u32 i = 0; i < ARRAY_COUNT(moments); i++)
    {
        const u8 *edge = GetMonotypeSlideLine(TRAINER_ROXANNE_1, moments[i], TYPE_WATER);
        const u8 *even = GetMonotypeSlideLine(TRAINER_ROXANNE_1, moments[i], TYPE_NORMAL);
        const u8 *behind = GetMonotypeSlideLine(TRAINER_ROXANNE_1, moments[i], TYPE_FIRE);

        EXPECT(edge != even && even != behind && edge != behind);
        EXPECT(edge == GetMonotypeSlideLine(TRAINER_ROXANNE_1, moments[i], TYPE_GRASS));
        EXPECT(GetMonotypeSlideLine(TRAINER_ROXANNE_5, moments[i], TYPE_WATER) != edge); // the rematch has its own
        EXPECT(GetMonotypeSlideLine(TRAINER_MAY_RUSTBORO_TORCHIC, moments[i], TYPE_WATER) != GetMonotypeSlideLine(TRAINER_MAY_LILYCOVE_TORCHIC, moments[i], TYPE_WATER));
        EXPECT(GetMonotypeSlideLine(TRAINER_CALVIN_1, moments[i], TYPE_WATER) == NULL);
        gMonotypeSim.state = MONOTYPE_SIM_RUNNING;
        EXPECT(GetMonotypeSlideLine(TRAINER_ROXANNE_1, moments[i], TYPE_WATER) == NULL);
        gMonotypeSim.state = MONOTYPE_SIM_IDLE;
    }
    EXPECT(GetMonotypeSlideLine(TRAINER_ROXANNE_1, TRAINER_SLIDE_BEFORE_FIRST_TURN, TYPE_WATER) == NULL);
}

TEST("Monotype: the line for a super effective hit comes when the boss moved second, once, not for Steven's hit, and not on top of the last Pokemon's")
{
    const enum TrainerSlideType hit = TRAINER_SLIDE_DEFENDER_TAKES_FIRST_SUPER_EFFECTIVE_HIT, last = TRAINER_SLIDE_SELF_LAST_SWITCHIN;
    u32 flags = gBattleTypeFlags;

    ZeroMonData(&gParties[B_TRAINER_OPPONENT_A][1]);
    CreateMon(&gParties[B_TRAINER_OPPONENT_A][0], SPECIES_GEODUDE, 12, 0, OTID_STRUCT_PLAYER_ID);
    gBattlersCount = 2;
    gBattlerPositions[0] = B_POSITION_PLAYER_LEFT;
    gBattlerPositions[1] = B_POSITION_OPPONENT_LEFT;
    gBattlerPartyIndexes[1] = 0;
    gBattleOutcome = 0;
    gBattleMons[1].hp = 10;
    VarSet(VAR_MONOTYPE, TYPE_WATER);

    gBattleTypeFlags = BATTLE_TYPE_TRAINER;
    TRAINER_BATTLE_PARAM.opponentA = TRAINER_ROXANNE_1;
    gBattleStruct = AllocZeroed(sizeof(*gBattleStruct));
    EXPECT(!ShouldDoTrainerSlide(1, hit)); // not hit yet
    TryInitializeTrainerSlideLandsFirstSuperEffectiveHit(1, 0);
    gBattlerAttacker = 1; // the boss had the turn's last move
    EXPECT(ShouldDoTrainerSlide(1, hit));
    EXPECT(gBattleStruct->trainerSlideMsg == GetMonotypeSlideLine(TRAINER_ROXANNE_1, hit, TYPE_WATER));
    TryInitializeTrainerSlideLandsFirstSuperEffectiveHit(1, 0);
    EXPECT(!ShouldDoTrainerSlide(1, hit));
    Free(gBattleStruct);

    gBattleStruct = AllocZeroed(sizeof(*gBattleStruct)); // the hit brings out the last one: only that is spoken of
    TryInitializeTrainerSlideLandsFirstSuperEffectiveHit(1, 0);
    EXPECT(ShouldDoTrainerSlide(1, last));
    EXPECT(!ShouldDoTrainerSlide(1, hit));
    Free(gBattleStruct);

    gBattleTypeFlags = BATTLE_TYPE_TRAINER | BATTLE_TYPE_DOUBLE | BATTLE_TYPE_MULTI | BATTLE_TYPE_INGAME_PARTNER | BATTLE_TYPE_TWO_OPPONENTS;
    gBattlersCount = 4;
    gBattlerPositions[2] = B_POSITION_PLAYER_RIGHT;
    gBattlerPositions[3] = B_POSITION_OPPONENT_RIGHT;
    TRAINER_BATTLE_PARAM.opponentA = TRAINER_MAXIE_MOSSDEEP;
    TRAINER_BATTLE_PARAM.opponentB = TRAINER_TABITHA_MOSSDEEP;
    gBattleStruct = AllocZeroed(sizeof(*gBattleStruct));
    TryInitializeTrainerSlideLandsFirstSuperEffectiveHit(1, 2);
    EXPECT(!ShouldDoTrainerSlide(1, hit)); // Steven's
    TryInitializeTrainerSlideLandsFirstSuperEffectiveHit(1, 0);
    EXPECT(ShouldDoTrainerSlide(1, hit));
    TRY_FREE_AND_SET_NULL(gBattleStruct);

    TRAINER_BATTLE_PARAM.opponentB = TRAINER_NONE;
    gBattleTypeFlags = flags;
    gBattlersCount = 0;
    VarSet(VAR_MONOTYPE, TYPE_NONE);
}

// A boss fight as far as "the one that beat you" looks: theirs on the field is battler 1, yours has one left.
static void SetUpRememberedFight(u32 trainerId, const enum Species *theirs, u32 count)
{
    ZeroEnemyPartyMons();
    ZeroPlayerPartyMons();
    CreateMonWithIVs(&gParties[B_TRAINER_PLAYER][0], SPECIES_WOBBUFFET, 20, 0, OTID_STRUCT_PLAYER_ID, 31);
    for (u32 i = 0; i < count; i++)
        CreateMon(&gParties[B_TRAINER_OPPONENT_A][i], theirs[i], 20, 0, OTID_STRUCT_PLAYER_ID);
    gBattleTypeFlags = BATTLE_TYPE_TRAINER;
    gBattlersCount = 2;
    gBattlerPositions[0] = B_POSITION_PLAYER_LEFT;
    gBattlerPositions[1] = B_POSITION_OPPONENT_LEFT;
    gAbsentBattlerFlags = 0;
    gBattleMons[1].hp = 10;
    TRAINER_BATTLE_PARAM.opponentA = trainerId;
    gBattleStruct = AllocZeroed(sizeof(*gBattleStruct));
    MonotypeResetKnockouts();
}

static bool32 IsNamedInSlot(u32 slot)
{
    gBattlerPartyIndexes[1] = slot;
    return TakeMonotypeBeatYouLine(1);
}

static bool32 IsRevengeOnSlot(u32 slot, u32 hp)
{
    gBattlerPartyIndexes[1] = slot;
    gBattleMons[1].hp = hp;
    return TakeMonotypeRevenge(1);
}

TEST("Monotype: the Pokemon that beat you is named once when it comes out, and only its fall is revenge")
{
    static const enum Species theirs[] = {SPECIES_GEODUDE, SPECIES_NOSEPASS};

    SetUpRememberedFight(TRAINER_ROXANNE_1, theirs, ARRAY_COUNT(theirs));
    VarSet(VAR_MONOTYPE_BEATEN_BY_1, SPECIES_NONE);
    EXPECT(!IsNamedInSlot(1)); // nothing to remember
    VarSet(VAR_MONOTYPE_BEATEN_BY_1, SPECIES_NOSEPASS);
    EXPECT(!IsNamedInSlot(0));
    EXPECT(!TakeMonotypeBeatYouLine(0)); // yours
    EXPECT(!IsRevengeOnSlot(1, 0));      // it has not been named
    gBattleMons[1].hp = 10;
    gMonotypeSim.state = MONOTYPE_SIM_RUNNING;
    EXPECT(!IsNamedInSlot(1));
    gMonotypeSim.state = MONOTYPE_SIM_IDLE;
    gBattleStruct->illusion[1].state = ILLUSION_ON; // it looks like another one
    EXPECT(!IsNamedInSlot(1));
    gBattleStruct->illusion[1].state = ILLUSION_NOT_SET;
    EXPECT(IsNamedInSlot(1));
    EXPECT(TextContains(gBattleStruct->trainerSlideMsg, COMPOUND_STRING("NOSEPASS.\nThe one that beat you.")));
    EXPECT(!IsNamedInSlot(1)); // once

    EXPECT(!IsRevengeOnSlot(1, 3)); // still standing
    EXPECT(!IsRevengeOnSlot(0, 0)); // something else fell
    EXPECT_EQ(GetMonotypeRemembered(MONOTYPE_MEMORY_ROXANNE), SPECIES_NOSEPASS);
    ZeroPlayerPartyMons();
    EXPECT(!IsRevengeOnSlot(1, 0)); // the fight is lost all the same
    CreateMonWithIVs(&gParties[B_TRAINER_PLAYER][0], SPECIES_WOBBUFFET, 20, 0, OTID_STRUCT_PLAYER_ID, 31);
    EXPECT(IsRevengeOnSlot(1, 0));
    EXPECT(TextContains(gBattleStruct->trainerSlideMsg, COMPOUND_STRING("REVENGE!")));
    EXPECT_EQ(GetMonotypeRemembered(MONOTYPE_MEMORY_ROXANNE), SPECIES_NONE);
    EXPECT(!IsRevengeOnSlot(1, 0)); // once
    TRY_FREE_AND_SET_NULL(gBattleStruct);
    gBattlersCount = 0;
}

TEST("Monotype: the remembered Pokemon is found in another form or stage, never in a cousin")
{
    enum Species remembered, first, second;
    u32 named; // the slot, 2 for neither

    PARAMETRIZE { remembered = SPECIES_AGGRON_MEGA; first = SPECIES_GEODUDE; second = SPECIES_AGGRON; named = 1; }
    PARAMETRIZE { remembered = SPECIES_LAIRON; first = SPECIES_GEODUDE; second = SPECIES_AGGRON; named = 1; }
    PARAMETRIZE { remembered = SPECIES_AGGRON_MEGA; first = SPECIES_ARON; second = SPECIES_GEODUDE; named = 0; }
    PARAMETRIZE { remembered = SPECIES_MAGNETON; first = SPECIES_MAGNEMITE; second = SPECIES_MAGNETON; named = 1; } // itself first
    PARAMETRIZE { remembered = SPECIES_VAPOREON; first = SPECIES_JOLTEON; second = SPECIES_FLAREON; named = 2; }
    PARAMETRIZE { remembered = SPECIES_NOSEPASS; first = SPECIES_GEODUDE; second = SPECIES_ARON; named = 2; }

    const enum Species theirs[] = {first, second};

    SetUpRememberedFight(TRAINER_ROXANNE_1, theirs, ARRAY_COUNT(theirs));
    VarSet(VAR_MONOTYPE_BEATEN_BY_1, remembered);
    EXPECT_EQ(IsNamedInSlot(0), named == 0);
    EXPECT_EQ(IsNamedInSlot(1), named == 1);
    VarSet(VAR_MONOTYPE_BEATEN_BY_1, SPECIES_NONE);
    TRY_FREE_AND_SET_NULL(gBattleStruct);
    gBattlersCount = 0;
}

static void LoseAndRemember(u32 trainerId, u32 slot)
{
    MonotypeResetKnockouts();
    TRAINER_BATTLE_PARAM.opponentA = trainerId;
    gBattlerAttacker = 1;
    gBattlerPartyIndexes[1] = slot;
    MonotypeCountFaint(0);
    MonotypeEndTrainerBattle(TRUE);
}

static void WinAgainst(u32 trainerId)
{
    TRAINER_BATTLE_PARAM.opponentA = trainerId;
    MonotypeEndTrainerBattle(FALSE);
}

TEST("Monotype: the rival, Maxie, Archie and the League are remembered too, the last of them to beat you")
{
    static const enum Species theirs[] = {SPECIES_GEODUDE, SPECIES_NOSEPASS};

    SetUpRememberedFight(TRAINER_SIDNEY, theirs, ARRAY_COUNT(theirs));
    VarSet(VAR_MONOTYPE_BEATEN_BY_OTHER, SPECIES_NONE);
    EXPECT_EQ(GetMonotypeMemory(TRAINER_ROXANNE_1), MONOTYPE_MEMORY_ROXANNE);
    EXPECT_EQ(GetMonotypeMemory(TRAINER_JUAN_1), MONOTYPE_MEMORY_JUAN);
    EXPECT_EQ(GetMonotypeMemory(TRAINER_ROXANNE_5), -1);
    EXPECT_EQ(GetMonotypeMemory(TRAINER_CALVIN_1), -1);
    EXPECT_EQ(GetMonotypeMemory(TRAINER_MAY_ROUTE_103_TORCHIC), -1);
    EXPECT_EQ(GetMonotypeMemory(TRAINER_MAY_RUSTBORO_TORCHIC), MONOTYPE_MEMORY_RIVAL);
    EXPECT_EQ(GetMonotypeMemory(TRAINER_BRENDAN_EVER_GRANDE), MONOTYPE_MEMORY_RIVAL);
    EXPECT_EQ(GetMonotypeMemory(TRAINER_MAXIE_MOSSDEEP), MONOTYPE_MEMORY_MAXIE);
    EXPECT_EQ(GetMonotypeMemory(TRAINER_WALLACE), MONOTYPE_MEMORY_WALLACE);

    LoseAndRemember(TRAINER_SIDNEY, 1);
    EXPECT_EQ(GetMonotypeRemembered(MONOTYPE_MEMORY_SIDNEY), SPECIES_NOSEPASS);
    EXPECT_EQ(GetMonotypeRemembered(MONOTYPE_MEMORY_DRAKE), SPECIES_NONE);
    WinAgainst(TRAINER_DRAKE); // another's win forgets nothing
    EXPECT_EQ(GetMonotypeRemembered(MONOTYPE_MEMORY_SIDNEY), SPECIES_NOSEPASS);
    WinAgainst(TRAINER_SIDNEY);
    EXPECT_EQ(GetMonotypeRemembered(MONOTYPE_MEMORY_SIDNEY), SPECIES_NONE);

    LoseAndRemember(TRAINER_MAY_RUSTBORO_TORCHIC, 0);
    EXPECT_EQ(GetMonotypeRemembered(MONOTYPE_MEMORY_RIVAL), SPECIES_GEODUDE);
    LoseAndRemember(TRAINER_ARCHIE, 1); // the one var: now Archie's
    EXPECT_EQ(GetMonotypeRemembered(MONOTYPE_MEMORY_RIVAL), SPECIES_NONE);
    EXPECT_EQ(GetMonotypeRemembered(MONOTYPE_MEMORY_ARCHIE), SPECIES_NOSEPASS);
    MonotypeResetKnockouts(); // lost, and none of theirs felled one
    MonotypeEndTrainerBattle(TRUE);
    EXPECT_EQ(VarGet(VAR_MONOTYPE_BEATEN_BY_OTHER), SPECIES_NONE);
    { void ClearMonotypeLossTalk(void); ClearMonotypeLossTalk(); } // or the mentor's talk about this loss waits in the tests that follow on this runner
    TRY_FREE_AND_SET_NULL(gBattleStruct);
    gBattlersCount = 0;
}

TEST("Monotype: every boss has a word for your revenge, and it and the name line fit the box")
{
    for (u32 memory = 0; memory < MONOTYPE_MEMORIES; memory++)
    {
        const u8 *line = GetMonotypeRevengeLine(memory);
        u32 breaks = 0;

        EXPECT(line != NULL && TextFits(line));
        for (const u8 *text = gStringVar4; *text != EOS; text++)
            breaks += *text == CHAR_NEWLINE || *text == CHAR_PROMPT_CLEAR || *text == CHAR_PROMPT_SCROLL;
        EXPECT_LE(breaks, 1);
    }
    for (u32 species = SPECIES_NONE + 1; species < NUM_SPECIES; species++)
    {
        u8 name[64];

        if (!IsSpeciesEnabled(species))
            continue;
        BufferMonotypeCapitals(name, GetSpeciesName(species));
        StringAppend(name, COMPOUND_STRING("."));
        EXPECT(TextFits(name));
    }
    EXPECT(TextFits(COMPOUND_STRING("The one that beat you.")));
}

TEST("Monotype: a lost Gym fight keeps the Pokemon that felled the most of yours until the Leader is beaten")
{
    ZeroMonData(&gParties[B_TRAINER_OPPONENT_A][2]);
    CreateMon(&gParties[B_TRAINER_OPPONENT_A][0], SPECIES_GEODUDE, 12, 0, OTID_STRUCT_PLAYER_ID);
    CreateMon(&gParties[B_TRAINER_OPPONENT_A][1], SPECIES_NOSEPASS, 15, 0, OTID_STRUCT_PLAYER_ID);
    gBattleTypeFlags = BATTLE_TYPE_TRAINER;
    gBattlersCount = 2;
    gBattlerPositions[0] = B_POSITION_PLAYER_LEFT;
    gBattlerPositions[1] = B_POSITION_OPPONENT_LEFT;
    TRAINER_BATTLE_PARAM.opponentA = TRAINER_ROXANNE_1;
    VarSet(VAR_MONOTYPE_BEATEN_BY_1, SPECIES_NONE);

    MonotypeResetKnockouts();
    gBattlerAttacker = 1;
    gBattlerPartyIndexes[1] = 0;
    MonotypeCountFaint(0);
    MonotypeCountFaint(0);
    gBattlerPartyIndexes[1] = 1;
    MonotypeCountFaint(0);
    gBattlerAttacker = 0; // recoil or poison: the one in front of it
    MonotypeCountFaint(0);
    EXPECT_EQ(GetMonotypeKnockouts(0), 2);
    EXPECT_EQ(GetMonotypeKnockouts(1), 2);
    MonotypeEndTrainerBattle(TRUE);
    EXPECT_EQ(GetMonotypeBeatenBy(0), SPECIES_NOSEPASS); // of equals, the stronger
    EXPECT(IsMonotypeLossTalkWaiting());

    MonotypeResetKnockouts();
    gBattlerAttacker = 1;
    gBattlerPartyIndexes[1] = 0;
    MonotypeCountFaint(0);
    MonotypeEndTrainerBattle(TRUE);
    EXPECT_EQ(GetMonotypeBeatenBy(0), SPECIES_GEODUDE);

    TRAINER_BATTLE_PARAM.opponentA = TRAINER_CALVIN_1; // another fight leaves it alone
    MonotypeEndTrainerBattle(FALSE);
    EXPECT_EQ(GetMonotypeBeatenBy(0), SPECIES_GEODUDE);
    TRAINER_BATTLE_PARAM.opponentA = TRAINER_ROXANNE_1;
    MonotypeEndTrainerBattle(FALSE);
    EXPECT_EQ(GetMonotypeBeatenBy(0), SPECIES_NONE);
    EXPECT(!IsMonotypeLossTalkWaiting());
}

TEST("Monotype: after a lost Gym fight the mentor names a move you have, or his TM, or a level")
{
    u16 moves[] = {MOVE_WATER_GUN, MOVE_TACKLE};

    ResetPokemonStorageSystem();
    ZeroPlayerPartyMons();
    VarSet(VAR_MONOTYPE, TYPE_WATER);
    VarSet(VAR_MONOTYPE_GYM_TIPS, 0);
    CreatePartyMon(0, SPECIES_MUDKIP);
    SetMonMoveSlot(&gParties[B_TRAINER_PLAYER][0], moves[0], 0);
    EXPECT_EQ(BufferMonotypeLossAnswerFor(0, SPECIES_GEODUDE, ABILITY_STURDY), MONOTYPE_ANSWER_PARTY);
    EXPECT_EQ(gSpecialVar_0x8006, MOVE_WATER_GUN);
    // an ability that takes the move is no answer
    EXPECT_NE(BufferMonotypeLossAnswerFor(0, SPECIES_GEODUDE, ABILITY_WATER_ABSORB), MONOTYPE_ANSWER_PARTY);

    // nobody in the party: someone in the PC
    for (u32 i = 0; i < MAX_MON_MOVES; i++)
        SetMonMoveSlot(&gParties[B_TRAINER_PLAYER][0], i == 0 ? moves[1] : MOVE_NONE, i);
    CreatePartyMon(1, SPECIES_PSYDUCK);
    SetMonMoveSlot(&gParties[B_TRAINER_PLAYER][1], moves[0], 0);
    CopyMonToPC(&gParties[B_TRAINER_PLAYER][1]);
    ZeroMonData(&gParties[B_TRAINER_PLAYER][1]);
    EXPECT_EQ(BufferMonotypeLossAnswerFor(0, SPECIES_GEODUDE, ABILITY_STURDY), MONOTYPE_ANSWER_PC);

    // no move anywhere: the TM, while he still has it to give
    ResetPokemonStorageSystem();
    EXPECT_EQ(BufferMonotypeLossAnswerFor(0, SPECIES_GEODUDE, ABILITY_STURDY), MONOTYPE_ANSWER_TM_GIVE);
    EXPECT_EQ(gSpecialVar_0x8005, GetMonotypeGymTm(TYPE_WATER, 0));
    // given: teach it to whoever can learn it
    AddBagItem(gSpecialVar_0x8005, 1);
    VarSet(VAR_MONOTYPE_GYM_TIPS, 1);
    EXPECT_EQ(BufferMonotypeLossAnswerFor(0, SPECIES_GEODUDE, ABILITY_STURDY), MONOTYPE_ANSWER_TM_TEACH);
    ZeroPlayerPartyMons();
    EXPECT_EQ(BufferMonotypeLossAnswerFor(0, SPECIES_GEODUDE, ABILITY_STURDY), MONOTYPE_ANSWER_TRAIN);
    VarSet(VAR_MONOTYPE_GYM_TIPS, 0);
}

TEST("Monotype: after a lost rival fight the mentor names the one that felled yours, after a won one nothing")
{
    bool8 SetUpMonotypeLossTalk(void);
    u16 BufferMonotypeLossFoe(void);
    static const u16 fights[] = {TRAINER_BRENDAN_ROUTE_103_TORCHIC, TRAINER_MAY_RUSTBORO_TORCHIC, TRAINER_BRENDAN_EVER_GRANDE};

    ZeroMonData(&gParties[B_TRAINER_OPPONENT_A][2]);
    CreateMon(&gParties[B_TRAINER_OPPONENT_A][0], SPECIES_GEODUDE, 12, 0, OTID_STRUCT_PLAYER_ID);
    CreateMon(&gParties[B_TRAINER_OPPONENT_A][1], SPECIES_NOSEPASS, 15, 0, OTID_STRUCT_PLAYER_ID);
    gBattleTypeFlags = BATTLE_TYPE_TRAINER;
    gBattlersCount = 2;
    gBattlerPositions[0] = B_POSITION_PLAYER_LEFT;
    gBattlerPositions[1] = B_POSITION_OPPONENT_LEFT;
    VarSet(VAR_MONOTYPE_BEATEN_BY_OTHER, SPECIES_NONE);
    for (u32 i = 0; i < ARRAY_COUNT(fights); i++)
    {
        LoseAndRemember(fights[i], 0); // Geodude, though Nosepass is the stronger
        EXPECT(IsMonotypeLossTalkWaiting());
        EXPECT(SetUpMonotypeLossTalk());
        EXPECT_EQ(gSpecialVar_0x8004, MONOTYPE_MEMORY_RIVAL);
        EXPECT_EQ(BufferMonotypeLossFoe(), 1);
        EXPECT(StringCompare(gStringVar1, COMPOUND_STRING("15")) == 0); // the team's strongest
        EXPECT(StringCompare(gStringVar2, GetSpeciesName(SPECIES_GEODUDE)) == 0);
        WinAgainst(fights[i]);
        EXPECT(!IsMonotypeLossTalkWaiting());
    }
    LoseAndRemember(TRAINER_WALLY_VR_1, 0); // the rival's class, not the rival
    EXPECT(!IsMonotypeLossTalkWaiting());
    MonotypeResetKnockouts(); // lost, and none of theirs felled one
    TRAINER_BATTLE_PARAM.opponentA = TRAINER_MAY_RUSTBORO_TORCHIC;
    MonotypeEndTrainerBattle(TRUE);
    EXPECT(!IsMonotypeLossTalkWaiting());
    gBattlersCount = 0;
}

TEST("Monotype: against the rival the answer is a move you have, a TM in the Bag, the exchange aide, or a level")
{
    ResetPokemonStorageSystem();
    ZeroPlayerPartyMons();
    ClearBag();
    VarSet(VAR_MONOTYPE, TYPE_WATER);
    VarSet(VAR_MONOTYPE_EXCHANGES, 0);
    CreatePartyMon(0, SPECIES_MUDKIP);
    SetMonMoveSlot(&gParties[B_TRAINER_PLAYER][0], MOVE_TACKLE, 0);
    AddBagItem(ITEM_TM_WATER_PULSE, 1);
    EXPECT_EQ(BufferMonotypeLossAnswerFor(MONOTYPE_MEMORY_RIVAL, SPECIES_GEODUDE, ABILITY_STURDY), MONOTYPE_ANSWER_TM_BAG);
    EXPECT_EQ(gSpecialVar_0x8006, MOVE_WATER_PULSE);

    ClearBag(); // nothing to teach, and nothing to give the aide
    EXPECT_EQ(BufferMonotypeLossAnswerFor(MONOTYPE_MEMORY_RIVAL, SPECIES_GEODUDE, ABILITY_STURDY), MONOTYPE_ANSWER_TRAIN);
    for (u32 i = 0; i < 3; i++)
    {
        CreatePartyMon(1, SPECIES_ZIGZAGOON);
        CopyMonToPC(&gParties[B_TRAINER_PLAYER][1]);
        ZeroMonData(&gParties[B_TRAINER_PLAYER][1]);
    }
    EXPECT_EQ(BufferMonotypeLossAnswerFor(MONOTYPE_MEMORY_RIVAL, SPECIES_GEODUDE, ABILITY_STURDY), MONOTYPE_ANSWER_TRADE);
    VarSet(VAR_MONOTYPE_EXCHANGES, 9); // none left
    EXPECT_EQ(BufferMonotypeLossAnswerFor(MONOTYPE_MEMORY_RIVAL, SPECIES_GEODUDE, ABILITY_STURDY), MONOTYPE_ANSWER_TRAIN);

    SetMonMoveSlot(&gParties[B_TRAINER_PLAYER][0], MOVE_WATER_GUN, 0);
    EXPECT_EQ(BufferMonotypeLossAnswerFor(MONOTYPE_MEMORY_RIVAL, SPECIES_GEODUDE, ABILITY_STURDY), MONOTYPE_ANSWER_PARTY);
    VarSet(VAR_MONOTYPE_EXCHANGES, 0);
    ResetPokemonStorageSystem();
}

TEST("Monotype: the level to beat is the Leader's strongest against your type")
{
    const struct Trainer *roxanne = &sGameTrainers[DIFFICULTY_NORMAL][TRAINER_ROXANNE_1];
    enum Species species = SPECIES_NONE;

    VarSet(VAR_MONOTYPE, TYPE_WATER);
    EXPECT_EQ(GetMonotypeGymAceLevel(0, roxanne, &species), 11);
    EXPECT_EQ(species, SPECIES_NOSEPASS);
    VarSet(VAR_MONOTYPE, TYPE_FIRE); // a level higher against Fire
    EXPECT_EQ(GetMonotypeGymAceLevel(0, roxanne, &species), 12);
    VarSet(VAR_MONOTYPE, TYPE_NONE);
}

TEST("Monotype: losing to a boss costs no money, to anyone else it does")
{
    static const u16 bosses[] = {TRAINER_ROXANNE_1, TRAINER_MAY_RUSTBORO_TREECKO, TRAINER_WALLY_VR_1, TRAINER_MAXIE_MOSSDEEP,
                                 TRAINER_TABITHA_MOSSDEEP, TRAINER_SHELLY_WEATHER_INSTITUTE, TRAINER_SIDNEY, TRAINER_WALLACE};
    static const u16 others[] = {TRAINER_CALVIN_1, TRAINER_GRUNT_PETALBURG_WOODS};

    for (u32 i = 0; i < ARRAY_COUNT(bosses); i++)
        EXPECT(IsMonotypeBossClass(sGameTrainers[DIFFICULTY_NORMAL][bosses[i]].trainerClass));
    for (u32 i = 0; i < ARRAY_COUNT(others); i++)
        EXPECT(!IsMonotypeBossClass(sGameTrainers[DIFFICULTY_NORMAL][others[i]].trainerClass));
    gBattleTypeFlags = 0; // a wild battle
    EXPECT(!IsMonotypeBossBattle());
}

TEST("Monotype: every line the mentor says after a loss fits, for every Gym and type")
{
    void BufferMonotypeLossBoss(void);
    extern const u8 Common_Text_LossBoss[], Common_Text_LossFoe[], Common_Text_LossAce[], Common_Text_LossParty[], Common_Text_LossPC[];
    extern const u8 Common_Text_LossTmGive[], Common_Text_LossTmTeach[], Common_Text_LossTrain[], Common_Text_LossAskBack[];
    extern const u8 Common_Text_LossStay[], Common_Text_GymGuideLevel[], Common_Text_LossTmBag[];
    static const u8 *const sTexts[] = {Common_Text_LossFoe, Common_Text_LossAce, Common_Text_LossParty, Common_Text_LossPC,
                                       Common_Text_LossTmGive, Common_Text_LossTmTeach, Common_Text_LossTrain,
                                       Common_Text_LossAskBack, Common_Text_LossStay, Common_Text_GymGuideLevel,
                                       Common_Text_LossTmBag};
    u32 species = SPECIES_NONE, move = MOVE_NONE, speciesWidth = 0, moveWidth = 0;

    for (u32 type = TYPE_NORMAL; type < NUMBER_OF_MON_TYPES; type++)
    {
        if (GetMonotypeMentorName(type) == NULL)
            continue;
        VarSet(VAR_MONOTYPE, type);
        for (gSpecialVar_0x8004 = 0; gSpecialVar_0x8004 < NUM_BADGES; gSpecialVar_0x8004++)
        {
            BufferMonotypeLossBoss();
            EXPECT(TextFits(Common_Text_LossBoss));
        }
    }
    // after the rival: both names, every type
    extern const u8 Common_Text_LossRival[], Common_Text_LossTrade[], Common_Text_LossRivalStay[];
    for (u32 type = TYPE_NORMAL; type < NUMBER_OF_MON_TYPES; type++)
    {
        if (GetMonotypeMentorName(type) == NULL)
            continue;
        VarSet(VAR_MONOTYPE, type);
        for (gSaveBlock2Ptr->playerGender = MALE; gSaveBlock2Ptr->playerGender <= FEMALE; gSaveBlock2Ptr->playerGender++)
        {
            gSpecialVar_0x8004 = MONOTYPE_MEMORY_RIVAL;
            BufferMonotypeLossBoss();
            EXPECT(TextFits(Common_Text_LossRival));
            EXPECT(TextFits(Common_Text_LossRivalStay));
        }
        StringCopy(gStringVar1, gTypesInfo[type].name);
        for (u8 *c = gStringVar1; *c != EOS; c++)
        {
            if (*c >= CHAR_a && *c <= CHAR_z)
                *c -= CHAR_a - CHAR_A;
        }
        EXPECT(TextFits(Common_Text_LossTrade));
    }
    gSaveBlock2Ptr->playerGender = MALE;
    VarSet(VAR_MONOTYPE, TYPE_NONE);
    for (u32 i = 1; i < NUM_SPECIES; i++)
    {
        u32 width = IsSpeciesEnabled(i) ? GetStringWidth(FONT_NORMAL, GetSpeciesName(i), 0) : 0;

        if (width > speciesWidth)
            speciesWidth = width, species = i;
    }
    for (u32 i = 1; i < MOVES_COUNT; i++)
    {
        u32 width = GetStringWidth(FONT_NORMAL, GetMoveName(i), 0);

        if (width > moveWidth)
            moveWidth = width, move = i;
    }
    // The longest names where each line puts them; a line with a level has it in STR_VAR_1.
    for (u32 i = 0; i < ARRAY_COUNT(sTexts); i++)
    {
        bool32 level = sTexts[i] == Common_Text_LossFoe || sTexts[i] == Common_Text_LossAce || sTexts[i] == Common_Text_LossTrain
                    || sTexts[i] == Common_Text_GymGuideLevel;
        bool32 foe = sTexts[i] == Common_Text_LossFoe || sTexts[i] == Common_Text_LossAce;

        StringCopy(gStringVar1, level ? COMPOUND_STRING("100") : GetSpeciesName(species));
        StringCopy(gStringVar2, foe ? GetSpeciesName(species) : GetMoveName(move));
        StringCopy(gStringVar3, COMPOUND_STRING("three"));
        EXPECT(TextFits(sTexts[i]));
    }
}

// BUG-026: a save from before the later Gyms. The bits and places are written as that game did, by number.
TEST("Monotype: what is remembered of each Leader keeps its place in the save, and the later Gyms have places of their own")
{
    static const u16 sLaterVars[] = {0x4055, 0x4056, 0x4059, 0x405B, 0x405C, 0x405F};

    // each Leader's two bits and their record alone, then all the records together
    for (u32 leader = 0; leader < 8; leader++)
    {
        VarSet(0x40A1, 1 << leader);
        for (u32 other = 0; other < 8; other++)
        {
            EXPECT_EQ(GetMonotypeGymTip(other, FALSE), other == leader);
            EXPECT(!GetMonotypeGymTip(other, TRUE));
        }
        VarSet(0x40A1, 1 << (8 + leader));
        for (u32 other = 0; other < 8; other++)
        {
            EXPECT(!GetMonotypeGymTip(other, FALSE));
            EXPECT_EQ(GetMonotypeGymTip(other, TRUE), other == leader);
        }
        VarSet(0x40F7 + leader, SPECIES_GEODUDE + leader);
    }
    for (u32 leader = 0; leader < 8; leader++)
    {
        EXPECT_EQ(GetMonotypeRemembered(leader), SPECIES_GEODUDE + leader);
        EXPECT_EQ(GetMonotypeBeatenBy(leader), SPECIES_GEODUDE + leader);
    }
    for (u32 who = 0; who < 8; who++) // the rival, Maxie, Archie, then the League: one var, counted from 1
    {
        VarSet(0x40FF, (who + 1) << 11 | SPECIES_NOSEPASS);
        for (u32 other = 0; other < 8; other++)
            EXPECT_EQ(GetMonotypeRemembered(MONOTYPE_MEMORY_RIVAL + other), other == who ? SPECIES_NOSEPASS : SPECIES_NONE);
        SetMonotypeRemembered(MONOTYPE_MEMORY_RIVAL + who, SPECIES_ARON);
        EXPECT_EQ(VarGet(0x40FF), (who + 1) << 11 | SPECIES_ARON); // and written the same
    }

    // six later Gyms write theirs
    VarSet(0x40A1, 0xA55A);
    VarSet(0x4052, 0);
    for (u32 i = 0; i < ARRAY_COUNT(sLaterVars); i++)
    {
        u32 leader = MONOTYPE_MEMORY_LATER_GYMS + i;

        VarSet(sLaterVars[i], SPECIES_NONE);
        EXPECT(!GetMonotypeGymTip(leader, FALSE));
        SetMonotypeGymTip(leader, FALSE);
        EXPECT(GetMonotypeGymTip(leader, FALSE));
        EXPECT(!GetMonotypeGymTip(leader, TRUE));
        SetMonotypeGymTip(leader, TRUE);
        EXPECT(GetMonotypeGymTip(leader, TRUE));
        EXPECT_EQ(GetMonotypeRemembered(leader), SPECIES_NONE);
        SetMonotypeRemembered(leader, SPECIES_LAIRON + i);
        EXPECT_EQ(VarGet(sLaterVars[i]), SPECIES_LAIRON + i);
    }
    EXPECT_EQ(VarGet(0x4052), 0x3F3F);
    EXPECT_EQ(VarGet(0x40A1), 0xA55A);
    EXPECT_EQ(VarGet(0x40FF), 8 << 11 | SPECIES_ARON);
    for (u32 leader = 0; leader < 8; leader++)
    {
        EXPECT_EQ(GetMonotypeRemembered(leader), SPECIES_GEODUDE + leader);
        SetMonotypeRemembered(leader, SPECIES_NONE);
        EXPECT_EQ(VarGet(0x40F7 + leader), SPECIES_NONE);
    }
    for (u32 i = 0; i < ARRAY_COUNT(sLaterVars); i++)
    {
        EXPECT_EQ(GetMonotypeRemembered(MONOTYPE_MEMORY_LATER_GYMS + i), SPECIES_LAIRON + i);
        VarSet(sLaterVars[i], 0);
    }
    VarSet(0x4052, 0);
    VarSet(0x40A1, 0);
    VarSet(0x40FF, 0);
}

TEST("Monotype: with a Gym added before Norman a lost fight against a Leader is still theirs")
{
    bool8 SetUpMonotypeLossTalk(void);
    void ClearMonotypeLossTalk(void);
    static const struct MonotypeRoadGym sLongerRoad[] = // the trainers stay as built: Norman is the fifth of them
    {
        {MONOTYPE_MEMORY_ROXANNE, 0}, {MONOTYPE_MEMORY_BRAWLY, 1}, {MONOTYPE_MEMORY_WATTSON, 2}, {MONOTYPE_MEMORY_FLANNERY, 3},
        {MONOTYPE_MEMORY_LATER_GYMS, 4}, {MONOTYPE_MEMORY_NORMAN, 4}, {MONOTYPE_MEMORY_WINONA, 5},
        {MONOTYPE_MEMORY_TATE_AND_LIZA, 6}, {MONOTYPE_MEMORY_JUAN, 7},
    };
    static const enum Species theirs[] = {SPECIES_GEODUDE, SPECIES_NOSEPASS};
    u32 winona = GetMonotypeGymTrainerId(5), fifth = GetMonotypeGymTrainerId(4);

    SetUpRememberedFight(fifth, theirs, ARRAY_COUNT(theirs));
    for (u32 leader = 0; leader < 8; leader++)
        SetMonotypeRemembered(leader, SPECIES_NONE);
    SetMonotypeRemembered(MONOTYPE_MEMORY_LATER_GYMS, SPECIES_NONE);
    gMonotypeTestRoad = sLongerRoad;
    gMonotypeTestRoadGyms = ARRAY_COUNT(sLongerRoad);
    LoseAndRemember(fifth, 1); // the trainer in the new Gym's place
    EXPECT_EQ(GetMonotypeRemembered(MONOTYPE_MEMORY_LATER_GYMS), SPECIES_NOSEPASS);
    EXPECT_EQ(VarGet(VAR_MONOTYPE_BEATEN_BY_9), SPECIES_NOSEPASS);
    EXPECT_EQ(VarGet(VAR_MONOTYPE_BEATEN_BY_5), SPECIES_NONE);
    EXPECT(SetUpMonotypeLossTalk());
    EXPECT_EQ(gSpecialVar_0x8004, MONOTYPE_MEMORY_LATER_GYMS);
    LoseAndRemember(winona, 0); // the one in Norman's place: his number, in the save and for the scripts
    EXPECT_EQ(VarGet(VAR_MONOTYPE_BEATEN_BY_5), SPECIES_GEODUDE);
    EXPECT_EQ(VarGet(VAR_MONOTYPE_BEATEN_BY_6), SPECIES_NONE);
    EXPECT(SetUpMonotypeLossTalk());
    EXPECT_EQ(gSpecialVar_0x8004, MONOTYPE_MEMORY_NORMAN);
    WinAgainst(winona);
    EXPECT_EQ(VarGet(VAR_MONOTYPE_BEATEN_BY_5), SPECIES_NONE);
    EXPECT_EQ(VarGet(VAR_MONOTYPE_BEATEN_BY_9), SPECIES_NOSEPASS);
    gMonotypeTestRoad = NULL;
    VarSet(VAR_MONOTYPE_BEATEN_BY_9, SPECIES_NONE);
    ClearMonotypeLossTalk();
    TRY_FREE_AND_SET_NULL(gBattleStruct);
    gBattlersCount = 0;
}
