// Monotype tests, story and gates: Next Step, Field Moves, story lines, rematches and legends.
#include "monotype_test.h"

// TXT-038: where Prof. Birch names the mentor he also names the menu's QUESTS: no scene of the first hour did.
TEST("Monotype: Prof. Birch names QUESTS in the lab, for every type")
{
    extern const u8 LittlerootTown_ProfessorBirchsLab_EventScript_AgreeToSeeRival[];
    extern const u8 LittlerootTown_ProfessorBirchsLab_EventScript_DeclineSeeingRival[]; // the script after it
    void ScrCmd_typeline(struct ScriptContext *ctx);
    u8 text[400];

    StringCopy(gSaveBlock2Ptr->playerName, COMPOUND_STRING("WWWWWWW"));
    for (u32 type = TYPE_NORMAL; type < NUMBER_OF_MON_TYPES; type++)
    {
        bool32 said = FALSE;

        if (gMonotypeStarters[type][0] == SPECIES_NONE)
            continue;
        VarSet(VAR_MONOTYPE, type);
        // The lines about the type that the scene calls: the byte after each `typeline` is the line's id.
        for (const u8 *script = LittlerootTown_ProfessorBirchsLab_EventScript_AgreeToSeeRival;
             script < LittlerootTown_ProfessorBirchsLab_EventScript_DeclineSeeingRival; script++)
        {
            if (!Script_MatchesCallNative(script, ScrCmd_typeline, TRUE) || !BufferMonotypeStoryLine(script[5]))
                continue;
            StringCopy(text, gStringVar4);
            if (TextContains(text, COMPOUND_STRING("QUESTS")))
            {
                EXPECT(TextFits(text));
                said = TRUE;
            }
        }
        EXPECT(said);
    }
}

// The log counts what is caught; Birch must say that number too, and the milestone as what the reward is for.
TEST("Monotype: Prof. Birch and the quest log give the same count of kinds caught")
{
    extern const u8 EventScript_MonotypeDexRewards_Text[];

    FlagSet(FLAG_SYS_POKEDEX_GET);
    VarSet(VAR_MONOTYPE_DEX_REWARDS, 0);
    for (u32 i = 1; i <= 27; i++)
        GetSetPokedexFlag(i, FLAG_SET_CAUGHT);
    EXPECT_EQ(BufferMonotypeQuestEntry(QUEST_POKEDEX), 3);
    EXPECT(TextContains(gStringVar4, COMPOUND_STRING("Caught: 27 kinds")));
    EXPECT(BufferMonotypeDexReward());
    EXPECT(TextFits(EventScript_MonotypeDexRewards_Text)); // leaves the expanded text in gStringVar4
    EXPECT(TextContains(gStringVar4, COMPOUND_STRING("caught 27")));
    EXPECT(TextContains(gStringVar4, COMPOUND_STRING("reward for 25 kinds")));
}

// The whole story in play order: what Next Step has to say (words of it), then what the player does to end that stage.
#define STAGE_CAVERN 0xF000 // walks into the SEAFLOOR CAVERN (value: the map section)
#define STAGE_ROOM   0xF001 // walks into a room of the LEAGUE (value: the map)

struct StoryStage
{
    const u8 *words;
    u16 done;  // a flag, a variable (set to value), or one of the two above
    u16 value;
};

static const struct StoryStage sStoryStages[] =
{
    {COMPOUND_STRING("BIRCH's child on ROUTE"), FLAG_DEFEATED_RIVAL_ROUTE103},
    {COMPOUND_STRING("Go back to PROF. BIRCH in his LAB"), FLAG_SYS_POKEDEX_GET},
    {COMPOUND_STRING("Your father runs PETALBURG's GYM"), VAR_PETALBURG_CITY_STATE, 2},
    {COMPOUND_STRING("north through PETALBURG WOODS"), FLAG_VISITED_RUSTBORO_CITY},
    {COMPOUND_STRING("Earn your first BADGE"), FLAG_BADGE01_GET},
    // the errand that brings MR. BRINEY home, then his boat
    {COMPOUND_STRING("Walk by ROXANNE's GYM"), VAR_RUSTBORO_CITY_STATE, 2},
    {COMPOUND_STRING("into RUSTURF TUNNEL"), FLAG_RECOVERED_DEVON_GOODS},        // where he is (TXT-015)
    {COMPOUND_STRING("Take DEVON's GOODS"), FLAG_RECEIVED_POKENAV},
    {COMPOUND_STRING("MR. BRINEY will sail you"), FLAG_VISITED_DEWFORD_TOWN},
    {COMPOUND_STRING("Earn your second BADGE"), FLAG_BADGE02_GET},
    {COMPOUND_STRING("deep in GRANITE CAVE"), FLAG_DELIVERED_STEVEN_LETTER},
    {COMPOUND_STRING("sails to SLATEPORT CITY"), FLAG_VISITED_SLATEPORT_CITY},
    {COMPOUND_STRING("Ask DOCK where he is"), FLAG_DOCK_REJECTED_DEVON_GOODS},
    {COMPOUND_STRING("CAPT. STERN is upstairs"), FLAG_DELIVERED_DEVON_GOODS},
    {COMPOUND_STRING("The way north is free"), FLAG_VISITED_MAUVILLE_CITY},
    {COMPOUND_STRING("WALLY stands before the GYM's door"), FLAG_DEFEATED_WALLY_MAUVILLE},
    {COMPOUND_STRING("Earn your third BADGE"), FLAG_BADGE03_GET},
    {COMPOUND_STRING("shuts the road"), FLAG_VISITED_FALLARBOR_TOWN},
    {COMPOUND_STRING("TEAM MAGMA went to METEOR FALLS"), FLAG_MET_ARCHIE_METEOR_FALLS},
    {COMPOUND_STRING("CABLE CAR on ROUTE 112"), FLAG_DEFEATED_EVIL_TEAM_MT_CHIMNEY},
    {COMPOUND_STRING("Follow JAGGED PASS"), FLAG_VISITED_LAVARIDGE_TOWN},
    {COMPOUND_STRING("Earn your fourth BADGE"), FLAG_BADGE04_GET},
    {COMPOUND_STRING("Earn your fifth BADGE"), FLAG_BADGE05_GET},
    {COMPOUND_STRING("ADMIN SHELLY is on"), FLAG_HIDE_ROUTE_119_TEAM_AQUA},      // who to beat, and where (TXT-023)
    {COMPOUND_STRING("The bridge by the INSTITUTE"), FLAG_VISITED_FORTREE_CITY},
    {COMPOUND_STRING("STEVEN, on ROUTE 120"), FLAG_RECEIVED_DEVON_SCOPE},
    {COMPOUND_STRING("STEVEN's DEVON SCOPE"), FLAG_KECLEON_FLED_FORTREE},
    {COMPOUND_STRING("Earn your sixth BADGE"), FLAG_BADGE06_GET},
    {COMPOUND_STRING("climb MT. PYRE to its summit"), FLAG_RECEIVED_RED_OR_BLUE_ORB},
    {COMPOUND_STRING("stop MAXIE on its lowest floor"), FLAG_GROUDON_AWAKENED_MAGMA_HIDEOUT}, // what to do inside (TXT-013)
    {COMPOUND_STRING("north-east of SLATEPORT CITY"), FLAG_MET_TEAM_AQUA_HARBOR},             // where the HARBOR is (TXT-016)
    {COMPOUND_STRING("WAILMER bars the sea"), FLAG_TEAM_AQUA_ESCAPED_IN_SUBMARINE},           // TXT-017
    {COMPOUND_STRING("The sea is open"), FLAG_VISITED_MOSSDEEP_CITY},
    {COMPOUND_STRING("Earn your seventh BADGE"), FLAG_BADGE07_GET},
    {COMPOUND_STRING("raiding the SPACE"), VAR_MOSSDEEP_CITY_STATE, 3},
    {COMPOUND_STRING("STEVEN has something for you"), FLAG_RECEIVED_HM_DIVE},
    // under the sea, up beside the submarine, then on through the cavern (TXT-018)
    {COMPOUND_STRING("beside the sunken sub"), STAGE_CAVERN, MAPSEC_SEAFLOOR_CAVERN},
    {COMPOUND_STRING("ARCHIE is deep in this cave"), FLAG_KYOGRE_ESCAPED_SEAFLOOR_CAVERN},
    // then STEVEN, who alone can take the player to WALLACE (TXT-019)
    {COMPOUND_STRING("come up inside the city"), FLAG_VISITED_SOOTOPOLIS_CITY},
    {COMPOUND_STRING("Talk to STEVEN in SOOTOPOLIS"), FLAG_STEVEN_GUIDES_TO_CAVE_OF_ORIGIN},
    {COMPOUND_STRING("Find WALLACE at the bottom"), FLAG_WALLACE_GOES_TO_SKY_PILLAR},
    {COMPOUND_STRING("THREE TRIALS: 0 of 3"), VAR_MONOTYPE_TRIALS, 1},
    {COMPOUND_STRING("THREE TRIALS: 1 of 3"), VAR_MONOTYPE_TRIALS, 2},
    {COMPOUND_STRING("THREE TRIALS: 2 of 3"), VAR_MONOTYPE_TRIALS, 3},
    {COMPOUND_STRING("WALLACE waits at the SKY PILLAR"), VAR_SOOTOPOLIS_CITY_STATE, 4},
    // the summit's scene ends the climb: the clash is still to be ended in the city
    {COMPOUND_STRING("Climb the SKY PILLAR"), VAR_SKY_PILLAR_STATE, 1},
    {COMPOUND_STRING("The storm is not over"), VAR_SKY_PILLAR_STATE, 3},
    {COMPOUND_STRING("stand by the GYM's"), FLAG_SOOTOPOLIS_ARCHIE_MAXIE_LEAVE},
    {COMPOUND_STRING("WALLACE stands before the GYM's"), FLAG_RECEIVED_HM_WATERFALL},
    {COMPOUND_STRING("Earn your last BADGE"), FLAG_BADGE08_GET},
    {COMPOUND_STRING("Legends faced: 0 of 3"), FLAG_DEFEATED_ORIGIN_LEGEND},
    {COMPOUND_STRING("Legends faced: 1 of 3"), FLAG_DEFEATED_GROUDON},
    {COMPOUND_STRING("Legends faced: 2 of 3"), FLAG_DEFEATED_KYOGRE},
    {COMPOUND_STRING("LEADERS beaten again: 0 of 4"), TRAINER_FLAGS_START + TRAINER_ROXANNE_5},
    {COMPOUND_STRING("LEADERS beaten again: 1 of 4"), TRAINER_FLAGS_START + TRAINER_BRAWLY_5},
    {COMPOUND_STRING("LEADERS beaten again: 2 of 4"), TRAINER_FLAGS_START + TRAINER_WATTSON_5},
    {COMPOUND_STRING("LEADERS beaten again: 3 of 4"), TRAINER_FLAGS_START + TRAINER_FLANNERY_5},
    {COMPOUND_STRING("official at VICTORY ROAD"), FLAG_LEAGUE_GATE_OPEN},
    {COMPOUND_STRING("Cross VICTORY ROAD"), FLAG_HIDE_EVER_GRANDE_CITY_RIVAL},
    {COMPOUND_STRING("Challenge the POKéMON LEAGUE"), STAGE_ROOM, MAP_EVER_GRANDE_CITY_POKEMON_LEAGUE_1F},
    {COMPOUND_STRING("behind the door in\nthis hall"), STAGE_ROOM, MAP_EVER_GRANDE_CITY_SIDNEYS_ROOM},
    {COMPOUND_STRING("Next: SIDNEY"), FLAG_DEFEATED_ELITE_4_SIDNEY},
    {COMPOUND_STRING("Next: PHOEBE"), FLAG_DEFEATED_ELITE_4_PHOEBE},
    {COMPOUND_STRING("Next: GLACIA"), FLAG_DEFEATED_ELITE_4_GLACIA},
    {COMPOUND_STRING("Next: DRAKE"), FLAG_DEFEATED_ELITE_4_DRAKE},
    {COMPOUND_STRING("Next: WALLACE"), FLAG_SYS_GAME_CLEAR},
    // after the credits
    {COMPOUND_STRING("You are the CHAMPION! Your father"), FLAG_RECEIVED_SS_TICKET},
    {COMPOUND_STRING("Your mentor has come"), FLAG_MENTOR_SAID_GOODBYE},
    {COMPOUND_STRING("PROF. BIRCH's study is finished"), FLAG_BIRCH_CLOSED_STUDY},
    {COMPOUND_STRING("WALLY wants a rematch"), TRAINER_FLAGS_START + TRAINER_WALLY_VR_2},
    {COMPOUND_STRING("4 of 8"), TRAINER_FLAGS_START + TRAINER_NORMAN_5},
    {COMPOUND_STRING("5 of 8"), TRAINER_FLAGS_START + TRAINER_WINONA_5},
    {COMPOUND_STRING("6 of 8"), TRAINER_FLAGS_START + TRAINER_TATE_AND_LIZA_5},
    {COMPOUND_STRING("7 of 8"), TRAINER_FLAGS_START + TRAINER_JUAN_5},
    {COMPOUND_STRING("Faced: 3 of 6"), FLAG_DEFEATED_REGIROCK},
    {COMPOUND_STRING("Faced: 4 of 6"), FLAG_DEFEATED_REGICE},
    {COMPOUND_STRING("Faced: 5 of 6"), FLAG_DEFEATED_REGISTEEL},
    {COMPOUND_STRING("top of the SKY PILLAR"), FLAG_DEFEATED_RAYQUAZA},
    {COMPOUND_STRING("STEVEN trains in METEOR FALLS"), FLAG_DEFEATED_METEOR_FALLS_STEVEN},
    {COMPOUND_STRING("Board it at the HARBOR"), FLAG_MET_SCOTT_ON_SS_TIDAL},
    {COMPOUND_STRING("to the BATTLE\nFRONTIER"), FLAG_LANDMARK_BATTLE_FRONTIER},
};

static void SetStoryStage(const struct StoryStage *stage, bool32 done)
{
    if (stage->done == STAGE_CAVERN)
    {
        gMapHeader.regionMapSectionId = done ? stage->value : MAPSEC_NONE;
    }
    else if (stage->done == STAGE_ROOM)
    {
        gSaveBlock1Ptr->location.mapGroup = done ? stage->value >> 8 : MAP_GROUP(MAP_ROUTE101);
        gSaveBlock1Ptr->location.mapNum = done ? stage->value & 0xFF : MAP_NUM(MAP_ROUTE101);
    }
    else if (stage->done >= VARS_START)
    {
        VarSet(stage->done, done ? stage->value : 0);
    }
    else if (done)
    {
        FlagSet(stage->done);
        if (stage->done == FLAG_SYS_GAME_CLEAR) // the credits end at home
            SetStoryStage(&(struct StoryStage){.done = STAGE_ROOM, .value = MAP_LITTLEROOT_TOWN}, TRUE);
    }
    else
    {
        FlagClear(stage->done);
    }
}

// The owner after version 1.0: the player can follow it step by step until the game is beaten completely (TXT-033).
TEST("Monotype: Next Step leads from the lab to the credits and on, with a line of its own for every stage of the story")
{
    u32 shown[ARRAY_COUNT(sStoryStages) + 1]; // each line's sum: two stages must not show the same one
    u32 i, j;

    VarSet(VAR_MONOTYPE, TYPE_FIRE);
    for (i = 0; i < ARRAY_COUNT(sStoryStages); i++)
        SetStoryStage(&sStoryStages[i], FALSE);
    for (i = 0; i <= ARRAY_COUNT(sStoryStages); i++)
    {
        u32 state = BufferMonotypeQuestEntry(QUEST_STORY);

        if (i == ARRAY_COUNT(sStoryStages)) // nothing left: the entry is done, and still says something
        {
            EXPECT_EQ(state, 2);
            EXPECT(TextContains(gStringVar4, COMPOUND_STRING("You have done it all")));
        }
        else
        {
            EXPECT_EQ(state, 1);
            if (!TextContains(gStringVar4, sStoryStages[i].words))
                Test_MgbaPrintf("stage %d wants \"%S\", Next Step is \"%S\"", i, sStoryStages[i].words, gStringVar4);
            EXPECT(TextContains(gStringVar4, sStoryStages[i].words));
        }
        shown[i] = 5381;
        for (j = 0; gStringVar4[j] != EOS; j++)
            shown[i] = shown[i] * 33 + gStringVar4[j];
        for (j = 0; j < i; j++)
            EXPECT_NE(shown[i], shown[j]);
        if (!TextFits(gStringVar4))
            Test_MgbaPrintf("stage %d is too wide: \"%S\"", i, gStringVar4);
        EXPECT(TextFits(gStringVar4));
        if (i < ARRAY_COUNT(sStoryStages))
            SetStoryStage(&sStoryStages[i], TRUE);
    }
    for (i = 0; i < ARRAY_COUNT(sStoryStages); i++)
        SetStoryStage(&sStoryStages[i], FALSE);
}

static void SetFieldMoveHms(bool32 received)
{
    static const u16 flags[] = {FLAG_RECEIVED_HM_CUT, FLAG_RECEIVED_HM_FLASH, FLAG_RECEIVED_HM_ROCK_SMASH, FLAG_RECEIVED_HM_FLY,
                                FLAG_RECEIVED_HM_STRENGTH, FLAG_RECEIVED_HM_SURF, FLAG_RECEIVED_HM_DIVE, FLAG_RECEIVED_HM_WATERFALL};

    for (u32 i = 0; i < ARRAY_COUNT(flags); i++)
    {
        if (received)
            FlagSet(flags[i]);
        else
            FlagClear(flags[i]);
    }
}

TEST("Monotype: Field Moves names the Badge that unlocks each move, as the field asks for it")
{
    static const struct { u8 fieldMove; const u8 *name; } moves[] =
    {
        {FIELD_MOVE_CUT, COMPOUND_STRING("CUT")}, {FIELD_MOVE_FLASH, COMPOUND_STRING("FLASH")},
        {FIELD_MOVE_ROCK_SMASH, COMPOUND_STRING("ROCK SMASH")}, {FIELD_MOVE_FLY, COMPOUND_STRING("FLY")},
        {FIELD_MOVE_STRENGTH, COMPOUND_STRING("STRENGTH")}, {FIELD_MOVE_SURF, COMPOUND_STRING("SURF")},
        {FIELD_MOVE_DIVE, COMPOUND_STRING("DIVE")}, {FIELD_MOVE_WATERFALL, COMPOUND_STRING("WATERFALL")},
    };
    u32 badge[ARRAY_COUNT(moves)], next;
    u8 text[1000], *end;

    for (u32 i = 0; i < ARRAY_COUNT(moves); i++)
    {
        for (badge[i] = 1, SetBadges(1); !IsFieldMoveUnlocked(moves[i].fieldMove); SetBadges(++badge[i]))
            ;
    }
    SetFieldMoveHms(TRUE);
    for (u32 badges = 0; badges < NUM_BADGES; badges++)
    {
        next = NUM_BADGES;
        for (u32 i = 0; i < ARRAY_COUNT(moves); i++)
        {
            if (badge[i] > badges && badge[i] < next)
                next = badge[i];
        }
        SetBadges(badges);
        EXPECT_EQ(BufferMonotypeQuestEntry(QUEST_FIELD_MOVES), 1);
        EXPECT(TextContains(gStringVar4, COMPOUND_STRING("The BADGE alone is enough")));
        EXPECT(!TextContains(gStringVar4, COMPOUND_STRING("HMs to collect"))); // every HM is in the bag
        for (u32 i = 0; i < ARRAY_COUNT(moves); i++)
            EXPECT(TextContains(gStringVar4, moves[i].name)); // each is somewhere: next, working or later
        StringCopy(text, gStringVar4);
        for (end = text; *end != CHAR_NEWLINE; end++) // the first line: the next Badge's moves and no other
            ;
        *end = EOS;
        EXPECT(TextContains(text, COMPOUND_STRING("Next, with BADGE ")));
        EXPECT_EQ(text[StringLength(COMPOUND_STRING("Next, with BADGE "))], CHAR_0 + next);
        for (u32 i = 0; i < ARRAY_COUNT(moves); i++)
            EXPECT_EQ(TextContains(text, moves[i].name), badge[i] == next);
    }
    SetBadges(NUM_BADGES);
    EXPECT_EQ(BufferMonotypeQuestEntry(QUEST_FIELD_MOVES), 2); // all work, every HM is collected
    SetBadges(0);
    SetFieldMoveHms(FALSE);
}

TEST("Monotype: Field Moves says where the HMs within reach are handed over, until they are collected")
{
    SetBadges(0);
    SetFieldMoveHms(FALSE);
    EXPECT_EQ(BufferMonotypeQuestEntry(QUEST_FIELD_MOVES), 1);
    EXPECT(TextContains(gStringVar4, COMPOUND_STRING("in the CUTTER's house in\nRUSTBORO CITY")));
    EXPECT(!TextContains(gStringVar4, COMPOUND_STRING("GRANITE CAVE"))); // a Badge further on
    FlagSet(FLAG_RECEIVED_HM_CUT);
    BufferMonotypeQuestEntry(QUEST_FIELD_MOVES);
    EXPECT(!TextContains(gStringVar4, COMPOUND_STRING("CUTTER")));

    SetBadges(3);
    BufferMonotypeQuestEntry(QUEST_FIELD_MOVES);
    EXPECT(TextContains(gStringVar4, COMPOUND_STRING("GRANITE CAVE")));
    EXPECT(TextContains(gStringVar4, COMPOUND_STRING("MAUVILLE CITY")));
    EXPECT(TextContains(gStringVar4, COMPOUND_STRING("RUSTURF TUNNEL")));
    EXPECT(!TextContains(gStringVar4, COMPOUND_STRING("WALLACE")));

    // Every text fits, and the longest leaves room in gStringVar4 (1000 bytes).
    SetFieldMoveHms(FALSE);
    for (u32 badges = 0; badges <= NUM_BADGES; badges++)
    {
        SetBadges(badges);
        EXPECT_EQ(BufferMonotypeQuestEntry(QUEST_FIELD_MOVES), 1);
        EXPECT_LT(StringLength(gStringVar4), 950);
        if (!TextFits(gStringVar4))
            Test_MgbaPrintf("%d Badges, too wide: \"%S\"", badges, gStringVar4);
        EXPECT(TextFits(gStringVar4));
    }

    // WATTSON before BRAWLY: ROCK SMASH works, FLASH is still the next one.
    SetBadges(3);
    FlagClear(FLAG_BADGE02_GET);
    BufferMonotypeQuestEntry(QUEST_FIELD_MOVES);
    EXPECT(TextContains(gStringVar4, COMPOUND_STRING("Next, with BADGE 2: FLASH.")));
    EXPECT(TextContains(gStringVar4, COMPOUND_STRING("Working now:\nCUT, ROCK SMASH, FLY.")));
    SetBadges(0);
}

// The doors are shut rock with no message (TXT-014): how to open them, until they are open.
TEST("Monotype: LEGENDS says how the sealed ruins open, as long as they are shut")
{
    SetBadges(NUM_BADGES);
    VarSet(VAR_MONOTYPE, TYPE_FIRE);
    FlagClear(FLAG_DEFEATED_REGIROCK);
    FlagClear(FLAG_DEFEATED_REGICE);
    FlagClear(FLAG_DEFEATED_REGISTEEL);
    FlagClear(FLAG_REGI_DOORS_OPENED);
    EXPECT_EQ(BufferMonotypeQuestEntry(QUEST_LEGENDS), 1);
    EXPECT(TextContains(gStringVar4, COMPOUND_STRING("the calm water amid the currents")));
    EXPECT(TextContains(gStringVar4, COMPOUND_STRING("Use DIG at the far wall")));
    EXPECT(TextContains(gStringVar4, COMPOUND_STRING("back wall of the room beyond")));
    FlagSet(FLAG_REGI_DOORS_OPENED);
    BufferMonotypeQuestEntry(QUEST_LEGENDS);
    EXPECT(TextContains(gStringVar4, COMPOUND_STRING("Sealed ruins hide others.")));
    EXPECT(!TextContains(gStringVar4, COMPOUND_STRING("ROUTE 134")));
    FlagClear(FLAG_REGI_DOORS_OPENED);
}

// Players got the MEGA RING and never used it: the stone must be held, and START arms it (TXT-021).
TEST("Monotype: the second trial's last words say how to Mega Evolve the guardian")
{
    extern const u8 Common_Text_TrialDone2[];

    for (enum Type type = TYPE_NORMAL; type < NUMBER_OF_MON_TYPES; type++)
    {
        if (type == TYPE_MYSTERY || type == TYPE_STELLAR)
            continue;
        StringCopy(gStringVar1, GetSpeciesName(GetMonotypeTrialInfo(type, 1, 1)));
        EXPECT(TextFits(Common_Text_TrialDone2));
        EXPECT(TextContains(gStringVar4, COMPOUND_STRING("hold it")));
        EXPECT(TextContains(gStringVar4, COMPOUND_STRING("press START when you pick a move")));
    }
}

// "Set off" read as if it had vanished: the line says where the scene goes on (TXT-022).
TEST("Monotype: the awakened legendary's line says where it went, for every type's legendary")
{
    extern const u8 SkyPillar_Top_Text_RayquazaFlewOff[];

    for (enum Type type = TYPE_NORMAL; type < NUMBER_OF_MON_TYPES; type++)
    {
        if (type == TYPE_MYSTERY || type == TYPE_STELLAR)
            continue;
        StringCopy(gStringVar1, GetSpeciesName(gMonotypeLegendaries[type]));
        EXPECT(TextFits(SkyPillar_Top_Text_RayquazaFlewOff));
        EXPECT(TextContains(gStringVar4, COMPOUND_STRING("for SOOTOPOLIS CITY")));
    }
}

// "That" was the BOTTLE CAP, and players did not know where the DEN is (TXT-020).
TEST("Monotype: a rematch's last words say where the TOTEM DEN is")
{
    extern const u8 Common_Text_GymRematchTomorrow[];

    EXPECT(TextFits(Common_Text_GymRematchTomorrow));
    EXPECT(TextContains(gStringVar4, COMPOUND_STRING("TOTEM DEN on ROUTE 118")));
}

// The Champion, the rival in Rustboro and Wally on Victory Road have a line for every type; Gym Leaders pick by matchup.
TEST("Monotype: a passed trial's message fits the message box, for every type's rewards")
{
    extern const u8 Common_Text_TrialPassed[];

    for (enum Type type = TYPE_NORMAL; type < NUMBER_OF_MON_TYPES; type++)
    {
        if (type == TYPE_MYSTERY || type == TYPE_STELLAR)
            continue;
        for (u32 stage = 0; stage < 3; stage++)
        {
            CopyItemName(GetMonotypeTrialInfo(type, stage, 2), gStringVar2);
            ConvertIntToDecimalStringN(gStringVar3, stage + 1, STR_CONV_MODE_LEFT_ALIGN, 1);
            EXPECT(TextFits(Common_Text_TrialPassed));
        }
    }
}

TEST("Monotype: Steven's gift in Granite Cave is a TM of the player's type")
{
    for (enum Type type = TYPE_NORMAL; type < NUMBER_OF_MON_TYPES; type++)
    {
        if (type == TYPE_MYSTERY || type == TYPE_STELLAR)
            continue;
        VarSet(VAR_MONOTYPE, type);
        BufferMonotypeStevenTm();
        EXPECT_EQ(GetItemPocket(gSpecialVar_0x8005), POCKET_TM_HM);
        EXPECT_EQ(GetMoveType(ItemIdToBattleMoveId(gSpecialVar_0x8005)), type);
    }
    VarSet(VAR_MONOTYPE, TYPE_NONE);
}

bool8 CheckRelicanthWailord(void);

TEST("Monotype: rematch wins are counted, the eighth pays a Gold Bottle Cap once, and the sealed chamber opens with Badge 8")
{
    static const u16 rematches[] = {TRAINER_ROXANNE_5, TRAINER_BRAWLY_5, TRAINER_WATTSON_5, TRAINER_FLANNERY_5,
                                    TRAINER_NORMAN_5, TRAINER_WINONA_5, TRAINER_TATE_AND_LIZA_5, TRAINER_JUAN_5};

    VarSet(VAR_MONOTYPE, TYPE_FIRE);
    FlagClear(FLAG_RECEIVED_GOLD_BOTTLE_CAP);
    CreateMon(&gParties[B_TRAINER_PLAYER][0], SPECIES_TORCHIC, 50, 0, OTID_STRUCT_PLAYER_ID);
    CreateMon(&gParties[B_TRAINER_PLAYER][1], SPECIES_NUMEL, 50, 0, OTID_STRUCT_PLAYER_ID);
    FlagClear(FLAG_BADGE08_GET);
    EXPECT(!CheckRelicanthWailord()); // the Regis wait for the eighth Badge (three of the six legendary spots)
    FlagSet(FLAG_BADGE08_GET);
    EXPECT(CheckRelicanthWailord());
    FlagClear(FLAG_BADGE08_GET);
    FlagSet(FLAG_SYS_GAME_CLEAR);
    for (u32 i = 0; i < ARRAY_COUNT(rematches); i++)
    {
        EXPECT_EQ(CountMonotypeGymRematches(), i);
        EXPECT(!CheckMonotypeAllRematches());
        FlagSet(TRAINER_FLAGS_START + rematches[i]);
    }
    EXPECT(CheckMonotypeAllRematches());
    EXPECT(!CheckMonotypeAllRematches());
    for (u32 i = 0; i < ARRAY_COUNT(rematches); i++)
        FlagClear(TRAINER_FLAGS_START + rematches[i]);
    FlagClear(FLAG_SYS_GAME_CLEAR);
}

TEST("Monotype: every legendary spot holds a Pokémon of the player's type, and three spots plus four rematches open the League")
{
    u32 type, spot;

    for (type = 0; type < NUMBER_OF_MON_TYPES; type++)
    {
        if (type == TYPE_NONE || type == TYPE_MYSTERY || type == TYPE_STELLAR)
            continue;
        for (spot = 0; spot < MONOTYPE_SPOTS; spot++)
        {
            enum Species species = GetMonotypeSpotLegendary(type, spot);

            EXPECT(GetSpeciesType(species, 0) == type || GetSpeciesType(species, 1) == type);
            for (u32 other = 0; other < spot; other++)
                EXPECT_NE(species, GetMonotypeSpotLegendary(type, other));
            EXPECT_NE(species, gMonotypeLegendaries[type]); // the Sky Pillar's
        }
    }
    EXPECT_EQ(GetMonotypeSpotLegendary(TYPE_NONE, MONOTYPE_SPOT_TERRA_CAVE), SPECIES_GROUDON);

    VarSet(VAR_MONOTYPE, TYPE_FIRE);
    EXPECT(!CheckMonotypeLeagueGate());
    FlagSet(FLAG_DEFEATED_ORIGIN_LEGEND);
    FlagSet(FLAG_DEFEATED_GROUDON);
    FlagSet(FLAG_DEFEATED_REGICE);
    EXPECT_EQ(CountMonotypeSpots(), 3);
    EXPECT(!CheckMonotypeLeagueGate()); // the Leaders have not vouched yet
    FlagSet(TRAINER_FLAGS_START + TRAINER_ROXANNE_5);
    FlagSet(TRAINER_FLAGS_START + TRAINER_BRAWLY_5);
    FlagSet(TRAINER_FLAGS_START + TRAINER_NORMAN_5);
    EXPECT(!CheckMonotypeLeagueGate());
    FlagSet(TRAINER_FLAGS_START + TRAINER_JUAN_5);
    EXPECT(CheckMonotypeLeagueGate());
    FlagClear(FLAG_DEFEATED_REGICE);
    EXPECT(!CheckMonotypeLeagueGate());
    FlagSet(FLAG_SYS_GAME_CLEAR);
    EXPECT(CheckMonotypeLeagueGate()); // a Champion from an older save walks through
    FlagClear(FLAG_SYS_GAME_CLEAR);
    VarSet(VAR_MONOTYPE, TYPE_NONE);
    EXPECT(CheckMonotypeLeagueGate()); // no type chosen: Emerald's own League door
}

// MAP-001: the base game tosses a coin for the Mirage Tower at each entry to Route 111. It stands each time until the
// fall (VAR_MIRAGE_TOWER_STATE, set when a fossil is taken), and never after it.
TEST("Monotype: the Mirage Tower stands every time until it falls")
{
    void SetMirageTowerVisibility(void); // a special of Route 111's scripts: no header declares it

    VarSet(VAR_MIRAGE_TOWER_STATE, 0);
    for (u32 entry = 0; entry < 20; entry++)
    {
        FlagClear(FLAG_MIRAGE_TOWER_VISIBLE);
        SetMirageTowerVisibility();
        EXPECT(FlagGet(FLAG_MIRAGE_TOWER_VISIBLE));
    }
    for (u32 state = 1; state <= 3; state++)
    {
        VarSet(VAR_MIRAGE_TOWER_STATE, state);
        FlagSet(FLAG_MIRAGE_TOWER_VISIBLE);
        SetMirageTowerVisibility();
        EXPECT(!FlagGet(FLAG_MIRAGE_TOWER_VISIBLE));
    }
}
