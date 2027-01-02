// Monotype tests, the quest log, side and type quests, the totem den.
#include "monotype_test.h"

TEST("Monotype: every quest log entry fits the message box, in every state")
{
    u8 text[1000]; // as long as gStringVar4
    u32 type, badges, quest, i, flag;

    for (type = 0; type < NUMBER_OF_MON_TYPES; type++)
    {
        if (type == TYPE_NONE || type == TYPE_MYSTERY || type == TYPE_STELLAR)
            continue;
        VarSet(VAR_MONOTYPE, type);
        for (badges = 0; badges <= NUM_BADGES; badges++)
        {
            for (i = 0; i < NUM_BADGES; i++)
            {
                if (i < badges)
                    FlagSet(gBadgeFlags[i]);
                else
                    FlagClear(gBadgeFlags[i]);
            }
            // i: everything at its start, then halfway (what these badges allow), then finished.
            for (i = 0; i < 3; i++)
            {
                VarSet(VAR_MONOTYPE_MENTOR, i == 0 ? 0 : i == 1 ? (badges >= 6 ? 4 : badges >= 5 ? 3 : badges >= 2 ? 2 : badges) : 6);
                VarSet(VAR_MONOTYPE_GYM_TIPS, i == 2 ? 0xFFFF : 0);
                i == 2 ? FlagSet(FLAG_MENTOR_SAID_GOODBYE) : FlagClear(FLAG_MENTOR_SAID_GOODBYE);
                i == 2 ? FlagSet(FLAG_KYOGRE_ESCAPED_SEAFLOOR_CAVERN) : FlagClear(FLAG_KYOGRE_ESCAPED_SEAFLOOR_CAVERN);
                i == 2 ? FlagSet(FLAG_HIDE_SOOTOPOLIS_CITY_LEADERS) : FlagClear(FLAG_HIDE_SOOTOPOLIS_CITY_LEADERS);
                VarSet(VAR_MONOTYPE_TRIALS, i == 0 ? 0 : i == 1 ? (badges >= 7 ? 2 : badges >= 5 ? 1 : 0) : 3);
                VarSet(VAR_TRICK_HOUSE_LEVEL, i == 2 ? 8 : 0);
                FlagSet(FLAG_SYS_POKEDEX_GET);
                VarSet(VAR_MONOTYPE_DEX_REWARDS, i == 2 ? 12 : 0);
                if (i == 2)
                {
                    FlagSet(FLAG_MONOTYPE_TYPE_DEX_REWARD);
                    FlagSet(FLAG_DAILY_TOTEM_DEN);
                }
                else
                {
                    FlagClear(FLAG_MONOTYPE_TYPE_DEX_REWARD);
                    FlagClear(FLAG_DAILY_TOTEM_DEN);
                }
                // the six legendary spots: none, the Cave of Origin and the Regis, all
                {
                    static const u16 spots[] = {FLAG_DEFEATED_ORIGIN_LEGEND, FLAG_DEFEATED_REGIROCK, FLAG_DEFEATED_REGICE, FLAG_DEFEATED_REGISTEEL, FLAG_DEFEATED_GROUDON, FLAG_DEFEATED_KYOGRE};
                    for (flag = 0; flag < ARRAY_COUNT(spots); flag++)
                    {
                        if (flag < i * 4)
                            FlagSet(spots[flag]);
                        else
                            FlagClear(spots[flag]);
                    }
                }
                for (quest = QUEST_SIDE; quest < QUEST_SIDE_END; quest++)
                {
                    FlagSet(GetMonotypeQuestFlag(quest, 0));
                    for (flag = 1; flag <= 2; flag++)
                    {
                        if (GetMonotypeQuestFlag(quest, flag) == 0)
                            continue;
                        if (flag <= i)
                            FlagSet(GetMonotypeQuestFlag(quest, flag));
                        else
                            FlagClear(GetMonotypeQuestFlag(quest, flag));
                    }
                }
                for (quest = 0; quest < QUEST_COUNT; quest++)
                {
                    u32 state = BufferMonotypeQuestEntry(quest);

                    if (quest == QUEST_DEN && badges < 3)
                        EXPECT_EQ(state, 0); // the den opens with the third badge
                    else if (quest == QUEST_TRIALS && badges < 3 && i != 2)
                        EXPECT_EQ(state, 0); // no trial yet, and none passed
                    else if (quest == QUEST_LEGENDS && badges < NUM_BADGES)
                        EXPECT_EQ(state, 0); // the legendary spots open with the eighth
                    else if (i == 2 && quest != QUEST_STORY && quest != QUEST_FIELD_MOVES) // (those two have more flags)
                        EXPECT_EQ(state, 2);
                    else
                        EXPECT(state == 1 || state == 3); // open, or a reward is waiting
                    StringCopy(text, gStringVar4);
                    EXPECT(TextFits(text));
                    EXPECT_LT(GetStringWidth(FONT_NORMAL, gStringVar1, 0), 150);
                }
            }
        }
    }
    EXPECT_EQ(BufferMonotypeQuestEntry(QUEST_COUNT), 0);
}

TEST("Monotype: every line about the player's type fits the message box, for every type")
{
    u8 text[1000]; // as long as gStringVar4: Prof. Birch's study runs past 400
    u32 type, line, first = 0;

    PARAMETRIZE { first = 0; } // in thirds: all types at once passes the test's time limit
    PARAMETRIZE { first = 7; }
    PARAMETRIZE { first = 14; }
    StringCopy(gSaveBlock2Ptr->playerName, COMPOUND_STRING("WWWWWWW")); // the longest a line with {PLAYER} can get
    for (type = first; type < min(first + 7, NUMBER_OF_MON_TYPES); type++)
    {
        VarSet(VAR_MONOTYPE, type);
        for (line = 0; line < LINE_COUNT; line++)
        {
            if (type == TYPE_NONE || type == TYPE_MYSTERY || type == TYPE_STELLAR)
            {
                EXPECT(!BufferMonotypeStoryLine(line));
                continue;
            }
            gStringVar3[0] = EOS;
            EXPECT(BufferMonotypeStoryLine(line));
            EXPECT_GT(StringLength(gStringVar3), 2); // every type has one that beats it
            StringCopy(text, gStringVar4);
            EXPECT(TextFits(text));
        }
    }
    EXPECT(!BufferMonotypeStoryLine(LINE_COUNT));
}

TEST("Monotype: the type quests read the party (kinds, a move of another type, Lv. 40, six kinds)")
{
    static const u16 species[PARTY_SIZE] = {SPECIES_TORCHIC, SPECIES_TORCHIC, SPECIES_SLUGMA, SPECIES_NUMEL, SPECIES_VULPIX, SPECIES_GROWLITHE};
    struct Pokemon *party = gParties[B_TRAINER_PLAYER];
    u32 i, move = MOVE_EMBER;
    u8 text[400];

    VarSet(VAR_MONOTYPE, TYPE_FIRE);
    ZeroPlayerPartyMons();
    for (i = 0; i < 3; i++)
    {
        CreateMon(&party[i], species[i], 20, 0, OTID_STRUCT_PLAYER_ID);
        SetMonData(&party[i], MON_DATA_MOVE1, &move);
        move = MOVE_GROWL; // a status move of another type does not count
        SetMonData(&party[i], MON_DATA_MOVE2, &move);
        move = MOVE_NONE;
        SetMonData(&party[i], MON_DATA_MOVE3, &move);
        SetMonData(&party[i], MON_DATA_MOVE4, &move);
        move = MOVE_EMBER;
    }
    gSpecialVar_0x8004 = QUEST_KINDS;
    EXPECT(!CheckMonotypeTypeQuest()); // two Torchic and a Slugma
    gSpecialVar_0x8004 = QUEST_MOVE;
    EXPECT(!CheckMonotypeTypeQuest());
    gSpecialVar_0x8004 = QUEST_LEVEL;
    EXPECT(!CheckMonotypeTypeQuest());
    CreateMon(&party[3], species[3], 40, 0, OTID_STRUCT_PLAYER_ID);
    move = MOVE_ROCK_TOMB;
    SetMonData(&party[3], MON_DATA_MOVE1, &move);
    gSpecialVar_0x8004 = QUEST_KINDS;
    EXPECT(CheckMonotypeTypeQuest());
    gSpecialVar_0x8004 = QUEST_MOVE;
    EXPECT(CheckMonotypeTypeQuest());
    gSpecialVar_0x8004 = QUEST_LEVEL;
    EXPECT(CheckMonotypeTypeQuest());
    CreateMon(&party[4], species[4], 20, 0, OTID_STRUCT_PLAYER_ID);
    CreateMon(&party[5], species[5], 20, 0, OTID_STRUCT_PLAYER_ID);
    gSpecialVar_0x8004 = QUEST_SIX;
    EXPECT(!CheckMonotypeTypeQuest()); // six Pokémon, five kinds
    CreateMon(&party[1], SPECIES_PONYTA, 20, 0, OTID_STRUCT_PLAYER_ID);
    EXPECT(CheckMonotypeTypeQuest());
    // With all four shown, each entry in the log sends the player back for the reward.
    for (i = QUEST_KINDS; i <= QUEST_SIX; i++)
    {
        FlagSet(GetMonotypeQuestFlag(i, 0));
        FlagClear(GetMonotypeQuestFlag(i, 2));
        EXPECT_EQ(BufferMonotypeQuestEntry(i), 3);
        StringCopy(text, gStringVar4);
        EXPECT(TextFits(text));
    }
}

TEST("Monotype: the log says where a reward waits (Pokédex from Prof. Birch, errands that count something)")
{
    static const u8 errands[] = {QUEST_NEW_MAUVILLE, QUEST_SHELL_BELL, QUEST_WINSTRATES};
    u8 text[400];
    u32 i;

    FlagClear(FLAG_SYS_POKEDEX_GET);
    EXPECT_EQ(BufferMonotypeQuestEntry(QUEST_POKEDEX), 0);
    FlagSet(FLAG_SYS_POKEDEX_GET);
    VarSet(VAR_MONOTYPE_DEX_REWARDS, 0);
    for (i = 1; i < 25; i++)
        GetSetPokedexFlag(i, FLAG_SET_CAUGHT);
    EXPECT_EQ(BufferMonotypeQuestEntry(QUEST_POKEDEX), 1); // 24 caught: names the next reward
    StringCopy(text, gStringVar4);
    EXPECT(TextFits(text));
    EXPECT(!BufferMonotypeDexReward());
    GetSetPokedexFlag(25, FLAG_SET_CAUGHT);
    EXPECT_EQ(BufferMonotypeQuestEntry(QUEST_POKEDEX), 3);
    StringCopy(text, gStringVar4);
    EXPECT(TextFits(text));
    EXPECT(BufferMonotypeDexReward());
    EXPECT_EQ(gSpecialVar_0x8008, ITEM_RARE_CANDY);
    VarSet(VAR_MONOTYPE_DEX_REWARDS, 1); // collected: open again until 50
    EXPECT(!BufferMonotypeDexReward());
    EXPECT_EQ(BufferMonotypeQuestEntry(QUEST_POKEDEX), 1);
    VarSet(VAR_MONOTYPE_DEX_REWARDS, 12);
    EXPECT_EQ(BufferMonotypeQuestEntry(QUEST_POKEDEX), 2);
    StringCopy(text, gStringVar4);
    EXPECT(TextFits(text));

    for (i = 0; i < ARRAY_COUNT(errands); i++)
    {
        FlagSet(GetMonotypeQuestFlag(errands[i], 0));
        FlagClear(GetMonotypeQuestFlag(errands[i], 2));
        EXPECT_EQ(BufferMonotypeQuestEntry(errands[i]), 1);
    }
    VarSet(VAR_NEW_MAUVILLE_STATE, 2);
    AddBagItem(ITEM_SHOAL_SALT, 4);
    AddBagItem(ITEM_SHOAL_SHELL, 4);
    FlagSet(TRAINER_FLAGS_START + TRAINER_VICKY);
    for (i = 0; i < ARRAY_COUNT(errands); i++)
    {
        EXPECT_EQ(BufferMonotypeQuestEntry(errands[i]), 3);
        StringCopy(text, gStringVar4);
        EXPECT(TextFits(text));
    }
}

TEST("Monotype: a side quest is not in the log until its NPC gives it")
{
    u32 quest;

    for (quest = QUEST_SIDE; quest < QUEST_SIDE_END; quest++)
    {
        FlagClear(GetMonotypeQuestFlag(quest, 0));
        EXPECT_EQ(BufferMonotypeQuestEntry(quest), 0);
        FlagSet(GetMonotypeQuestFlag(quest, 0));
        EXPECT_NE(BufferMonotypeQuestEntry(quest), 0);
    }
}

TEST("Monotype: the pool (totem den) grows with badges and holds only the type, at any level")
{
    u16 pool[MONOTYPE_POOL_SIZE];
    u32 type, badges, count, last, i;

    VarSet(VAR_STARTER_MON, 0);
    for (type = 0; type < NUMBER_OF_MON_TYPES; type++)
    {
        if (type == TYPE_NONE || type == TYPE_MYSTERY || type == TYPE_STELLAR)
            continue;
        VarSet(VAR_MONOTYPE, type);
        for (last = 0, i = 0; i < MONOTYPE_EARLY_PICKS; i++)
            last += gMonotypeEarlyWildMons[type][i] != SPECIES_NONE;
        EXPECT_EQ(GetMonotypePool(type, 0, pool), last);
        for (badges = 1; badges <= NUM_BADGES; badges++, last = count)
        {
            count = GetMonotypePool(type, badges, pool);
            EXPECT_GT(count, last);
            EXPECT_LE(count, MONOTYPE_POOL_SIZE);
        }
        for (i = 0; i < count; i++)
        {
            enum Species species = CreateMonotypePoolMon(pool[i], 55);

            EXPECT(GetSpeciesType(species, 0) == type || GetSpeciesType(species, 1) == type);
            EXPECT_EQ(GetMonData(&gParties[B_TRAINER_OPPONENT_A][0], MON_DATA_SPECIES), species);
        }
    }
}

TEST("Monotype: the totem den opens at badge 3 with a Pokémon of the type, once a day; the type's picks earn a Master Ball")
{
    u16 pool[MONOTYPE_POOL_SIZE];
    u8 text[400];
    u32 type, badges, day, i, caught, count;

    ZeroPlayerPartyMons(); // wild levels follow the team, and the test before this one may leave one
    VarSet(VAR_STARTER_MON, 0);
    for (i = 0; i < NUM_BADGES; i++)
        FlagClear(gBadgeFlags[i]);
    FlagClear(FLAG_DAILY_TOTEM_DEN);
    FlagClear(FLAG_SYS_GAME_CLEAR);
    for (type = 0; type < NUMBER_OF_MON_TYPES; type++)
    {
        if (type == TYPE_NONE || type == TYPE_MYSTERY || type == TYPE_STELLAR)
            continue;
        VarSet(VAR_MONOTYPE, type);
        EXPECT_EQ(GetMonotypeDenInfo(2, 0, 0), SPECIES_NONE);
        u16 guardians[MONOTYPE_POOL_SIZE];
        u32 banned = 0; // the pool's Pokémon that share a line with one of the type's three trial guardians
        count = GetMonotypePool(type, NUM_BADGES, pool);
        for (i = 0; i < count; i++)
        {
            for (u32 stage = 0; stage < MONOTYPE_TRIALS; stage++)
            {
                if (EvolvesInto(pool[i], GetMonotypeTrialInfo(type, stage, 1)))
                    guardians[banned++] = pool[i];
            }
        }
        for (badges = 3; badges <= NUM_BADGES; badges++)
        {
            for (day = 0; day < 30; day++)
            {
                u32 item = GetMonotypeDenInfo(badges, day, 2);

                count = GetMonotypePool(type, badges, pool);
                for (i = 0; i < count && pool[i] != GetMonotypeDenInfo(badges, day, 0); i++)
                    ;
                EXPECT_LT(i, count); // the totem is from the pool
                for (u32 j = 0; j < banned; j++) // and never a trial's guardian again
                    EXPECT_NE(pool[i], guardians[j]);
                EXPECT(item == ITEM_PP_UP || item == ITEM_RARE_CANDY || item == ITEM_BOTTLE_CAP || (item >= ITEM_LONELY_MINT && item <= ITEM_SERIOUS_MINT));
            }
        }
        // The type's own Pokédex: every pick caught is the Master Ball's goal.
        FlagSet(FLAG_SYS_POKEDEX_GET);
        FlagClear(FLAG_MONOTYPE_TYPE_DEX_REWARD);
        count = GetMonotypeTypeDex(type, &caught);
        EXPECT_GT(count, 15);
        EXPECT_LT(caught, count);
        EXPECT_EQ(BufferMonotypeQuestEntry(QUEST_TYPE_DEX), 1);
        StringCopy(text, gStringVar4);
        EXPECT(TextFits(text));
        count = GetMonotypePool(type, NUM_BADGES, pool);
        for (i = 0; i < count; i++)
            GetSetPokedexFlag(SpeciesToNationalPokedexNum(pool[i]), FLAG_SET_CAUGHT);
        GetSetPokedexFlag(SpeciesToNationalPokedexNum(gMonotypeStarters[type][0]), FLAG_SET_CAUGHT);
        EXPECT(CheckMonotypeTypeDex());
        EXPECT_EQ(BufferMonotypeQuestEntry(QUEST_TYPE_DEX), 3);
        StringCopy(text, gStringVar4);
        EXPECT(TextFits(text));
        FlagSet(FLAG_MONOTYPE_TYPE_DEX_REWARD);
        EXPECT_EQ(BufferMonotypeQuestEntry(QUEST_TYPE_DEX), 2);
    }
    EXPECT_EQ(GetMonotypeDenInfo(3, 0, 1), 24);
    EXPECT_EQ(GetMonotypeDenInfo(8, 0, 1), 46);
    EXPECT_EQ(GetMonotypeDenInfo(3, 0, 3), 0);
    EXPECT_EQ(GetMonotypeDenInfo(7, 0, 3), 2);
    EXPECT_EQ(GetMonotypeDenState(), 0);
    EXPECT(!SetUpMonotypeDen());
    for (i = 0; i < 3; i++)
        FlagSet(gBadgeFlags[i]);
    EXPECT_EQ(GetMonotypeDenState(), 1);
    EXPECT(SetUpMonotypeDen());
    EXPECT_GT(VarGet(VAR_OBJ_GFX_ID_6), OBJ_EVENT_MON);
    EXPECT_EQ(GetMonData(&gParties[B_TRAINER_OPPONENT_A][0], MON_DATA_LEVEL), 24);
    FlagSet(FLAG_DAILY_TOTEM_DEN);
    EXPECT_EQ(GetMonotypeDenState(), 2);
    EXPECT(!SetUpMonotypeDen());
    EXPECT_EQ(BufferMonotypeQuestEntry(QUEST_DEN), 2);
}

TEST("Monotype: the type quest counts Raging Bull as its user's type")
{
    static const struct { u16 species; u8 type; } breeds[] =
    {
        {SPECIES_TAUROS_PALDEA_COMBAT, TYPE_FIGHTING},
        {SPECIES_TAUROS_PALDEA_BLAZE, TYPE_FIRE},
        {SPECIES_TAUROS_PALDEA_AQUA, TYPE_WATER},
    };
    struct Pokemon *mon = &gParties[B_TRAINER_PLAYER][0];

    for (u32 i = 0; i < ARRAY_COUNT(breeds); i++)
    {
        VarSet(VAR_MONOTYPE, breeds[i].type);
        ZeroPlayerPartyMons();
        CreateMon(mon, breeds[i].species, 40, 0, OTID_STRUCT_PLAYER_ID);
        for (u32 j = 0; j < MAX_MON_MOVES; j++)
            SetMonMoveSlot(mon, j == 0 ? MOVE_RAGING_BULL : MOVE_NONE, j);
        gSpecialVar_0x8004 = QUEST_MOVE;
        EXPECT(!CheckMonotypeTypeQuest()); // no attack of another type
        SetMonMoveSlot(mon, MOVE_TACKLE, 1);
        EXPECT(CheckMonotypeTypeQuest());
    }
    ZeroPlayerPartyMons();
}

// BUG-026: the numbers below are a copy of what the game with eight Gyms had written in it, and nothing here asks the
// game for them. Every set of the eight Badges, so also those won out of order.
static u32 CopyOfPool(u32 type, u32 badges, u16 *dst)
{
    static const u16 sFinals[][2] =
    {
        {TYPE_FIGHTING, SPECIES_HAKAMO_O}, {TYPE_FLYING, SPECIES_DRAGONITE}, {TYPE_FLYING, SPECIES_SALAMENCE},
        {TYPE_DARK, SPECIES_TYRANITAR}, {TYPE_STEEL, SPECIES_GOODRA_HISUI},
    };
    u16 all[MONOTYPE_POOL_SIZE + 2];
    u32 count = 0, kinds = 0;

    for (u32 i = 0; i < MONOTYPE_EARLY_PICKS; i++)
        all[count++] = gMonotypeEarlyWildMons[type][i];
    for (u32 row = 0; row < badges; row++)
    {
        for (u32 water = 0; water < 2; water++)
        {
            for (u32 i = 0; i < MONOTYPE_SEGMENT_PICKS; i++)
            {
                if (gMonotypeSegmentMons[type][row][i].waterOnly == water)
                    all[count++] = gMonotypeSegmentMons[type][row][i].species;
            }
        }
    }
    if (badges >= 5)
    {
        all[count++] = gMonotypeStarters[type][1]; // the first was picked
        all[count++] = gMonotypeStarters[type][2];
        for (u32 i = 0; i < MONOTYPE_RARE_PICKS; i++)
            all[count++] = gMonotypeRareMons[type][i];
    }
    for (u32 i = 0; badges == 8 && i < ARRAY_COUNT(sFinals); i++)
    {
        if (sFinals[i][0] == type)
            all[count++] = sFinals[i][1];
    }
    for (u32 i = 0; i < count; i++) // each once, without the empty places
    {
        bool32 known = all[i] == SPECIES_NONE;

        for (u32 j = 0; j < kinds; j++)
            known |= dst[j] == all[i];
        if (!known)
            dst[kinds++] = all[i];
    }
    return kinds;
}

TEST("Monotype: for every set of the eight Badges the trial, the mentor, the wild level, the pool and Next Step are as they were")
{
    static const u8 sTrialsAt[] = {3, 5, 7}, sScenesAt[] = {0, 1, 2, 5, 6, 8}, sAces[] = {13, 18, 25, 33, 34, 42, 50, 57, 63};
    static const u8 *const sSteps[] = // by the first Badge missing, with nothing of that part done
    {
        COMPOUND_STRING("Meet PROF. BIRCH's child"), COMPOUND_STRING("There is trouble in RUSTBORO"), COMPOUND_STRING("MR. STONE's LETTER"),
        COMPOUND_STRING("TEAM MAGMA shuts the road"), COMPOUND_STRING("Earn your fifth BADGE"), COMPOUND_STRING("TEAM AQUA holds the WEATHER"),
        COMPOUND_STRING("First climb MT. PYRE"), COMPOUND_STRING("TEAM MAGMA is raiding"), COMPOUND_STRING("VICTORY ROAD opens once"),
    };
    static const u16 sUndone[] =
    {
        FLAG_DEFEATED_RIVAL_ROUTE103, FLAG_DELIVERED_STEVEN_LETTER, FLAG_VISITED_FALLARBOR_TOWN, FLAG_HIDE_ROUTE_119_TEAM_AQUA,
        FLAG_RECEIVED_RED_OR_BLUE_ORB, FLAG_LEAGUE_GATE_OPEN, FLAG_SYS_GAME_CLEAR,
    };
    u16 *pool = Alloc(2 * sizeof(u16) * MONOTYPE_POOL_SIZE), *copy = pool + MONOTYPE_POOL_SIZE;
    u32 part = 0, map, species;

    for (u32 i = 0; i < 8; i++) // in parts, for the test's time limit
        PARAMETRIZE { part = i; }
    for (u32 i = 0; i < ARRAY_COUNT(sUndone); i++)
        FlagClear(sUndone[i]);
    FlagSet(FLAG_MONOTYPE_MEGA_PRACTICE); // nothing but the Badges decides what the mentor does next
    FlagSet(FLAG_HIDE_SOOTOPOLIS_CITY_LEADERS);
    VarSet(VAR_RUSTBORO_CITY_STATE, 0);
    VarSet(VAR_MOSSDEEP_CITY_STATE, 0);
    VarSet(VAR_MONOTYPE_GYM_TIPS, 0xFFFF);
    VarSet(VAR_STARTER_MON, 0);
    SetMap(MAP_ROUTE101);
    ZeroPlayerPartyMons();
    CreateMon(&gParties[B_TRAINER_PLAYER][0], SPECIES_CHARIZARD, 80, 0, OTID_STRUCT_PLAYER_ID);
    for (u32 set = part * 32; set < part * 32 + 32; set++)
    {
        u32 badges = 0, missing = 0, heard = 0, type = TYPE_NORMAL + set % (NUMBER_OF_MON_TYPES - TYPE_NORMAL), count;

        if (gMonotypeStarters[type][0] == SPECIES_NONE)
            type = TYPE_FIRE;
        VarSet(VAR_MONOTYPE, type);
        for (u32 i = 0; i < 8; i++)
        {
            (set >> i) & 1 ? FlagSet(gBadgeFlags[i]) : FlagClear(gBadgeFlags[i]);
            badges += (set >> i) & 1;
        }
        while ((set >> missing) & 1)
            missing++;

        for (u32 stage = 0; stage < 3; stage++)
        {
            VarSet(VAR_MONOTYPE_TRIALS, stage);
            EXPECT_EQ(GetMonotypeOpenTrial(&map, &species), badges >= sTrialsAt[stage]);
        }

        while (heard < 6 && badges >= sScenesAt[heard])
            heard++;
        for (u32 seen = 0; seen <= heard; seen++) // the visits a player with these Badges can have behind them
        {
            VarSet(VAR_MONOTYPE_MENTOR, seen);
            for (gSpecialVar_0x8004 = 0; gSpecialVar_0x8004 < 6; gSpecialVar_0x8004++)
                EXPECT_EQ(SetUpMonotypeMentor(), seen < heard && gSpecialVar_0x8004 == heard - 1);
        }
        // What the log says of the next one, all those heard (VAR_MONOTYPE_MENTOR is `heard` now).
        VarSet(VAR_MONOTYPE_TRIALS, 3);
        FlagSet(FLAG_KYOGRE_ESCAPED_SEAFLOOR_CAVERN);
        BufferMonotypeQuestEntry(QUEST_MENTOR);
        EXPECT(TextContains(gStringVar4, badges == 2 || badges == 4 || badges == 6 ? COMPOUND_STRING("will phone you once you")
                                       : badges == 3 ? COMPOUND_STRING("in PETALBURG CITY's\lPOKéMON CENTER, with advice\lbefore NORMAN.")
                                       : badges == 8 ? COMPOUND_STRING("will be in LITTLEROOT") : COMPOUND_STRING("rival's fight and a gift.")));
        VarSet(VAR_MONOTYPE_TRIALS, 1);
        BufferMonotypeQuestEntry(QUEST_MENTOR);
        EXPECT_EQ(TextContains(gStringVar4, COMPOUND_STRING("your second trial")), badges >= 5);
        FlagClear(FLAG_KYOGRE_ESCAPED_SEAFLOOR_CAVERN);
        BufferMonotypeQuestEntry(QUEST_MENTOR);
        EXPECT_EQ(TextContains(gStringVar4, COMPOUND_STRING("will be on SOOTOPOLIS")), badges == 7);

        CreateWildMon(SPECIES_TAUROS, 3);
        EXPECT_EQ(GetMonData(&gParties[B_TRAINER_OPPONENT_A][0], MON_DATA_LEVEL), sAces[badges] - (badges >= 5 && badges < 8 ? 8 : 2));

        count = CopyOfPool(type, badges, copy);
        EXPECT_EQ(GetMonotypePool(type, badges, pool), count);
        EXPECT_EQ(memcmp(pool, copy, count * sizeof(u16)), 0);

        BufferMonotypeQuestEntry(QUEST_STORY);
        EXPECT(TextContains(gStringVar4, sSteps[missing]));
    }
    Free(pool);
    SetBadges(0);
    FlagClear(FLAG_MONOTYPE_MEGA_PRACTICE);
    VarSet(VAR_MONOTYPE_GYM_TIPS, 0);
    VarSet(VAR_MONOTYPE_MENTOR, 0);
    VarSet(VAR_MONOTYPE_TRIALS, 0);
    VarSet(VAR_MONOTYPE, TYPE_NONE);
    ZeroPlayerPartyMons();
}
