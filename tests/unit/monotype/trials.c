// Monotype tests, the three trials and the mentor's practice fight.
#include "monotype_test.h"

// Trials: each type has three, in order, each with an on-type guardian; the second guards its own Mega Stone.
TEST("Monotype: every type has three trials with on-type guardians, and the second guards its Mega Stone")
{
    for (u32 type = TYPE_NORMAL; type < NUMBER_OF_MON_TYPES; type++)
    {
        if (gMonotypeStarters[type][0] == SPECIES_NONE)
            continue;
        VarSet(VAR_MONOTYPE, type);
        for (u32 stage = 0; stage < MONOTYPE_TRIALS; stage++)
        {
            enum Species species = GetMonotypeTrialInfo(type, stage, 1);
            const struct FormChange *changes = GetSpeciesFormChanges(species);
            bool32 megaWithRelic = FALSE;

            EXPECT(IsMonotypeSpecies(species));
            // A team with only attacks of its own type must be able to hurt the guardian.
            EXPECT_NE(GetTypeModifier(type, GetSpeciesType(species, 0)), UQ_4_12(0.0));
            EXPECT_NE(GetTypeModifier(type, GetSpeciesType(species, 1)), UQ_4_12(0.0));
            for (u32 slot = 0; slot < NUM_ABILITY_SLOTS; slot++)
            {
                enum Ability ability = GetSpeciesAbility(species, slot);
                EXPECT(!(type == TYPE_FIRE && (ability == ABILITY_FLASH_FIRE || ability == ABILITY_WELL_BAKED_BODY)));
                EXPECT(!(type == TYPE_ELECTRIC && (ability == ABILITY_VOLT_ABSORB || ability == ABILITY_MOTOR_DRIVE || ability == ABILITY_LIGHTNING_ROD)));
                EXPECT(!(type == TYPE_WATER && (ability == ABILITY_WATER_ABSORB || ability == ABILITY_STORM_DRAIN || ability == ABILITY_DRY_SKIN)));
                EXPECT(!(type == TYPE_GRASS && ability == ABILITY_SAP_SIPPER));
                EXPECT(!(type == TYPE_GROUND && (ability == ABILITY_LEVITATE || ability == ABILITY_EARTH_EATER)));
            }
            EXPECT_NE(GetMonotypeTrialInfo(type, stage, 0), 0);
            EXPECT_NE(GetMonotypeTrialInfo(type, stage, 2), ITEM_NONE);
            for (u32 i = 0; changes != NULL && changes[i].method != FORM_CHANGE_TERMINATOR; i++)
            {
                if (changes[i].method == FORM_CHANGE_BATTLE_MEGA_EVOLUTION_ITEM && changes[i].param1 == GetMonotypeTrialInfo(type, stage, 2))
                    megaWithRelic = IsMonotypeSpecies(changes[i].targetSpecies); // the Mega keeps the type
            }
            if (stage == 1)
                EXPECT(megaWithRelic);
        }
    }
    VarSet(VAR_MONOTYPE, TYPE_NONE);
}

TEST("Monotype: every trial guardian knows an attack of the player's type, at any level it comes at")
{
    u32 stage = 0, first = 0;

    for (u32 s = 0; s < MONOTYPE_TRIALS; s++) // in parts: all of them at once would pass the test's time limit
    {
        PARAMETRIZE { stage = s; first = 0; }
        PARAMETRIZE { stage = s; first = 7; }
        PARAMETRIZE { stage = s; first = 14; }
    }
    for (u32 i = 0; i < NUM_BADGES; i++)
        FlagSet(gBadgeFlags[i]);
    VarSet(VAR_MONOTYPE_TRIALS, stage);
    ZeroPlayerPartyMons(); // an earlier test's Pokémon would change the average level
    for (u32 type = first; type < first + 7 && type < NUMBER_OF_MON_TYPES; type++)
    {
        if (gMonotypeStarters[type][0] == SPECIES_NONE)
            continue;
        VarSet(VAR_MONOTYPE, type);
        for (u32 level = GetMonotypeTrialInfo(type, stage, 3); level <= 72; level++)
        {
            struct Pokemon *guardian = &gParties[B_TRAINER_OPPONENT_A][0];
            bool32 found = FALSE;

            CreateRandomMon(&gParties[B_TRAINER_PLAYER][0], SPECIES_MAGIKARP, level);
            SetMonotypeTrialBattle();
            EXPECT_EQ(GetMonData(guardian, MON_DATA_LEVEL), level);
            for (u32 i = 0; i < MAX_MON_MOVES; i++)
            {
                enum Move move = GetMonData(guardian, MON_DATA_MOVE1 + i);
                found |= move != MOVE_NONE && GetMoveType(move) == type && !IsBattleMoveStatus(move);
            }
            if (!found)
                Test_MgbaPrintf("%S at %d", GetSpeciesName(GetMonData(guardian, MON_DATA_SPECIES)), level);
            EXPECT(found);
        }
    }
    ZeroPlayerPartyMons();
    ZeroEnemyPartyMons();
    for (u32 i = 0; i < NUM_BADGES; i++)
        FlagClear(gBadgeFlags[i]);
    VarSet(VAR_MONOTYPE_TRIALS, 0);
    VarSet(VAR_MONOTYPE, TYPE_NONE);
}

TEST("Monotype: a trial opens with its badges, on its own map, after the one before it")
{
    VarSet(VAR_MONOTYPE, TYPE_FIRE);
    VarSet(VAR_MONOTYPE_TRIALS, 0);
    gSaveBlock1Ptr->location.mapGroup = MAP_GROUP(MAP_FIERY_PATH);
    gSaveBlock1Ptr->location.mapNum = MAP_NUM(MAP_FIERY_PATH);
    EXPECT(!SetUpMonotypeTrial()); // no badges yet
    FlagSet(FLAG_BADGE01_GET);
    FlagSet(FLAG_BADGE02_GET);
    FlagSet(FLAG_BADGE03_GET);
    EXPECT(SetUpMonotypeTrial());
    EXPECT_EQ(VarGet(VAR_OBJ_GFX_ID_5), SPECIES_TALONFLAME + OBJ_EVENT_MON);
    VarSet(VAR_MONOTYPE_TRIALS, 1);
    EXPECT(!SetUpMonotypeTrial()); // done here; the next is elsewhere and needs badge 5
    VarSet(VAR_MONOTYPE, TYPE_WATER);
    VarSet(VAR_MONOTYPE_TRIALS, 0);
    EXPECT(!SetUpMonotypeTrial()); // Water's first trial is at Meteor Falls
    FlagClear(FLAG_BADGE01_GET);
    FlagClear(FLAG_BADGE02_GET);
    FlagClear(FLAG_BADGE03_GET);
    VarSet(VAR_MONOTYPE, TYPE_NONE);
}

// The mentor's practice fight (TXT-025, src/monotype/practice.c).
static void GivePracticeMon(u32 slot, enum Species species, u32 level)
{
    CreateRandomMon(&gParties[B_TRAINER_PLAYER][slot], species, level);
    CalculatePlayerPartyCount();
}

TEST("Monotype: the practice fight is due once, from the second trial on, with the Mega Ring")
{
    VarSet(VAR_MONOTYPE, TYPE_FIRE);
    VarSet(VAR_MONOTYPE_TRIALS, 1);
    FlagClear(FLAG_MONOTYPE_MEGA_PRACTICE);
    AddBagItem(ITEM_MEGA_RING, 1);
    EXPECT(!IsMonotypeMegaPracticeDue());
    VarSet(VAR_MONOTYPE_TRIALS, 2);
    EXPECT(IsMonotypeMegaPracticeDue());
    VarSet(VAR_MONOTYPE_TRIALS, 3); // a save from before it
    EXPECT(IsMonotypeMegaPracticeDue());
    FlagSet(FLAG_MONOTYPE_MEGA_PRACTICE);
    EXPECT(!IsMonotypeMegaPracticeDue());
    FlagClear(FLAG_MONOTYPE_MEGA_PRACTICE);
    RemoveBagItem(ITEM_MEGA_RING, 1);
    EXPECT(!IsMonotypeMegaPracticeDue());
    VarSet(VAR_MONOTYPE_TRIALS, 0);
    VarSet(VAR_MONOTYPE, TYPE_NONE);
}

TEST("Monotype: the practice party is the guardian with its stone, and the real party comes back as it was")
{
    static EWRAM_DATA struct Pokemon before[PARTY_SIZE];
    u32 hp = 3, status = STATUS1_POISON, pp = 0, item = ITEM_POTION, held, money = 1234;
    struct Pokemon *party = gParties[B_TRAINER_PLAYER];

    VarSet(VAR_MONOTYPE, TYPE_FIRE);
    ZeroPlayerPartyMons();
    GivePracticeMon(0, SPECIES_CHARMANDER, 30);
    GivePracticeMon(1, SPECIES_TORCHIC, 41);
    GivePracticeMon(2, SPECIES_SCOVILLAIN, 40); // the second guardian, not in the lead
    SetMonData(&party[2], MON_DATA_HP, &hp);
    SetMonData(&party[2], MON_DATA_STATUS, &status);
    SetMonData(&party[2], MON_DATA_PP1, &pp);
    SetMonData(&party[2], MON_DATA_HELD_ITEM, &item);
    SetMonData(&party[0], MON_DATA_HP, &hp);
    SetMoney(&gSaveBlock1Ptr->money, money);
    memcpy(before, party, sizeof(before));

    BorrowMonotypePracticeParty();
    EXPECT(IsMonotypePracticeBattle());
    EXPECT_EQ(gPartiesCount[B_TRAINER_PLAYER], 1);
    EXPECT_EQ(GetMonData(&party[0], MON_DATA_PERSONALITY), GetMonData(&before[2], MON_DATA_PERSONALITY));
    EXPECT_EQ(GetMonData(&party[0], MON_DATA_HELD_ITEM), ITEM_SCOVILLAINITE);
    EXPECT_EQ(GetMonData(&party[0], MON_DATA_HP), GetMonData(&party[0], MON_DATA_MAX_HP));
    EXPECT_EQ(GetMonData(&party[0], MON_DATA_STATUS), 0);
    EXPECT_NE(GetMonData(&party[0], MON_DATA_PP1), 0);
    EXPECT_EQ(GetMonData(&gParties[B_TRAINER_OPPONENT_A][0], MON_DATA_LEVEL), 35); // a little below
    EXPECT_EQ(GetMonData(&gParties[B_TRAINER_OPPONENT_A][0], MON_DATA_MOVE1), MOVE_TACKLE);
    EXPECT_EQ(GetMonData(&gParties[B_TRAINER_OPPONENT_A][0], MON_DATA_MOVE2), MOVE_NONE);
    EXPECT(!IsAllowedToUseBag()); // no Ball and no item

    // whatever the fight does to them
    held = ITEM_NONE;
    SetMonData(&party[0], MON_DATA_HP, &hp);
    SetMonData(&party[0], MON_DATA_HELD_ITEM, &held);
    SetMoney(&gSaveBlock1Ptr->money, 999999);
    ReturnMonotypePracticeParty();
    EXPECT(!IsMonotypePracticeBattle());
    EXPECT(IsAllowedToUseBag());
    EXPECT_EQ(gPartiesCount[B_TRAINER_PLAYER], 3);
    EXPECT_EQ(memcmp(before, party, sizeof(before)), 0);
    EXPECT_EQ(GetMoney(&gSaveBlock1Ptr->money), money);
    ZeroPlayerPartyMons();
    ZeroEnemyPartyMons();
    VarSet(VAR_MONOTYPE, TYPE_NONE);
}

TEST("Monotype: the practice fight finds a guardian that went to the PC, and leaves it there as it was")
{
    u8 nickname[] = _("BOXED");
    u8 found[POKEMON_NAME_BUFFER_SIZE];
    struct BoxPokemon *boxed = GetBoxedMonPtr(2, 7);

    ResetPokemonStorageSystem();
    VarSet(VAR_MONOTYPE, TYPE_WATER);
    ZeroPlayerPartyMons();
    for (u32 i = 0; i < PARTY_SIZE; i++)
        GivePracticeMon(i, SPECIES_SQUIRTLE, 30);
    {
        struct Pokemon mon;

        CreateRandomMon(&mon, SPECIES_BARBARACLE, 37);
        SetMonData(&mon, MON_DATA_NICKNAME, nickname);
        *boxed = mon.box;
    }
    BorrowMonotypePracticeParty();
    GetMonData(&gParties[B_TRAINER_PLAYER][0], MON_DATA_NICKNAME, found);
    EXPECT_EQ(StringCompare(found, nickname), 0);
    EXPECT_EQ(GetMonData(&gParties[B_TRAINER_PLAYER][0], MON_DATA_LEVEL), 37);
    EXPECT_EQ(GetMonData(&gParties[B_TRAINER_PLAYER][0], MON_DATA_HELD_ITEM), ITEM_BARBARACITE);
    ReturnMonotypePracticeParty();
    EXPECT_EQ(GetBoxMonData(boxed, MON_DATA_SPECIES), SPECIES_BARBARACLE);
    EXPECT_EQ(GetBoxMonData(boxed, MON_DATA_HELD_ITEM), ITEM_NONE);
    EXPECT_EQ(gPartiesCount[B_TRAINER_PLAYER], PARTY_SIZE);
    ResetPokemonStorageSystem();
    ZeroPlayerPartyMons();
    ZeroEnemyPartyMons();
    VarSet(VAR_MONOTYPE, TYPE_NONE);
}

TEST("Monotype: every type's practice fight has a guardian that can Mega Evolve and a foe it can hit")
{
    u32 type = TYPE_NONE;

    for (u32 i = TYPE_NORMAL; i < NUMBER_OF_MON_TYPES; i++)
        PARAMETRIZE_LABEL("%d", i) { type = i; }
    if (gMonotypeStarters[type][0] != SPECIES_NONE)
    {
        const struct FormChange *changes;
        enum Species guardian, foe;
        bool32 mega = FALSE;

        VarSet(VAR_MONOTYPE, type);
        ZeroPlayerPartyMons();
        BorrowMonotypePracticeParty(); // the guardian was released: one like it stands in
        guardian = GetMonData(&gParties[B_TRAINER_PLAYER][0], MON_DATA_SPECIES);
        foe = GetMonData(&gParties[B_TRAINER_OPPONENT_A][0], MON_DATA_SPECIES);
        EXPECT_EQ(guardian, GetMonotypeTrialInfo(type, 1, 1));
        changes = GetSpeciesFormChanges(guardian);
        for (u32 i = 0; changes != NULL && changes[i].method != FORM_CHANGE_TERMINATOR; i++)
        {
            if (changes[i].method == FORM_CHANGE_BATTLE_MEGA_EVOLUTION_ITEM
             && changes[i].param1 == GetMonData(&gParties[B_TRAINER_PLAYER][0], MON_DATA_HELD_ITEM))
                mega = TRUE;
        }
        EXPECT(mega);
        EXPECT_NE(foe, SPECIES_NONE);
        EXPECT_NE(GetTypeModifier(type, GetSpeciesType(foe, 0)), UQ_4_12(0.0));
        EXPECT_NE(GetTypeModifier(type, GetSpeciesType(foe, 1)), UQ_4_12(0.0));
        // No attack the guardian comes with does nothing to the foe: a player who picks the strongest one must not
        // read "It doesn't affect..." in the fight that is to show the Mega (Psychic's Double-Edge met a Ghost).
        for (u32 i = 0; i < MAX_MON_MOVES; i++)
        {
            enum Move move = GetMonData(&gParties[B_TRAINER_PLAYER][0], MON_DATA_MOVE1 + i);

            if (move != MOVE_NONE && GetMovePower(move) != 0)
            {
                EXPECT_NE(GetTypeModifier(GetMoveType(move), GetSpeciesType(foe, 0)), UQ_4_12(0.0));
                EXPECT_NE(GetTypeModifier(GetMoveType(move), GetSpeciesType(foe, 1)), UQ_4_12(0.0));
            }
        }
        ReturnMonotypePracticeParty();
        ZeroEnemyPartyMons();
        VarSet(VAR_MONOTYPE, TYPE_NONE);
    }
}

TEST("Monotype: every line of the practice fight fits the message box, for every type")
{
    extern const u8 Common_Text_MegaPracticeHow[], Common_Text_MegaPracticeKeep[], Common_Text_MegaPracticeNoHarm[],
                    Common_Text_MegaPracticeOffer[], Common_Text_MegaPracticeLater[];
    static const u8 *const sTexts[] = {Common_Text_MegaPracticeHow, Common_Text_MegaPracticeKeep, Common_Text_MegaPracticeNoHarm,
                                       Common_Text_MegaPracticeOffer, Common_Text_MegaPracticeLater};

    StringCopy(gSaveBlock2Ptr->playerName, COMPOUND_STRING("WWWWWWW"));
    for (u32 type = TYPE_NORMAL; type < NUMBER_OF_MON_TYPES; type++)
    {
        if (gMonotypeStarters[type][0] == SPECIES_NONE)
            continue;
        EXPECT(TextFits(GetMonotypeMentorMegaLine(type, FALSE)));
        EXPECT(TextFits(GetMonotypeMentorMegaLine(type, TRUE)));
        StringCopy(gStringVar1, GetMonotypeMentorName(type));
        StringCopy(gStringVar2, COMPOUND_STRING("WWWWWWWWWW")); // the widest nickname
        CopyItemName(GetMonotypeTrialInfo(type, 1, 2), gStringVar3);
        for (u32 i = 0; i < ARRAY_COUNT(sTexts); i++)
            EXPECT(TextFits(sTexts[i]));
    }
}

// BUG-026: a made-up road with one more Gym between Flannery and Norman.
static const struct MonotypeRoadGym sLongerRoad[] =
{
    {MONOTYPE_MEMORY_ROXANNE, 0}, {MONOTYPE_MEMORY_BRAWLY, 1}, {MONOTYPE_MEMORY_WATTSON, 2}, {MONOTYPE_MEMORY_FLANNERY, 3},
    {MONOTYPE_MEMORY_LATER_GYMS, 4}, {MONOTYPE_MEMORY_NORMAN, 4}, {MONOTYPE_MEMORY_WINONA, 5},
    {MONOTYPE_MEMORY_TATE_AND_LIZA, 6}, {MONOTYPE_MEMORY_JUAN, 7},
};

TEST("Monotype: the trials stay after Wattson, Norman and Tate and Liza when a Gym is added before Norman")
{
    static const u8 sOpensAt[MONOTYPE_TRIALS] = {3, 6, 8}; // 3, 5 and 7 today
    u32 map, species;

    gMonotypeTestRoad = sLongerRoad;
    gMonotypeTestRoadGyms = ARRAY_COUNT(sLongerRoad);
    VarSet(VAR_MONOTYPE, TYPE_FIRE);
    for (u32 stage = 0; stage < MONOTYPE_TRIALS; stage++)
    {
        VarSet(VAR_MONOTYPE_TRIALS, stage);
        EXPECT_EQ(GetMonotypeTrialBadges(stage), sOpensAt[stage]);
        for (u32 badges = 0; badges <= NUM_BADGES; badges++)
        {
            SetBadges(badges);
            EXPECT_EQ(GetMonotypeOpenTrial(&map, &species), badges >= sOpensAt[stage]);
        }
    }
    VarSet(VAR_MONOTYPE_TRIALS, 1); // the quest log says which Badge the next one waits for
    SetBadges(5);
    BufferMonotypeQuestEntry(QUEST_TRIALS);
    EXPECT(TextContains(gStringVar4, COMPOUND_STRING("BADGE number 6")));
    gMonotypeTestRoad = NULL;
    SetBadges(0);
    VarSet(VAR_MONOTYPE_TRIALS, 0);
    VarSet(VAR_MONOTYPE, TYPE_NONE);
}

TEST("Monotype: the road has every Leader once, each in the place of their own Badge")
{
    static const u16 sBadges[] = // by enum MonotypeMemory
    {
        [MONOTYPE_MEMORY_ROXANNE] = FLAG_BADGE01_GET, [MONOTYPE_MEMORY_BRAWLY] = FLAG_BADGE02_GET,
        [MONOTYPE_MEMORY_WATTSON] = FLAG_BADGE03_GET, [MONOTYPE_MEMORY_FLANNERY] = FLAG_BADGE04_GET,
        [MONOTYPE_MEMORY_NORMAN] = FLAG_BADGE05_GET, [MONOTYPE_MEMORY_WINONA] = FLAG_BADGE06_GET,
        [MONOTYPE_MEMORY_TATE_AND_LIZA] = FLAG_BADGE07_GET, [MONOTYPE_MEMORY_JUAN] = FLAG_BADGE08_GET,
    };

    EXPECT_EQ(GetMonotypeRoadGyms(), NUM_BADGES);
    for (u32 leader = 0; leader < ARRAY_COUNT(sBadges); leader++)
    {
        u32 place = GetMonotypeRoadPlace(leader);

        EXPECT_LT(place, NUM_BADGES);
        EXPECT_EQ(gBadgeFlags[place], sBadges[leader]);
        EXPECT_EQ(GetMonotypeMemory(GetMonotypeGymTrainerId(place)), leader);
    }
    for (u32 gym = 0; gym < NUM_BADGES; gym++)
        EXPECT_EQ(GetMonotypeRoadPlace(GetMonotypeRoadLeader(gym)), gym);
    EXPECT_EQ(GetMonotypeRoadPlace(MONOTYPE_MEMORY_RIVAL), NUM_BADGES); // not on it
}
