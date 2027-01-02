// Monotype tests, wild Pokemon: picks by place, levels, DexNav, the ones that walk about.
#include "monotype_test.h"

static enum Species WildSpecies(void)
{
    return GetMonData(&gParties[B_TRAINER_OPPONENT_A][0], MON_DATA_SPECIES);
}

static u32 WildLevel(void)
{
    return GetMonData(&gParties[B_TRAINER_OPPONENT_A][0], MON_DATA_LEVEL);
}

TEST("Monotype: wild picks are raised to their evolution level and evolve as far as their level allows")
{
    ZeroPlayerPartyMons();
    SetMap(MAP_ROUTE119);
    VarSet(VAR_MONOTYPE, TYPE_FLYING);
    CreateMonotypeWildMon(SPECIES_PIDGEY, 25);
    EXPECT_EQ(WildSpecies(), SPECIES_PIDGEOTTO);
    EXPECT_EQ(WildLevel(), 25);
    VarSet(VAR_MONOTYPE, TYPE_STEEL);
    CreateMonotypeWildMon(SPECIES_BLASTOISE, 30);
    EXPECT_EQ(WildSpecies(), SPECIES_BLASTOISE);
    EXPECT_EQ(WildLevel(), 36);
    VarSet(VAR_MONOTYPE, TYPE_DRAGON);
    CreateMonotypeWildMon(SPECIES_SLIGGOO_HISUI, 26);
    EXPECT_EQ(WildLevel(), 30);
    VarSet(VAR_MONOTYPE, TYPE_BUG);
    CreatePartyMon(0, SPECIES_SHELMET);
    CreateMonotypeWildMon(SPECIES_KARRABLAST, 30);
    EXPECT_EQ(WildSpecies(), SPECIES_KARRABLAST);
}

TEST("Monotype: wild levels follow the team, under the next Gym's ace and under the wild one's own evolution")
{
    ZeroPlayerPartyMons();
    for (u32 i = 0; i < NUM_BADGES; i++)
        FlagClear(gBadgeFlags[i]);
    SetMap(MAP_ROUTE101);
    VarSet(VAR_MONOTYPE, TYPE_FIRE);
    CreateWildMon(SPECIES_ZIGZAGOON, 3);
    EXPECT_EQ(WildLevel(), 3); // no team yet
    CreatePartyMon(0, SPECIES_QUILAVA); // Lv20
    CreateWildMon(SPECIES_ZIGZAGOON, 3);
    EXPECT_EQ(WildLevel(), 11); // 18, but 2 under Roxanne's ace
    CreateWildMon(SPECIES_WURMPLE, 3);
    EXPECT_EQ(WildLevel(), 6); // it evolves at 7
    CreateWildMon(SPECIES_ZIGZAGOON, 15);
    EXPECT_EQ(WildLevel(), 15); // only raised
    FlagSet(FLAG_BADGE01_GET);
    CreateWildMon(SPECIES_ZIGZAGOON, 3);
    EXPECT_EQ(WildLevel(), 16); // 18, but 2 under Brawly's ace
    CreateMonotypeWildMon(SPECIES_VULPIX, 3); // an early catch of the type, on its first route
    EXPECT_EQ(WildLevel(), 16);
    CreatePartyMon(0, SPECIES_CHARIZARD);
    SetMonData(&gParties[B_TRAINER_PLAYER][0], MON_DATA_LEVEL, &(u32){80}); // strong enough to meet every cap below
    for (u32 i = 0; i < NUM_BADGES; i++)
        FlagSet(gBadgeFlags[i]);
    CreateWildMon(SPECIES_TAUROS, 3);
    EXPECT_EQ(WildLevel(), 61); // 64, but 2 under the 63 the rule counts for the League
    FlagClear(FLAG_BADGE08_GET);
    CreateWildMon(SPECIES_TAUROS, 3);
    EXPECT_EQ(WildLevel(), 49); // 8 under the 57 the rule counts for Juan
    FlagClear(FLAG_BADGE07_GET);
    FlagClear(FLAG_BADGE06_GET);
    CreateWildMon(SPECIES_TAUROS, 3);
    EXPECT_EQ(WildLevel(), 34); // 8 under Winona's
    FlagClear(FLAG_BADGE05_GET);
    CreateWildMon(SPECIES_TAUROS, 3);
    EXPECT_EQ(WildLevel(), 32); // 2 under Norman's
    for (u32 i = 0; i < NUM_BADGES; i++)
        FlagClear(gBadgeFlags[i]);
    VarSet(VAR_MONOTYPE, TYPE_NONE);
    CreateWildMon(SPECIES_ZIGZAGOON, 3);
    EXPECT_EQ(WildLevel(), 3); // no type, no rule
    ZeroPlayerPartyMons();
}

// The owner, Jan 2, 2027: the gap to the team grows 2 levels a Badge (BAL-051).
TEST("Monotype: wild levels stay within 2 levels a Badge of the party's strongest")
{
    u32 badges = 0, best = 0, expected = 0;
    PARAMETRIZE { badges = 0; best = 10; expected = 8; }  // 2 under before the first Badge
    PARAMETRIZE { badges = 1; best = 15; expected = 13; } // and with one
    PARAMETRIZE { badges = 2; best = 20; expected = 16; } // 4 under
    PARAMETRIZE { badges = 8; best = 60; expected = 44; } // 16 under
    PARAMETRIZE { badges = 8; best = 10; expected = 3; }  // a team not 16 levels up raises nothing

    ZeroPlayerPartyMons();
    for (u32 i = 0; i < NUM_BADGES; i++)
    {
        if (i < badges)
            FlagSet(gBadgeFlags[i]);
        else
            FlagClear(gBadgeFlags[i]);
    }
    SetMap(MAP_ROUTE101);
    VarSet(VAR_MONOTYPE, TYPE_FIRE);
    CreatePartyMon(0, SPECIES_CHARIZARD);
    SetMonData(&gParties[B_TRAINER_PLAYER][0], MON_DATA_LEVEL, &best);
    CreateWildMon(SPECIES_TAUROS, 3);
    EXPECT_EQ(WildLevel(), expected);
    for (u32 i = 0; i < NUM_BADGES; i++)
        FlagClear(gBadgeFlags[i]);
    VarSet(VAR_MONOTYPE, TYPE_NONE);
    ZeroPlayerPartyMons();
}

// The owner, playing 1.0: the opening felt too easy, so the early boost went (BAL-022). No cap either.
TEST("Monotype: a Pokémon below the next Gym's ace with no Badge gets no extra experience")
{
    void ApplyExperienceMultipliers(s32 *expAmount, enum PartySlot expGetterMonId, enum BattlerId faintedBattler);
    s32 without = 100, with = 100;

    for (u32 i = 0; i < NUM_BADGES; i++)
        FlagClear(gBadgeFlags[i]);
    ZeroPlayerPartyMons();
    CreateMon(&gParties[B_TRAINER_PLAYER][0], SPECIES_TORCHIC, 5, 0, OTID_STRUCT_PLAYER_ID);
    gBattleMons[B_BATTLER_1].level = 5;
    VarSet(VAR_MONOTYPE, TYPE_NONE);
    ApplyExperienceMultipliers(&without, PARTY_SLOT_0, B_BATTLER_1);
    VarSet(VAR_MONOTYPE, TYPE_FIRE);
    ApplyExperienceMultipliers(&with, PARTY_SLOT_0, B_BATTLER_1);
    EXPECT_EQ(with, without);
    VarSet(VAR_MONOTYPE, TYPE_NONE);
    ZeroPlayerPartyMons();
}

// How many of 400 tries spawn a pick, and whether each one is a species from the list (after evolving).
static u32 CountPicks(u32 area, u32 level, const u16 *allowed, u32 count)
{
    u32 picks = 0;

    for (u32 n = 0; n < 400; n++)
    {
        if (!TryCreateMonotypeWildMon(area, level))
            continue;
        picks++;
        bool32 found = FALSE;
        for (u32 i = 0; i < count; i++)
            found |= WildSpecies() == allowed[i];
        if (!found)
            EXPECT_EQ(WildSpecies(), SPECIES_NONE); // prints the species
    }
    return picks;
}

TEST("Monotype: wild picks follow the map's place in its gym stretch and the habitat")
{
    static const u16 early[] = {SPECIES_VULPIX, SPECIES_GROWLITHE, SPECIES_NUMEL, SPECIES_TORKOAL};
    u16 picks[MONOTYPE_MAX_MAP_PICKS];
    u32 count, hits;

    ZeroPlayerPartyMons();
    VarSet(VAR_STARTER_MON, 2);
    VarSet(VAR_MONOTYPE, TYPE_FIRE);
    SetMap(MAP_ROUTE101);
    hits = CountPicks(WILD_AREA_LAND, 3, early, ARRAY_COUNT(early));
    EXPECT_GT(hits, 110); // 40% of 400
    EXPECT_LT(hits, 210);
    EXPECT_EQ(CountPicks(WILD_AREA_FISHING, 5, early, ARRAY_COUNT(early)), 0);
    SetMap(MAP_ROUTE112);
    count = GetMonotypeMapPicks(FALSE, picks); // at Lv 10 none of them has evolved yet
    hits = CountPicks(WILD_AREA_LAND, 10, picks, count);
    EXPECT_GT(hits, 110);
    EXPECT_LT(hits, 210);
    SetMap(MAP_BATTLE_FRONTIER_OUTSIDE_WEST);
    EXPECT_EQ(CountPicks(WILD_AREA_LAND, 15, early, ARRAY_COUNT(early)), 0);

    // Water's own: surfing or fishing on Route 119, and other Pokémon in its grass
    VarSet(VAR_MONOTYPE, TYPE_WATER);
    SetMap(MAP_ROUTE119);
    count = GetMonotypeMapPicks(TRUE, picks);
    hits = CountPicks(WILD_AREA_FISHING, 5, picks, count);
    EXPECT_GT(hits, 110);
    EXPECT_LT(hits, 210);
    count = GetMonotypeMapPicks(FALSE, picks);
    hits = CountPicks(WILD_AREA_LAND, 5, picks, count);
    EXPECT_GT(hits, 110);
    EXPECT_LT(hits, 210);
}

// TRUE if some easily reached map of this stretch shows the pick in this habitat.
static bool32 IsPickInStretch(enum Species species, u32 stretch, bool32 water)
{
    for (u32 i = 0; gWildMonHeaders[i].mapGroup != MAP_GROUP(MAP_UNDEFINED); i++)
    {
        const struct WildEncounterTypes *wild = &gWildMonHeaders[i].encounterTypes[0];

        if (GetMonotypeMapSegment(gWildMonHeaders[i].mapGroup, gWildMonHeaders[i].mapNum) != (s32)stretch
         || (water ? wild->waterMonsInfo : wild->landMonsInfo) == NULL)
            continue;
        SetMap((gWildMonHeaders[i].mapGroup << 8) | gWildMonHeaders[i].mapNum);
        // the grass there is behind the water, or gone once the fossil is taken: nothing may hang on it
        if (!water && (gSaveBlock1Ptr->location.mapNum == MAP_NUM(MAP_ROUTE115) || gSaveBlock1Ptr->location.mapNum == MAP_NUM(MAP_ROUTE118))
         && gSaveBlock1Ptr->location.mapGroup == MAP_GROUP(MAP_ROUTE115))
            continue;
        if (IsMonotypeMapPick(species, water))
            return TRUE;
    }
    return FALSE;
}

TEST("Monotype: a stretch shows all its picks, each place has its own mix, and earlier picks come back")
{
    static const u16 pairs[][2] =
    {
        {MAP_GRANITE_CAVE_1F, MAP_GRANITE_CAVE_B1F}, {MAP_ROUTE110, MAP_ROUTE117}, {MAP_ROUTE112, MAP_ROUTE113},
        {MAP_ROUTE113, MAP_ROUTE114}, {MAP_ROUTE119, MAP_ROUTE120}, {MAP_ROUTE121, MAP_ROUTE123},
        {MAP_SKY_PILLAR_1F, MAP_CAVE_OF_ORIGIN_1F}, {MAP_VICTORY_ROAD_1F, MAP_VICTORY_ROAD_B1F},
    };
    u16 a[MONOTYPE_MAX_MAP_PICKS], b[MONOTYPE_MAX_MAP_PICKS];

    VarSet(VAR_STARTER_MON, 0);
    for (u32 type = TYPE_NORMAL; type < NUMBER_OF_MON_TYPES; type++)
    {
        if (!IsValidMonotype(type))
            continue;
        VarSet(VAR_MONOTYPE, type);
        for (u32 row = 0; row < NUM_BADGES; row++)
        {
            for (u32 i = 0; i < MONOTYPE_SEGMENT_PICKS && gMonotypeSegmentMons[type][row][i].species != SPECIES_NONE; i++)
            {
                const struct MonotypeWildPick *pick = &gMonotypeSegmentMons[type][row][i];
                bool32 back = row >= 5; // the last three stretches need not come back

                if (!IsPickInStretch(pick->species, row + 1, pick->waterOnly))
                    EXPECT_EQ(pick->species, SPECIES_NONE); // prints the species
                for (u32 later = row + 2; later <= NUM_BADGES && !back; later++)
                    back = IsPickInStretch(pick->species, later, pick->waterOnly);
                if (!back)
                    EXPECT_EQ(pick->species, SPECIES_NONE);
            }
        }
        for (u32 i = 0; i < ARRAY_COUNT(pairs); i++)
        {
            u32 countA, countB, same = 0;

            SetMap(pairs[i][0]);
            countA = GetMonotypeMapPicks(FALSE, a);
            SetMap(pairs[i][1]);
            countB = GetMonotypeMapPicks(FALSE, b);
            EXPECT_GE(countA, 3);
            EXPECT_LE(countA, 12); // DexNav has 18 rows: some stay for the map's own
            for (u32 j = 0; j < countA; j++)
            {
                for (u32 k = 0; k < countB; k++)
                    same += a[j] == b[k];
            }
            EXPECT(same < countA || same < countB);
        }
    }
}

TEST("Monotype: the kinds added to a type's list are in their stretch, once, and show there")
{
    static const struct { enum Species species; u8 type, stretch; bool8 water; } added[] =
    {
        // had the type already
        {SPECIES_FLAMIGO, TYPE_FIGHTING, 8}, {SPECIES_SNEASEL_HISUI, TYPE_FIGHTING, 8}, {SPECIES_TAUROS_PALDEA_AQUA, TYPE_FIGHTING, 4},
        {SPECIES_SLIGGOO_HISUI, TYPE_STEEL, 6},
        // by their second type
        {SPECIES_PANPOUR, TYPE_FIGHTING, 6}, {SPECIES_PANSAGE, TYPE_FIGHTING, 7}, {SPECIES_FINNEON, TYPE_ICE, 8, TRUE},
        {SPECIES_PATRAT, TYPE_DARK, 4}, {SPECIES_YUNGOOS, TYPE_DARK, 6}, {SPECIES_BASCULIN_RED_STRIPED, TYPE_DARK, 7, TRUE},
        {SPECIES_CHERUBI, TYPE_FAIRY, 4}, {SPECIES_GOSSIFLEUR, TYPE_FAIRY, 6}, {SPECIES_ALOMOMOLA, TYPE_FAIRY, 7, TRUE},
    };

    VarSet(VAR_STARTER_MON, 0);
    for (u32 i = 0; i < ARRAY_COUNT(added); i++)
    {
        u32 times = 0, stretch = 0;

        for (u32 row = 0; row < NUM_BADGES; row++)
        {
            for (u32 j = 0; j < MONOTYPE_SEGMENT_PICKS; j++)
            {
                if (gMonotypeSegmentMons[added[i].type][row][j].species == added[i].species)
                {
                    times++;
                    stretch = row + 1;
                }
            }
        }
        VarSet(VAR_MONOTYPE, added[i].type);
        if (times != 1 || stretch != added[i].stretch || !HasType(added[i].species, added[i].type)
         || !IsPickInStretch(added[i].species, added[i].stretch, added[i].water))
            EXPECT_EQ(added[i].species, SPECIES_NONE); // prints the species
    }
    VarSet(VAR_MONOTYPE, TYPE_NONE);
}

TEST("Monotype: DexNav lists the map's picks by habitat")
{
    u16 picks[MONOTYPE_MAX_MAP_PICKS];

    VarSet(VAR_MONOTYPE, TYPE_WATER);
    VarSet(VAR_STARTER_MON, 2);
    SetMap(MAP_ROUTE119);
    EXPECT_EQ(GetMonotypeMapPicks(TRUE, picks), 2); // one of the stretch's, one from before
    EXPECT_EQ(picks[0], SPECIES_QWILFISH);
    EXPECT(!IsMonotypeMapPick(SPECIES_QWILFISH, FALSE));
    EXPECT(!IsMonotypeMapPick(SPECIES_MUDKIP, FALSE)); // the starter picked
    SetMap(MAP_ROUTE101);
    EXPECT_EQ(GetMonotypeMapPicks(FALSE, picks), 2);
    EXPECT_EQ(picks[0], SPECIES_POLIWAG);
    VarSet(VAR_MONOTYPE, TYPE_FIRE);
    EXPECT_EQ(GetMonotypeMapPicks(FALSE, picks), 4); // each early route shows them all
    EXPECT_EQ(picks[2], SPECIES_NUMEL);
    VarSet(VAR_MONOTYPE, TYPE_DRAGON);
    EXPECT_EQ(GetMonotypeMapPicks(FALSE, picks), 3); // no empty place among them
    EXPECT_EQ(picks[2], SPECIES_DRUDDIGON);
    SetMap(MAP_BATTLE_FRONTIER_OUTSIDE_WEST);
    EXPECT_EQ(GetMonotypeMapPicks(FALSE, picks), 0);
}

TEST("Monotype: the Pokédex offers the DexNav only once it is given, on a map with wild Pokémon")
{
    SetMap(MAP_ROUTE101);
    FlagClear(FLAG_DEXNAV_GET);
    EXPECT(!MonotypeDexNavOpensHere());
    FlagSet(FLAG_DEXNAV_GET);
    EXPECT(MonotypeDexNavOpensHere());
    SetMap(MAP_RUSTBORO_CITY_GYM);
    EXPECT(!MonotypeDexNavOpensHere());
}

TEST("Monotype: the Pokédex's AREA page marks the maps of the type's picks")
{
    static const struct WildPokemonInfo info = {0};
    static const struct WildEncounterTypes grass = {.landMonsInfo = &info};
    static const struct WildEncounterTypes surf = {.waterMonsInfo = &info};
    static const struct WildEncounterTypes rod = {.fishingMonsInfo = &info};

    VarSet(VAR_MONOTYPE, TYPE_WATER);
    VarSet(VAR_STARTER_MON, 2);
    SetMap(MAP_PETALBURG_CITY); // the map asked about, not the one the player is on
    EXPECT(PickOfMap(MAP_ROUTE101, &grass, SPECIES_POLIWAG));
    EXPECT(!PickOfMap(MAP_ROUTE101, &surf, SPECIES_POLIWAG));
    EXPECT(PickOfMap(MAP_ROUTE119, &surf, SPECIES_QWILFISH));
    EXPECT(PickOfMap(MAP_ROUTE119, &rod, SPECIES_QWILFISH));
    EXPECT(!PickOfMap(MAP_ROUTE119, &grass, SPECIES_QWILFISH));
    EXPECT(!PickOfMap(MAP_ROUTE119, &grass, SPECIES_MUDKIP)); // the starter picked has no place
    EXPECT(!PickOfMap(MAP_BATTLE_FRONTIER_OUTSIDE_WEST, &grass, SPECIES_POLIWAG));
    VarSet(VAR_MONOTYPE, TYPE_NONE);
    EXPECT(!PickOfMap(MAP_ROUTE101, &grass, SPECIES_POLIWAG));
}

static u32 CountDexNumbers(const struct WildPokemonInfo *info, u32 slots)
{
    u32 i, j, count = 0;

    for (i = 0; i < slots; i++)
    {
        for (j = 0; j < i && SpeciesToNationalPokedexNum(info->wildPokemon[j].species) != SpeciesToNationalPokedexNum(info->wildPokemon[i].species); j++)
            ;
        count += (j == i);
    }
    return count;
}

TEST("Monotype: every place has 18 different land Pokémon and 5 different surf Pokémon")
{
    bool32 alteringCave = FALSE;

    for (u32 i = 0; gWildMonHeaders[i].mapGroup != MAP_GROUP(MAP_UNDEFINED); i++)
    {
        u32 map = (gWildMonHeaders[i].mapGroup << 8) | gWildMonHeaders[i].mapNum;
        const struct WildPokemonInfo *land = gWildMonHeaders[i].encounterTypes[GetTimeOfDayForEncounters(i, WILD_AREA_LAND)].landMonsInfo;
        const struct WildPokemonInfo *water = gWildMonHeaders[i].encounterTypes[GetTimeOfDayForEncounters(i, WILD_AREA_WATER)].waterMonsInfo;

        // Altering Cave's other sets need Mystery Events; the unused maps can't be reached
        if (map == MAP_CAVE_OF_ORIGIN_UNUSED_RUBY_SAPPHIRE_MAP1 || map == MAP_CAVE_OF_ORIGIN_UNUSED_RUBY_SAPPHIRE_MAP2
         || map == MAP_CAVE_OF_ORIGIN_UNUSED_RUBY_SAPPHIRE_MAP3 || (map == MAP_ALTERING_CAVE && alteringCave))
            continue;
        alteringCave |= (map == MAP_ALTERING_CAVE);
        if (land != NULL)
            EXPECT_EQ(CountDexNumbers(land, NUM_LAND_MONS_ENCOUNTER_SLOTS), 18);
        if (water != NULL)
            EXPECT_EQ(CountDexNumbers(water, NUM_WATER_MONS_ENCOUNTER_SLOTS), 5);
    }
}

TEST("Monotype: a wild Pokemon that walks into you waits while the field is taken")
{
    struct ObjectEvent *player = &gObjectEvents[0], *wild = &gObjectEvents[1];

    memset(gObjectEvents, 0, sizeof(gObjectEvents));
    player->active = player->isPlayer = TRUE;
    player->localId = LOCALID_PLAYER;
    wild->active = TRUE;
    wild->localId = LOCALID_OW_ENCOUNTER_END;
    wild->trainerType = TRAINER_TYPE_OW_WILD_ENCOUNTER;
    wild->warpArrowSpriteId = ROAMER_COUNT + 2; // its kind: an ordinary wild one
    gSpecialVar_LastTalked = LOCALID_NONE;

    LockPlayerFieldControls(); // a dismount from Surf, a warp's exit, another script
    TryTriggerOverworldWildEncounter(wild, player);
    EXPECT_EQ(gSpecialVar_LastTalked, LOCALID_NONE);

    UnlockPlayerFieldControls();
    TryTriggerOverworldWildEncounter(wild, player);
    EXPECT_EQ(gSpecialVar_LastTalked, LOCALID_OW_ENCOUNTER_END);

    ScriptContext_Init();
    UnlockPlayerFieldControls();
    memset(gObjectEvents, 0, sizeof(gObjectEvents));
}

// The walking wild Pokemon on screen after up to two minutes of standing still (they come one at a time).
static u32 WalkingWildAfterWaiting(void)
{
    for (u32 frame = 0; frame < 7200 && GetNumberOfActiveOWEs(OWE_GENERATED) == 0; frame++)
        UpdateOverworldWildEncounter();
    return GetNumberOfActiveOWEs(OWE_GENERATED);
}

TEST("Monotype: a Repel judges a walking wild Pokemon by the map's level, as in the grass, not by the raised one")
{
    struct MapHeader header = gMapHeader;
    struct ObjectEvent *player = &gObjectEvents[0];

    ZeroPlayerPartyMons();
    for (u32 i = 0; i < NUM_BADGES; i++)
        FlagClear(gBadgeFlags[i]);
    VarSet(VAR_MONOTYPE, TYPE_FIRE);
    // Route 101 is Lv2-3, but with a Lv20 in the party its wild ones walk about at Lv6 and more: the Lv5 lead's level is between.
    CreatePartyMon(0, SPECIES_CHARMANDER);
    SetMonData(&gParties[B_TRAINER_PLAYER][0], MON_DATA_LEVEL, &(u32){5});
    CreatePartyMon(1, SPECIES_QUILAVA);

    ResetSpriteData();
    FreeAllSpritePalettes();
    SetMap(MAP_ROUTE101);
    gMapHeader = *Overworld_GetMapHeaderByGroupAndId(MAP_GROUP(MAP_ROUTE101), MAP_NUM(MAP_ROUTE101));
    InitMap();
    memset(gObjectEvents, 0, sizeof(gObjectEvents));
    player->active = player->isPlayer = TRUE;
    player->localId = LOCALID_PLAYER;
    player->currentCoords.x = player->previousCoords.x = 10 + MAP_OFFSET;
    player->currentCoords.y = player->previousCoords.y = 10 + MAP_OFFSET;
    gPlayerAvatar.objectEventId = 0;
    gPlayerAvatar.flags = PLAYER_AVATAR_FLAG_ON_FOOT;
    FlagSet(FLAG_SYS_POKEMON_GET);
    ScriptContext_Init();
    UnlockPlayerFieldControls();

    VarSet(VAR_REPEL_STEP_COUNT, 0);
    EXPECT_EQ(WalkingWildAfterWaiting(), 1);

    // Used with one already about: it leaves at the next step, and no other comes.
    VarSet(VAR_REPEL_STEP_COUNT, 100);
    DespawnAllOverworldWildEncounters(OWE_GENERATED, WILD_CHECK_REPEL);
    EXPECT_EQ(GetNumberOfActiveOWEs(OWE_GENERATED), 0);
    EXPECT_EQ(WalkingWildAfterWaiting(), 0);

    // A lead no higher than the map's own level keeps none away.
    SetMonData(&gParties[B_TRAINER_PLAYER][0], MON_DATA_LEVEL, &(u32){2});
    EXPECT_EQ(WalkingWildAfterWaiting(), 1);
    DespawnAllOverworldWildEncounters(OWE_GENERATED, WILD_CHECK_REPEL);
    EXPECT_EQ(GetNumberOfActiveOWEs(OWE_GENERATED), 1);

    DespawnAllOverworldWildEncounters(OWE_GENERATED, 0);
    VarSet(VAR_REPEL_STEP_COUNT, 0);
    VarSet(VAR_MONOTYPE, TYPE_NONE);
    FlagClear(FLAG_SYS_POKEMON_GET);
    memset(gObjectEvents, 0, sizeof(gObjectEvents));
    gPlayerAvatar.flags = 0;
    gMapHeader = header;
    ResetSpriteData();
    FreeAllSpritePalettes();
    ZeroPlayerPartyMons();
}

// BUG-026: a made-up road with one more Gym, in Norman's stretch, between Flannery and him.
TEST("Monotype: the wild level rule and the pool stay with their Leaders when a Gym is added before Norman")
{
    static const struct MonotypeRoadGym sLongerRoad[] =
    {
        {MONOTYPE_MEMORY_ROXANNE, 0}, {MONOTYPE_MEMORY_BRAWLY, 1}, {MONOTYPE_MEMORY_WATTSON, 2}, {MONOTYPE_MEMORY_FLANNERY, 3},
        {MONOTYPE_MEMORY_LATER_GYMS, 4}, {MONOTYPE_MEMORY_NORMAN, 4}, {MONOTYPE_MEMORY_WINONA, 5},
        {MONOTYPE_MEMORY_TATE_AND_LIZA, 6}, {MONOTYPE_MEMORY_JUAN, 7},
    };
    static const u8 sAces[] = {13, 18, 25, 33, 34, 42, 50, 57, 63}; // sNextAces, which has no row for the new Gym
    u16 *today = Alloc(2 * sizeof(u16) * MONOTYPE_POOL_SIZE), *longer = today + MONOTYPE_POOL_SIZE;

    SetMap(MAP_ROUTE101);
    VarSet(VAR_MONOTYPE, TYPE_FIRE);
    VarSet(VAR_STARTER_MON, 0);
    ZeroPlayerPartyMons();
    CreatePartyMon(0, SPECIES_CHARIZARD);
    SetMonData(&gParties[B_TRAINER_PLAYER][0], MON_DATA_LEVEL, &(u32){80});
    for (u32 badges = 0; badges <= ARRAY_COUNT(sLongerRoad); badges++)
    {
        u32 count, as = badges <= 4 ? badges : badges - 1; // what eight Gyms give for the same Leaders

        gMonotypeTestRoad = NULL;
        count = GetMonotypePool(TYPE_FIRE, as, today);
        gMonotypeTestRoad = sLongerRoad;
        gMonotypeTestRoadGyms = ARRAY_COUNT(sLongerRoad);
        EXPECT_EQ(GetMonotypePool(TYPE_FIRE, badges, longer), count);
        EXPECT_EQ(memcmp(today, longer, count * sizeof(u16)), 0);
        if (badges > NUM_BADGES)
            continue; // (the flags of this build end at eight)
        SetBadges(badges);
        CreateWildMon(SPECIES_TAUROS, 3);
        EXPECT_EQ(WildLevel(), sAces[badges] - (badges >= 6 ? 8 : 2)); // 8 under from Norman's Badge on: 5 today
    }
    gMonotypeTestRoad = NULL;
    Free(today);
    SetBadges(0);
    ZeroPlayerPartyMons();
    VarSet(VAR_MONOTYPE, TYPE_NONE);
}
