#include "global.h"
#include "battle.h"
#include "battle_anim.h"
#include "event_data.h"
#include "field_move.h"
#include "field_player_avatar.h"
#include "item.h"
#include "item_use.h"
#include "move_relearner.h"
#include "pokemon_storage_system.h"
#include "pokedex.h"
#include "string_util.h"
#include "constants/monotype_quests.h"
#include "constants/monotype_lines.h"
#include "text.h"
#include "constants/event_objects.h"
#include "shop_criteria.h"
#include "monotype.h"
#include "monotype_sim.h"
#include "party_menu.h"
#include "monotype_party_grid.h"
#include "monotype_marks.h"
#include "constants/map_types.h"
#include "constants/trade.h"
#include "battle_gimmick.h"
#include "field_effect.h"
#include "battle_setup.h"
#include "battle_transition.h"
#include "trainer_slide.h"
#include "battle_ai_main.h"
#include "constants/battle_ai.h"
#include "data.h"
#include "trainer_util.h"
#include "constants/opponents.h"
#include "money.h"
#include "test/overworld_script.h"
#include "wild_encounter.h"
#include "wild_encounter_ow.h"
#include "overworld.h"
#include "region_map.h"
#include "fieldmap.h"
#include "script.h"
#include "constants/trainer_types.h"
#include "constants/regions.h"
#include "test/test.h"
#include "battle_gfx_sfx_util.h"
#include "decompress.h"
#include "malloc.h"
#include "palette.h"
#include "constants/rgb.h"
#include "util.h"

static bool32 HasType(enum Species species, enum Type type)
{
    return GetSpeciesType(species, 0) == type || GetSpeciesType(species, 1) == type;
}

// Region-locked evolutions (e.g. Cubone into Alolan Marowak) can't happen in Hoenn.
static bool32 IsRegionLocked(const struct Evolution *evolution)
{
    for (u32 i = 0; evolution->params != NULL && evolution->params[i].condition != CONDITIONS_END; i++)
    {
        if (evolution->params[i].condition == IF_REGION && evolution->params[i].arg1 != REGION_HOENN)
            return TRUE;
    }
    return FALSE;
}

// The first Pokémon in the evolution line that lacks the type, or SPECIES_NONE.
static enum Species FindSpeciesWithoutType(enum Species species, enum Type type)
{
    const struct Evolution *evolutions = GetSpeciesEvolutions(species);

    if (!HasType(species, type))
        return species;
    for (u32 i = 0; evolutions != NULL && evolutions[i].method != EVOLUTIONS_END; i++)
    {
        if (evolutions[i].method == EVO_NONE || IsRegionLocked(&evolutions[i])) // EVO_NONE: placeholders like totem forms
            continue;
        enum Species found = FindSpeciesWithoutType(evolutions[i].targetSpecies, type);
        if (found != SPECIES_NONE)
            return found;
    }
    return SPECIES_NONE;
}

// against: a type its damaging move must not be useless against (TYPE_NONE: any)
static bool32 KnowsDamagingMoveAgainst(enum Species species, u32 level, enum Type against)
{
    struct Pokemon mon;

    CreateMon(&mon, species, level, 0, OTID_STRUCT_PLAYER_ID);
    GiveMonInitialMoveset(&mon);
    for (u32 i = 0; i < MAX_MON_MOVES; i++)
    {
        enum Move move = GetMonData(&mon, MON_DATA_MOVE1 + i);
        if (move != MOVE_NONE && GetMoveCategory(move) != DAMAGE_CATEGORY_STATUS
         && (against == TYPE_NONE || GetTypeModifier(GetMoveType(move), against) != UQ_4_12(0.0)))
            return TRUE;
    }
    return FALSE;
}

static bool32 KnowsDamagingMove(enum Species species, u32 level)
{
    return KnowsDamagingMoveAgainst(species, level, TYPE_NONE);
}

// CreateMon leaves HP at 0, so this also calculates stats.
static void CreatePartyMon(u32 slot, enum Species species)
{
    CreateMon(&gParties[B_TRAINER_PLAYER][slot], species, 20, 0, OTID_STRUCT_PLAYER_ID);
    CalculateMonStats(&gParties[B_TRAINER_PLAYER][slot]);
    CalculatePlayerPartyCount();
}

static bool32 IsValidMonotype(enum Type type)
{
    return type != TYPE_NONE && type != TYPE_MYSTERY && type != TYPE_STELLAR;
}

// Starters and early mons must never evolve out of the party.
TEST("Every monotype starter and early wild mon line keeps its type, and every legendary has it")
{
    for (enum Type type = TYPE_NONE + 1; type < NUMBER_OF_MON_TYPES; type++)
    {
        if (!IsValidMonotype(type))
            continue;
        for (u32 i = 0; i < 3; i++)
            EXPECT_EQ(FindSpeciesWithoutType(gMonotypeStarters[type][i], type), SPECIES_NONE);
        EXPECT_NE(gMonotypeEarlyWildMons[type][1], SPECIES_NONE); // two at least: the in-game trades ask for them
        for (u32 i = 0; i < MONOTYPE_EARLY_PICKS; i++)
        {
            if (gMonotypeEarlyWildMons[type][i] != SPECIES_NONE)
                EXPECT_EQ(FindSpeciesWithoutType(gMonotypeEarlyWildMons[type][i], type), SPECIES_NONE);
        }
        EXPECT(HasType(gMonotypeLegendaries[type], type));
    }
}

// Route 102's trainers can't be walked round: Allen's Normal types and Calvin's Dark Poochyena.
TEST("Monotype starters can hurt Normal and Dark types at Lv5")
{
    for (enum Type type = TYPE_NONE + 1; type < NUMBER_OF_MON_TYPES; type++)
    {
        if (!IsValidMonotype(type))
            continue;
        for (u32 i = 0; i < 3; i++)
        {
            if (!KnowsDamagingMoveAgainst(gMonotypeStarters[type][i], 5, TYPE_NORMAL)
             || !KnowsDamagingMoveAgainst(gMonotypeStarters[type][i], 5, TYPE_DARK))
                EXPECT_EQ(gMonotypeStarters[type][i], SPECIES_NONE); // prints the species
        }
    }
}

TEST("Monotype starters know a damaging move at Lv5, and early wild mons at Lv2")
{
    for (enum Type type = TYPE_NONE + 1; type < NUMBER_OF_MON_TYPES; type++)
    {
        if (!IsValidMonotype(type))
            continue;
        for (u32 i = 0; i < 3; i++)
        {
            if (!KnowsDamagingMove(gMonotypeStarters[type][i], 5))
                EXPECT_EQ(gMonotypeStarters[type][i], SPECIES_NONE); // prints the species
        }
        for (u32 i = 0; i < MONOTYPE_EARLY_PICKS; i++)
        {
            if (gMonotypeEarlyWildMons[type][i] != SPECIES_NONE && !KnowsDamagingMove(gMonotypeEarlyWildMons[type][i], 2))
                EXPECT_EQ(gMonotypeEarlyWildMons[type][i], SPECIES_NONE);
        }
    }
}

// Multi-hit moves count as 3 hits (S6).
static u32 EffectivePower(enum Move move)
{
    if (IsMultiHitMove(move))
        return GetMovePower(move) * 3;
    return GetMovePower(move) * max(1, GetMoveStrikeCount(move));
}

static bool32 IsStabAttack(enum Move move, enum Type type, u32 minPower)
{
    return GetMoveType(move) == type && GetMoveCategory(move) != DAMAGE_CATEGORY_STATUS && EffectivePower(move) >= minPower;
}

// Does the line, evolving by level and keeping the type, get such a move by this level,
// by level-up (with the relearner) or from a TM sold with this many badges?
static bool32 LineGetsStabAttack(enum Species species, enum Type type, u32 minPower, u32 level, u32 badges)
{
    const struct LevelUpMove *learnset = GetSpeciesLevelUpLearnset(species);
    const struct Evolution *evolutions = GetSpeciesEvolutions(species);

    for (u32 i = 0; learnset[i].move != LEVEL_UP_MOVE_END; i++)
    {
        if (learnset[i].level <= level && IsStabAttack(learnset[i].move, type, minPower))
            return TRUE;
    }
    for (u32 i = 1; i <= gTMsForSaleByBadges[badges]; i++)
    {
        if (IsStabAttack(GetTMHMMoveId(i), type, minPower) && CanLearnTeachableMove(species, GetTMHMMoveId(i)))
            return TRUE;
    }
    for (u32 i = 0; evolutions != NULL && evolutions[i].method != EVOLUTIONS_END; i++)
    {
        if (evolutions[i].method == EVO_LEVEL && evolutions[i].param <= level && HasType(evolutions[i].targetSpecies, type)
         && LineGetsStabAttack(evolutions[i].targetSpecies, type, minPower, level, badges))
            return TRUE;
    }
    return FALSE;
}

// S6 STAB rule: a damaging move of the type by Lv10, and one with 75+ power by gym 4 (Lv29, 3 badges).
TEST("Monotype: every starter and early wild mon line gets attacks of its type in time")
{
    for (enum Type type = TYPE_NONE + 1; type < NUMBER_OF_MON_TYPES; type++)
    {
        if (!IsValidMonotype(type))
            continue;
        for (u32 i = 0; i < 3 + MONOTYPE_EARLY_PICKS; i++)
        {
            enum Species species = i < 3 ? gMonotypeStarters[type][i] : gMonotypeEarlyWildMons[type][i - 3];
            if (species == SPECIES_NONE)
                continue;
            if (!LineGetsStabAttack(species, type, 1, 10, 0) || !LineGetsStabAttack(species, type, 75, 29, 3))
                EXPECT_EQ(species, SPECIES_NONE); // prints the species
        }
    }
}

// S7. Approved exception: Scyther leaves Flying only with a Metal Coat or Black Augurite.
TEST("Monotype: every segment pick and rare keeps its type, and every segment has a pick")
{
    for (enum Type type = TYPE_NONE + 1; type < NUMBER_OF_MON_TYPES; type++)
    {
        if (!IsValidMonotype(type))
            continue;
        for (u32 segment = 0; segment < NUM_BADGES; segment++)
        {
            EXPECT_NE(gMonotypeSegmentMons[type][segment][0].species, SPECIES_NONE);
            for (u32 i = 0; i < MONOTYPE_SEGMENT_PICKS; i++)
            {
                enum Species species = gMonotypeSegmentMons[type][segment][i].species;
                if (species != SPECIES_NONE && !(type == TYPE_FLYING && species == SPECIES_SCYTHER))
                    EXPECT_EQ(FindSpeciesWithoutType(species, type), SPECIES_NONE);
            }
        }
        for (u32 i = 0; i < MONOTYPE_RARE_PICKS; i++)
        {
            if (gMonotypeRareMons[type][i] != SPECIES_NONE)
                EXPECT_EQ(FindSpeciesWithoutType(gMonotypeRareMons[type][i], type), SPECIES_NONE);
        }
    }
}

static enum Species WildSpecies(void)
{
    return GetMonData(&gParties[B_TRAINER_OPPONENT_A][0], MON_DATA_SPECIES);
}

static u32 WildLevel(void)
{
    return GetMonData(&gParties[B_TRAINER_OPPONENT_A][0], MON_DATA_LEVEL);
}

static void SetMap(u32 map)
{
    gSaveBlock1Ptr->location.mapGroup = MAP_GROUP(map);
    gSaveBlock1Ptr->location.mapNum = MAP_NUM(map);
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
        FlagClear(FLAG_BADGE01_GET + i);
    SetMap(MAP_ROUTE101);
    VarSet(VAR_MONOTYPE, TYPE_FIRE);
    CreateWildMon(SPECIES_ZIGZAGOON, 3);
    EXPECT_EQ(WildLevel(), 3); // no team yet
    CreatePartyMon(0, SPECIES_QUILAVA); // Lv20
    CreateWildMon(SPECIES_ZIGZAGOON, 3);
    EXPECT_EQ(WildLevel(), 11); // 16, but 2 under Roxanne's ace
    CreateWildMon(SPECIES_WURMPLE, 3);
    EXPECT_EQ(WildLevel(), 6); // it evolves at 7
    CreateWildMon(SPECIES_ZIGZAGOON, 15);
    EXPECT_EQ(WildLevel(), 15); // only raised
    FlagSet(FLAG_BADGE01_GET);
    CreateWildMon(SPECIES_ZIGZAGOON, 3);
    EXPECT_EQ(WildLevel(), 16); // 4 under the team
    CreateMonotypeWildMon(SPECIES_VULPIX, 3); // an early catch of the type, on its first route
    EXPECT_EQ(WildLevel(), 16);
    CreatePartyMon(0, SPECIES_CHARIZARD);
    SetMonData(&gParties[B_TRAINER_PLAYER][0], MON_DATA_LEVEL, &(u32){60});
    for (u32 i = 0; i < NUM_BADGES; i++)
        FlagSet(FLAG_BADGE01_GET + i);
    CreateWildMon(SPECIES_TAUROS, 3);
    EXPECT_EQ(WildLevel(), 56); // 4 under the team; the cap is 59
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
        FlagClear(FLAG_BADGE01_GET + i);
    VarSet(VAR_MONOTYPE, TYPE_NONE);
    CreateWildMon(SPECIES_ZIGZAGOON, 3);
    EXPECT_EQ(WildLevel(), 3); // no type, no rule
    ZeroPlayerPartyMons();
}

// The owner, playing 1.0: the opening felt too easy, so the early boost went (BAL-022). No cap either.
TEST("Monotype: a Pokémon below the next Gym's ace with no Badge gets no extra experience")
{
    void ApplyExperienceMultipliers(s32 *expAmount, enum PartySlot expGetterMonId, enum BattlerId faintedBattler);
    s32 without = 100, with = 100;

    for (u32 i = 0; i < NUM_BADGES; i++)
        FlagClear(FLAG_BADGE01_GET + i);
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

TEST("Monotype: DexNav lists the map's picks by habitat")
{
    u16 picks[MONOTYPE_MAX_MAP_PICKS];

    VarSet(VAR_MONOTYPE, TYPE_WATER);
    VarSet(VAR_STARTER_MON, 2);
    SetMap(MAP_ROUTE119);
    EXPECT_EQ(GetMonotypeMapPicks(TRUE, picks), 3); // two of the stretch's, one from before
    EXPECT_EQ(picks[0], SPECIES_LAPRAS);
    EXPECT(!IsMonotypeMapPick(SPECIES_LAPRAS, FALSE));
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

static bool32 PickOfMap(u32 map, const struct WildEncounterTypes *table, enum Species species)
{
    return IsMonotypePickOfMap(MAP_GROUP(map), MAP_NUM(map), table, species);
}

// The same with the map's own table, at any time of day.
static bool32 IsPickOf(u32 map, enum Species species)
{
    for (u32 i = 0; gWildMonHeaders[i].mapGroup != MAP_GROUP(MAP_UNDEFINED); i++)
    {
        if (gWildMonHeaders[i].mapGroup == MAP_GROUP(map) && gWildMonHeaders[i].mapNum == MAP_NUM(map))
            return PickOfMap(map, &gWildMonHeaders[i].encounterTypes[0], species);
    }
    return FALSE;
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
    EXPECT(PickOfMap(MAP_ROUTE119, &surf, SPECIES_LAPRAS));
    EXPECT(PickOfMap(MAP_ROUTE119, &rod, SPECIES_LAPRAS));
    EXPECT(!PickOfMap(MAP_ROUTE119, &grass, SPECIES_LAPRAS));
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

TEST("No monotype starter is an early wild mon")
{
    for (enum Type starterType = TYPE_NONE + 1; starterType < NUMBER_OF_MON_TYPES; starterType++)
    {
        for (enum Type wildType = TYPE_NONE + 1; wildType < NUMBER_OF_MON_TYPES; wildType++)
        {
            if (!IsValidMonotype(starterType) || !IsValidMonotype(wildType))
                continue;
            for (u32 i = 0; i < 3; i++)
            {
                for (u32 j = 0; j < MONOTYPE_EARLY_PICKS; j++)
                    EXPECT_NE(gMonotypeStarters[starterType][i], gMonotypeEarlyWildMons[wildType][j]);
            }
        }
    }
}

TEST("Monotype: a Pokémon that evolves out of your type goes to the PC, unless it's the last one able to battle")
{
    struct Pokemon *party = gParties[B_TRAINER_PLAYER];
    u32 hp = 0;

    ZeroPlayerPartyMons();
    VarSet(VAR_MONOTYPE, TYPE_GROUND);
    CreatePartyMon(0, SPECIES_NINCADA);
    EXPECT_EQ(GetMonotypeEvolutionResult(0, SPECIES_NINJASK), MONOTYPE_EVO_STAYS_LAST);

    CreatePartyMon(1, SPECIES_DIGLETT);
    EXPECT_EQ(GetMonotypeEvolutionResult(0, SPECIES_NINJASK), MONOTYPE_EVO_TO_PC);
    EXPECT_EQ(GetMonotypeEvolutionResult(1, SPECIES_DUGTRIO), MONOTYPE_EVO_STAYS);

    SetMonData(&party[1], MON_DATA_HP, &hp);
    EXPECT_EQ(GetMonotypeEvolutionResult(0, SPECIES_NINJASK), MONOTYPE_EVO_STAYS_LAST);
}

TEST("Monotype: sending a Pokémon to the PC shifts the evolution loops' party slot bits")
{
    struct Pokemon *party = gParties[B_TRAINER_PLAYER];

    ResetPokemonStorageSystem(); // an earlier test in the same process may have left a Pokémon in the box
    ZeroPlayerPartyMons();
    CreatePartyMon(0, SPECIES_NINJASK);
    CreatePartyMon(1, SPECIES_DIGLETT);
    CreatePartyMon(2, SPECIES_SANDSHREW);
    gTriedEvolving = 1 << 0;
    gLeveledUpInBattle = (1 << 0) | (1 << 2);

    SendPartyMonToPC(0);

    EXPECT_EQ(CalculatePlayerPartyCount(), 2);
    EXPECT_EQ(GetMonData(&party[0], MON_DATA_SPECIES), SPECIES_DIGLETT);
    EXPECT_EQ(GetMonData(&party[1], MON_DATA_SPECIES), SPECIES_SANDSHREW);
    EXPECT_EQ(GetBoxMonDataAt(0, 0, MON_DATA_SPECIES), SPECIES_NINJASK);
    EXPECT_EQ(gTriedEvolving, 0);
    EXPECT_EQ(gLeveledUpInBattle, 1 << 1);
    gTriedEvolving = 0;
    gLeveledUpInBattle = 0;
}

TEST("Monotype: a party Pokémon can't change into a form without your type")
{
    struct Pokemon *mon = &gParties[B_TRAINER_PLAYER][0];
    enum Item plate = ITEM_FLAME_PLATE;

    ZeroPlayerPartyMons();
    CreateMon(mon, SPECIES_ARCEUS_NORMAL, 50, 0, OTID_STRUCT_PLAYER_ID);
    CalculatePlayerPartyCount();
    VarSet(VAR_MONOTYPE, TYPE_NORMAL);
    EXPECT(IsHeldItemBlockedByMonotype(mon, ITEM_FLAME_PLATE));
    EXPECT(!IsHeldItemBlockedByMonotype(mon, ITEM_LEFTOVERS));

    SetMonData(mon, MON_DATA_HELD_ITEM, &plate);
    EXPECT(!TryFormChange(mon, FORM_CHANGE_ITEM_HOLD, B_TRAINER_PLAYER));
    EXPECT_EQ(GetMonData(mon, MON_DATA_SPECIES), SPECIES_ARCEUS_NORMAL);

    VarSet(VAR_MONOTYPE, TYPE_NONE);
    EXPECT(TryFormChange(mon, FORM_CHANGE_ITEM_HOLD, B_TRAINER_PLAYER));
    EXPECT_EQ(GetMonData(mon, MON_DATA_SPECIES), SPECIES_ARCEUS_FIRE);
}

TEST("Monotype: HMs only need the badge")
{
    ZeroPlayerPartyMons();
    RUN_OVERWORLD_SCRIPT(
        givemon SPECIES_CHARMANDER, 5;
        checkfieldmove FIELD_MOVE_CUT, TRUE;
    );
    EXPECT_EQ(gSpecialVar_Result, PARTY_SIZE);
    EXPECT(!PartyHasMonWithSurf());

    FlagSet(FLAG_BADGE01_GET);
    FlagSet(FLAG_BADGE05_GET);
    RUN_OVERWORLD_SCRIPT(
        checkfieldmove FIELD_MOVE_CUT, TRUE;
    );
    EXPECT_EQ(gSpecialVar_Result, 0);
    EXPECT(PartyHasMonWithSurf());
}

TEST("Monotype: Secret Power only needs the Route 111 gift")
{
    ZeroPlayerPartyMons();
    RUN_OVERWORLD_SCRIPT(
        givemon SPECIES_CHARMANDER, 5;
        checkfieldmove FIELD_MOVE_SECRET_POWER;
    );
    EXPECT_EQ(gSpecialVar_Result, PARTY_SIZE);

    FlagSet(FLAG_RECEIVED_SECRET_POWER);
    RUN_OVERWORLD_SCRIPT(
        checkfieldmove FIELD_MOVE_SECRET_POWER;
    );
    EXPECT_EQ(gSpecialVar_Result, 0);
}

TEST("Monotype: TM shops unlock TMs by badge count, and prices follow the tier")
{
    static const u16 sPriceByTier[NUM_BADGES] = {1000, 1000, 2000, 2000, 3000, 3000, 5000, 5000};
    u32 tier = 0;
    for (u32 i = 1; i <= NUM_TECHNICAL_MACHINES; i++)
    {
        while (i > gTMsForSaleByBadges[tier])
            tier++;
        EXPECT_EQ(GetItemPrice(GetTMHMItemId(i)), sPriceByTier[tier]);
    }

    for (u32 badges = 0; badges <= NUM_BADGES; badges++)
    {
        for (u32 flag = FLAG_BADGE01_GET; flag < FLAG_BADGE01_GET + NUM_BADGES; flag++)
        {
            if (flag < FLAG_BADGE01_GET + badges)
                FlagSet(flag);
            else
                FlagClear(flag);
        }
        for (u32 i = 1; i <= NUM_TECHNICAL_MACHINES; i++)
            EXPECT_EQ(IsItemShopCriteriaFulfilled(GetTMHMItemId(i)), i <= gTMsForSaleByBadges[badges]);
    }
}

TEST("Monotype: the TM counter sells evolution items from the badge that first needs them")
{
    static const u16 sItems[] = {ITEM_FIRE_STONE, ITEM_LINKING_CORD, ITEM_GALARICA_CUFF, ITEM_GALARICA_WREATH,
                                 ITEM_UNREMARKABLE_TEACUP, ITEM_PEAT_BLOCK, ITEM_UPGRADE};
    static const u8 sBadges[] = {0, 1, 2, 2, 2, 4, 7};
    for (u32 badges = 0; badges <= NUM_BADGES; badges++)
    {
        for (u32 flag = FLAG_BADGE01_GET; flag < FLAG_BADGE01_GET + NUM_BADGES; flag++)
        {
            if (flag < FLAG_BADGE01_GET + badges)
                FlagSet(flag);
            else
                FlagClear(flag);
        }
        for (u32 i = 0; i < ARRAY_COUNT(sItems); i++)
        {
            EXPECT_EQ(GetEvoItemShopBadges(sItems[i]), sBadges[i]);
            EXPECT_EQ(IsItemShopCriteriaFulfilled(sItems[i]), badges >= sBadges[i]);
        }
    }
}

TEST("Monotype: the relearner teaches egg moves after badge 3, and never tutor moves")
{
    struct BoxPokemon *mon = &gParties[B_TRAINER_PLAYER][0].box;
    ZeroPlayerPartyMons();
    RUN_OVERWORLD_SCRIPT(
        givemon SPECIES_CHARMANDER, 5;
    );
    FlagClear(FLAG_BADGE03_GET);
    EXPECT(!CanBoxMonRelearnMoves(mon, MOVE_RELEARNER_EGG_MOVES));
    FlagSet(FLAG_BADGE03_GET);
    EXPECT(CanBoxMonRelearnMoves(mon, MOVE_RELEARNER_EGG_MOVES));
    EXPECT(!CanBoxMonRelearnMoves(mon, MOVE_RELEARNER_TUTOR_MOVES));
}

TEST("Monotype: on-type gifts join the party, off-type gifts go to the PC")
{
    ResetPokemonStorageSystem(); // an earlier test in the same process may have left a Pokémon in the box
    ZeroPlayerPartyMons();
    VarSet(VAR_MONOTYPE, TYPE_FIRE);
    RUN_OVERWORLD_SCRIPT(
        givemon SPECIES_CHARMANDER, 5;
        givemon SPECIES_SQUIRTLE, 5;
        givemon SPECIES_HOUNDOUR, 5;
    );
    EXPECT_EQ(CalculatePlayerPartyCount(), 2);
    EXPECT_EQ(GetMonData(&gParties[B_TRAINER_PLAYER][0], MON_DATA_SPECIES), SPECIES_CHARMANDER);
    EXPECT_EQ(GetMonData(&gParties[B_TRAINER_PLAYER][1], MON_DATA_SPECIES), SPECIES_HOUNDOUR); // Dark/Fire
    EXPECT_EQ(GetBoxMonDataAt(0, 0, MON_DATA_SPECIES), SPECIES_SQUIRTLE);
}

TEST("Monotype: everything joins the party before a type is picked")
{
    ZeroPlayerPartyMons();
    RUN_OVERWORLD_SCRIPT(
        givemon SPECIES_CHARMANDER, 5;
        givemon SPECIES_SQUIRTLE, 5;
    );
    EXPECT_EQ(CalculatePlayerPartyCount(), 2);
}

TEST("Monotype: off-type catches go to the PC")
{
    struct Pokemon mon;

    ZeroPlayerPartyMons();
    VarSet(VAR_MONOTYPE, TYPE_WATER);
    CreateMon(&mon, SPECIES_ZIGZAGOON, 5, 0, OTID_STRUCT_PLAYER_ID);
    EXPECT_EQ(GiveCapturedMonToPlayer(&mon), MON_GIVEN_TO_PC);
    CreateMon(&mon, SPECIES_WINGULL, 5, 0, OTID_STRUCT_PLAYER_ID);
    EXPECT_EQ(GiveCapturedMonToPlayer(&mon), MON_GIVEN_TO_PARTY);
}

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

// A request for the simulator: a team shaped as asked (BAL-024), here the starter and ordinary catches, every place alike.
static void ShapedSim(struct MonotypeSim *sim, u32 type, u32 badges, u32 size, u32 seed)
{
    memset(sim, 0, sizeof(*sim));
    sim->team = MONOTYPE_SIM_TEAM_SHAPED;
    sim->type = type;
    sim->badges = badges;
    sim->seed = seed;
    for (u32 i = 0; i < size; i++)
    {
        sim->slots[i].kind = i == 0 ? MONOTYPE_SIM_SLOT_STARTER : MONOTYPE_SIM_SLOT_CATCH;
        sim->slots[i].hp = 100;
    }
    VarSet(VAR_MONOTYPE, type);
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

static enum Species BaseForm(enum Species species)
{
    while (GetSpeciesPreEvolution(species) != SPECIES_NONE)
        species = GetSpeciesPreEvolution(species);
    return species;
}

TEST("Monotype: the rival's team beats your type and keeps its early catches; Wally's is your type, led by his Petalburg catch")
{
    struct Pokemon *party = gParties[B_TRAINER_OPPONENT_A];
    u32 megaStones, megaTeams = 0, rivalMegaTeams = 0, strongAttacks;

    VarSet(VAR_MONOTYPE, TYPE_NONE);
    EXPECT_EQ(MonotypeBuildGeneratedBoss(party, GetTrainerStructFromId(TRAINER_MAY_LILYCOVE_TORCHIC)), 0);
    for (enum Type type = TYPE_NONE + 1; type < NUMBER_OF_MON_TYPES; type++)
    {
        enum Species earlier[3];

        if (!IsValidMonotype(type))
            continue;
        VarSet(VAR_MONOTYPE, type);
        gSaveBlock2Ptr->playerTrainerId[0] = type; // another save file, another team
        EXPECT_EQ(MonotypeBuildGeneratedBoss(party, GetTrainerStructFromId(TRAINER_ROXANNE_1)), 0);

        // The first fight is a lesson: one Pokémon with the moves it learned by level.
        EXPECT_EQ(MonotypeBuildGeneratedBoss(party, GetTrainerStructFromId(TRAINER_BRENDAN_ROUTE_103_MUDKIP)), 1);
        EXPECT_NE(GetMonData(&party[0], MON_DATA_MOVE1), MOVE_NONE);
        EXPECT_EQ(GetMonData(&party[0], MON_DATA_HELD_ITEM), ITEM_NONE);
        strongAttacks = 0; // and it holds back what is super effective against you
        for (u32 i = 0; i < MAX_MON_MOVES; i++)
        {
            enum Move move = GetMonData(&party[0], MON_DATA_MOVE1 + i);
            if (move != MOVE_NONE && GetMoveCategory(move) != DAMAGE_CATEGORY_STATUS)
            {
                if (GetTypeModifier(GetMoveType(move), type) > UQ_4_12(1.0))
                    strongAttacks++;
            }
        }
        EXPECT_EQ(strongAttacks, 0);

        EXPECT_EQ(MonotypeBuildGeneratedBoss(party, GetTrainerStructFromId(TRAINER_BRENDAN_ROUTE_110_MUDKIP)), 3);
        for (u32 i = 0; i < 3; i++)
            earlier[i] = BaseForm(GetMonData(&party[i], MON_DATA_SPECIES));
        EXPECT_EQ(MonotypeBuildGeneratedBoss(party, GetTrainerStructFromId(TRAINER_MAY_LILYCOVE_TORCHIC)), 4);
        EXPECT_EQ(BaseForm(GetMonData(&party[3], MON_DATA_SPECIES)), earlier[2]); // the starter is still the ace
        EXPECT_GT(GetMonData(&party[3], MON_DATA_LEVEL), GetMonData(&party[0], MON_DATA_LEVEL));
        for (u32 i = 0; i < 4; i++)
        {
            enum Species species = GetMonData(&party[i], MON_DATA_SPECIES);
            EXPECT(GetTypeModifier(GetSpeciesType(species, 0), type) > UQ_4_12(1.0)
                || GetTypeModifier(GetSpeciesType(species, 1), type) > UQ_4_12(1.0));
        }
        for (u32 i = 0; i < 3; i++)
            EXPECT_NE(BaseForm(GetMonData(&party[i], MON_DATA_SPECIES)), earlier[2]); // and there is only one of it
        for (u32 i = 0; i < 2; i++) // the two caught before Route 110 are still there
        {
            bool32 kept = FALSE;
            for (u32 j = 0; j < 4; j++)
                kept |= BaseForm(GetMonData(&party[j], MON_DATA_SPECIES)) == earlier[i];
            EXPECT(kept);
        }

        EXPECT_EQ(MonotypeBuildGeneratedBoss(party, GetTrainerStructFromId(TRAINER_WALLY_VR_1)), 6);
        EXPECT_EQ(BaseForm(GetMonData(&party[5], MON_DATA_SPECIES)), BaseForm(GetMonotypeWallyMon()));
        megaStones = 0; // and no more than one Mega Stone
        for (u32 i = 0; i < 6; i++)
        {
            EXPECT(HasType(GetMonData(&party[i], MON_DATA_SPECIES), type));
            megaStones += GetItemHoldEffect(GetMonData(&party[i], MON_DATA_HELD_ITEM)) == HOLD_EFFECT_MEGA_STONE;
        }
        EXPECT_LE(megaStones, 1);
        megaTeams += megaStones;

        // The last rival fight: five of the six (the owner, Dec 29), and no more than one Mega Stone.
        EXPECT_EQ(MonotypeBuildGeneratedBoss(party, GetTrainerStructFromId(TRAINER_MAY_EVER_GRANDE)), 5);
        EXPECT_EQ(GetMonData(&party[5], MON_DATA_SPECIES), SPECIES_NONE);
        megaStones = 0;
        for (u32 i = 0; i < 5; i++)
        {
            EXPECT_EQ(GetMonData(&party[i], MON_DATA_DYNAMAX_LEVEL), BLOCK_AI_DYNAMAX); // or the AI would Dynamax it
            EXPECT_EQ(GetMonData(&party[i], MON_DATA_TERA_TYPE), TYPE_MYSTERY);
            megaStones += GetItemHoldEffect(GetMonData(&party[i], MON_DATA_HELD_ITEM)) == HOLD_EFFECT_MEGA_STONE;
        }
        EXPECT_LE(megaStones, 1);
        rivalMegaTeams += megaStones;
    }
    EXPECT_GT(megaTeams, 6); // most types have a Pokémon that can Mega Evolve
    EXPECT_GT(rivalMegaTeams, 6); // and the rival's last team too: the one that goes is never the Mega Stone's holder
}

// The rival's lead on Route 110 is Lv20 plus the shift (the owner, Dec 27). Against Normal it is still a Riolu.
TEST("Monotype: the rival on Route 110 is lower for the types she walled")
{
    static const struct { u8 type, lead; } leads[] = {{TYPE_NORMAL, 19}, {TYPE_FIGHTING, 18}, {TYPE_GHOST, 19}, {TYPE_GRASS, 17}};
    struct Pokemon *party = gParties[B_TRAINER_OPPONENT_A];

    for (u32 i = 0; i < ARRAY_COUNT(leads); i++)
    {
        VarSet(VAR_MONOTYPE, leads[i].type);
        EXPECT_EQ(MonotypeBuildGeneratedBoss(party, GetTrainerStructFromId(TRAINER_BRENDAN_ROUTE_110_MUDKIP)), 3);
        EXPECT_EQ(GetMonData(&party[2], MON_DATA_LEVEL), leads[i].lead);
        EXPECT_NE(GetMonData(&party[2], MON_DATA_SPECIES), SPECIES_LUCARIO);
    }
    VarSet(VAR_MONOTYPE, TYPE_NONE);
}

// Tailored bosses: only the listed bosses are tailored, and without a pair the team is the boss's own.
// (The pairs live in trainers.party, which the test build replaces: agents/sim/boss_teams.py shows the real teams.)
TEST("Monotype: tailored bosses keep their own team unless a pair is listed")
{
    u32 monIndices[PARTY_SIZE] = {9, 9, 9, 9, 9, 9};

    VarSet(VAR_MONOTYPE, TYPE_FIGHTING);
    EXPECT(GetMonotypeBossParty(GetTrainerStructFromId(TRAINER_ROXANNE_1), monIndices, 3));
    EXPECT_EQ(monIndices[2], 2); // the ace never changes
    EXPECT(!GetMonotypeBossParty(GetTrainerStructFromId(TRAINER_ROXANNE_2), monIndices, 3)); // rematches aren't tailored yet
    EXPECT(!GetMonotypeBossParty(GetTrainerStructFromId(TRAINER_CALVIN_1), monIndices, 3));
    VarSet(VAR_MONOTYPE, TYPE_NONE);
}

// Mentor gifts: scenes 1, 3, 4 and 5 give TMs. The first and third teach a move of the player's type (the third one of
// 75 power or more), the second is the type's held item; for Dragon and Fairy the second and third change places, so that
// the strong TM comes before Brawly (the owner, Dec 26). The last two teach a move that is super effective against the
// rival's type (Ground has none it can learn: see src/monotype/mentor.c).
TEST("Monotype: mentor gifts are STAB TMs, a held item, then TMs that beat the rival's type")
{
    for (u32 type = TYPE_NORMAL; type < NUMBER_OF_MON_TYPES; type++)
    {
        if (gMonotypeStarters[type][0] == SPECIES_NONE)
            continue;
        for (u32 scene = 0; scene < 5; scene++)
        {
            enum Item gift = GetMonotypeMentorGift(type, scene);
            enum Type moveType = GetMoveType(GetItemTMHMMoveId(gift));
            bool32 strongFirst = type == TYPE_DRAGON || type == TYPE_FAIRY;

            if (scene == (strongFirst ? 2 : 1))
            {
                EXPECT_EQ(GetItemSecondaryId(gift), type); // the type's boosting item
                continue;
            }
            EXPECT_EQ(GetItemPocket(gift), POCKET_TM_HM);
            if (scene < 3)
            {
                EXPECT_EQ(moveType, type);
                if (scene != 0)
                    EXPECT_GE(EffectivePower(GetItemTMHMMoveId(gift)), 75); // Dual Wingbeat hits twice
            }
            else if (type != TYPE_GROUND)
                EXPECT_GT(GetTypeModifier(moveType, GetMonotypeRivalType(type)), UQ_4_12(1.0));
        }
    }
}

// The mentor waits in one Center at a time: the next scene's, once the player has the badges for it.
TEST("Monotype: the mentor's scenes play in order, each once its badges are won")
{
    VarSet(VAR_MONOTYPE, TYPE_FIRE);
    VarSet(VAR_MONOTYPE_MENTOR, 0);
    gSpecialVar_0x8004 = 0; // Oldale
    EXPECT(SetUpMonotypeMentor());
    BufferMonotypeMentorScene();
    EXPECT_EQ(gSpecialVar_0x8005, ITEM_TM_FLAME_CHARGE);
    gSpecialVar_0x8004 = 1; // Rustboro: not before the Oldale scene
    EXPECT(!SetUpMonotypeMentor());
    VarSet(VAR_MONOTYPE_MENTOR, 1);
    EXPECT(!SetUpMonotypeMentor()); // nor before the first badge
    FlagSet(FLAG_BADGE01_GET);
    EXPECT(SetUpMonotypeMentor());
    gSpecialVar_0x8004 = 0;
    EXPECT(!SetUpMonotypeMentor()); // Oldale's scene is over
    VarSet(VAR_MONOTYPE, TYPE_NONE);
    EXPECT(!SetUpMonotypeMentor()); // no type, no mentor
    FlagClear(FLAG_BADGE01_GET);
    VarSet(VAR_MONOTYPE_MENTOR, 0);
}

// The owner, playing 1.0: the log named a mentor and THREE TRIALS that nobody had spoken of (TXT-031).
TEST("Monotype: the quest log says who the mentor is until they are met, and lists the trials from the first one on")
{
    u32 i;

    VarSet(VAR_MONOTYPE, TYPE_FIRE);
    VarSet(VAR_MONOTYPE_MENTOR, 0);
    VarSet(VAR_MONOTYPE_TRIALS, 0);
    for (i = 0; i < NUM_BADGES; i++)
        FlagClear(FLAG_BADGE01_GET + i);
    EXPECT_EQ(BufferMonotypeQuestEntry(QUEST_MENTOR), 1);
    EXPECT_EQ(StringCompareN(gStringVar4, COMPOUND_STRING("BLAINE has trained FIRE"), 23), 0);
    EXPECT_EQ(BufferMonotypeQuestEntry(QUEST_TRIALS), 0);
    FlagSet(FLAG_BADGE01_GET);
    FlagSet(FLAG_BADGE02_GET);
    EXPECT_EQ(BufferMonotypeQuestEntry(QUEST_TRIALS), 0);
    VarSet(VAR_MONOTYPE_MENTOR, 2);
    EXPECT_EQ(BufferMonotypeQuestEntry(QUEST_MENTOR), 1);
    EXPECT_EQ(StringCompareN(gStringVar4, COMPOUND_STRING("BLAINE is waiting"), 17), 0);
    FlagSet(FLAG_BADGE03_GET); // the first trial opens, and the mentor phones
    EXPECT_EQ(BufferMonotypeQuestEntry(QUEST_TRIALS), 1);
    VarSet(VAR_MONOTYPE_TRIALS, 1); // passed: the entry stays while the next one waits for its Badges
    EXPECT_EQ(BufferMonotypeQuestEntry(QUEST_TRIALS), 1);
    for (i = 0; i < NUM_BADGES; i++)
        FlagClear(FLAG_BADGE01_GET + i);
    VarSet(VAR_MONOTYPE_MENTOR, 0);
    VarSet(VAR_MONOTYPE_TRIALS, 0);
}

// A player who walks past visits (agents, Dec 24: the first Badge's talk with eight) gets the latest one the Badges have
// opened, after the gifts of those passed.
TEST("Monotype: the mentor skips the visits the player walked past and still owes their gifts")
{
    u32 i;

    VarSet(VAR_MONOTYPE, TYPE_FIRE);
    VarSet(VAR_MONOTYPE_MENTOR, 0);
    for (i = 0; i < NUM_BADGES; i++)
        FlagSet(FLAG_BADGE01_GET + i);
    for (i = 0; i < 5; i++) // Ever Grande's is the only one left
    {
        gSpecialVar_0x8004 = i;
        EXPECT(!SetUpMonotypeMentor());
    }
    gSpecialVar_0x8004 = 5;
    EXPECT(SetUpMonotypeMentor());
    for (i = 0; i < 5; i++)
    {
        EXPECT(BufferMonotypeMentorOwedGift());
        EXPECT_EQ(gSpecialVar_0x8005, GetMonotypeMentorGift(TYPE_FIRE, i));
        VarSet(VAR_MONOTYPE_MENTOR, i + 1); // as the script does
        EXPECT(SetUpMonotypeMentor());
    }
    EXPECT(!BufferMonotypeMentorOwedGift());
    for (i = 0; i < NUM_BADGES; i++)
        FlagClear(FLAG_BADGE01_GET + i);
    VarSet(VAR_MONOTYPE_MENTOR, 0);
}

// What a text says once its scene's rival fight is won is checked by the place the rival waited at.
static bool32 SaysNumber(const u8 *text, const u8 *number)
{
    for (; *text != EOS; text++)
    {
        if (StringCompareN(text, number, 3) == 0)
            return TRUE;
    }
    return FALSE;
}

TEST("Monotype: the mentor doesn't send the player to a rival they have beaten")
{
    static const u8 *const sRoutes[] = {COMPOUND_STRING("103"), NULL, COMPOUND_STRING("110"), COMPOUND_STRING("119")};
    static const u8 sBadges[] = {0, 1, 2, 5};
    u32 type, scene, i, fullLength;

    for (scene = 0; scene < ARRAY_COUNT(sRoutes); scene++)
    {
        if (sRoutes[scene] == NULL)
            continue;
        for (i = 0; i < NUM_BADGES; i++)
        {
            if (i < sBadges[scene])
                FlagSet(FLAG_BADGE01_GET + i);
            else
                FlagClear(FLAG_BADGE01_GET + i);
        }
        for (type = TYPE_NORMAL; type < NUMBER_OF_MON_TYPES; type++)
        {
            if (GetMonotypeMentorName(type) == NULL)
                continue;
            VarSet(VAR_MONOTYPE, type);
            VarSet(VAR_MONOTYPE_MENTOR, scene);
            gSpecialVar_0x8004 = scene;
            FlagClear(FLAG_DEFEATED_RIVAL_ROUTE103);
            VarSet(VAR_ROUTE110_STATE, 0);
            VarSet(VAR_ROUTE119_STATE, 0);
            BufferMonotypeMentorScene();
            EXPECT(SaysNumber(gStringVar4, sRoutes[scene]));
            fullLength = StringLength(gStringVar4);

            FlagSet(FLAG_DEFEATED_RIVAL_ROUTE103);
            VarSet(VAR_ROUTE110_STATE, 1);
            VarSet(VAR_ROUTE119_STATE, 1);
            BufferMonotypeMentorScene();
            EXPECT(!SaysNumber(gStringVar4, sRoutes[scene]));
            EXPECT_LT(StringLength(gStringVar4), fullLength);
            EXPECT_EQ(gSpecialVar_0x8005, GetMonotypeMentorGift(type, scene));
        }
    }
    for (i = 0; i < NUM_BADGES; i++)
        FlagClear(FLAG_BADGE01_GET + i);
    FlagClear(FLAG_DEFEATED_RIVAL_ROUTE103);
    VarSet(VAR_ROUTE110_STATE, 0);
    VarSet(VAR_ROUTE119_STATE, 0);
    VarSet(VAR_MONOTYPE_MENTOR, 0);
}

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
        FlagSet(FLAG_BADGE01_GET + i);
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
        FlagClear(FLAG_BADGE01_GET + i);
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

// Whether every line of a text fits the message box (208 pixels), once its placeholders are filled in.
static bool32 TextFits(const u8 *source)
{
    u8 line[128];
    const u8 *text;
    u32 length = 0;

    StringExpandPlaceholders(gStringVar4, source);
    for (text = gStringVar4; ; text++)
    {
        if (*text == CHAR_NEWLINE || *text == CHAR_PROMPT_CLEAR || *text == CHAR_PROMPT_SCROLL || *text == EOS)
        {
            line[length] = EOS;
            if (GetStringWidth(FONT_NORMAL, line, 0) > 208)
                return FALSE;
            length = 0;
            if (*text == EOS)
                return TRUE;
        }
        else
        {
            line[length++] = *text;
        }
    }
}

TEST("Monotype: every line of the mentors' dialogue fits the message box")
{
    StringCopy(gSaveBlock2Ptr->playerName, COMPOUND_STRING("WWWWWWW"));
    for (u32 type = TYPE_NORMAL; type < NUMBER_OF_MON_TYPES; type++)
    {
        if (gMonotypeStarters[type][0] == SPECIES_NONE)
            continue;
        for (u32 scene = 0; scene < 6; scene++)
            EXPECT(TextFits(GetMonotypeMentorSceneText(type, scene)));
    }
}

static bool32 TextContains(const u8 *text, const u8 *part)
{
    for (; *text != EOS; text++)
    {
        if (StringCompareN(text, part, StringLength(part)) == 0)
            return TRUE;
    }
    return FALSE;
}

// ANI-037: the player learns of the speed options at the mentor's first meeting. The visit still says it once the
// rival on Route 103 is beaten, when it is cut short (ShortenMentorScene).
TEST("Monotype: every mentor's first meeting names TEXT SPEED and BATTLE SPEED")
{
    static const u8 sTextSpeed[] = _("TEXT SPEED"), sBattleSpeed[] = _("BATTLE SPEED"), sRoute[] = _("103"); // ROUTE 103 may wrap in two

    for (u32 type = TYPE_NORMAL; type < NUMBER_OF_MON_TYPES; type++)
    {
        if (gMonotypeStarters[type][0] == SPECIES_NONE)
            continue;
        VarSet(VAR_MONOTYPE, type);
        VarSet(VAR_MONOTYPE_MENTOR, 0);
        gSpecialVar_0x8004 = 0; // Oldale
        for (u32 won = 0; won < 2; won++)
        {
            if (won)
                FlagSet(FLAG_DEFEATED_RIVAL_ROUTE103);
            else
                FlagClear(FLAG_DEFEATED_RIVAL_ROUTE103);
            BufferMonotypeMentorScene();
            EXPECT(TextContains(gStringVar4, sTextSpeed));
            EXPECT(TextContains(gStringVar4, sBattleSpeed));
            EXPECT_EQ(TextContains(gStringVar4, sRoute), !won); // the short visit was the one read
        }
    }
    FlagClear(FLAG_DEFEATED_RIVAL_ROUTE103);
    VarSet(VAR_MONOTYPE, TYPE_NONE);
}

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

static bool32 NextStepSays(const u8 *words)
{
    BufferMonotypeQuestEntry(QUEST_STORY);
    return TextContains(gStringVar4, words) && TextFits(gStringVar4);
}

static void SetBadges(u32 count)
{
    for (u32 i = 0; i < NUM_BADGES; i++)
    {
        if (i < count)
            FlagSet(FLAG_BADGE01_GET + i);
        else
            FlagClear(FLAG_BADGE01_GET + i);
    }
}

// The owner, Dec 28 (TXT-032): the log points to every meeting in turn, never only "will look for you again".
TEST("Monotype: the quest log's Mentor entry names every meeting of the game in order, with its place")
{
    static const struct
    {
        u8 badges, scenes, trials;
        u8 heard;          // advice heard for the Gyms up to this one
        bool8 cavern, shore, champion, goodbye;
        const u8 *words[2];
    } sStages[] =
    {
        {0, 0, 0, 0, .words = {COMPOUND_STRING("BLAINE has trained FIRE"), COMPOUND_STRING("OLDALE TOWN's")}},
        {0, 1, 0, 0, .words = {COMPOUND_STRING("ROXANNE's BADGE"), COMPOUND_STRING("RUSTBORO CITY's")}},
        {1, 1, 0, 0, .words = {COMPOUND_STRING("is waiting"), COMPOUND_STRING("RUSTBORO CITY")}},
        {1, 2, 0, 0, .words = {COMPOUND_STRING("DEWFORD TOWN"), COMPOUND_STRING("before BRAWLY")}},
        {1, 2, 0, 1, .words = {COMPOUND_STRING("BRAWLY's BADGE"), COMPOUND_STRING("SLATEPORT CITY's")}},
        {2, 2, 0, 1, .words = {COMPOUND_STRING("SLATEPORT CITY"), COMPOUND_STRING("ROUTE 110")}},
        {2, 3, 0, 1, .words = {COMPOUND_STRING("MAUVILLE CITY"), COMPOUND_STRING("before WATTSON")}},
        {2, 3, 0, 2, .words = {COMPOUND_STRING("will phone you"), COMPOUND_STRING("WATTSON's BADGE")}},
        {3, 3, 0, 2, .words = {COMPOUND_STRING("LAVARIDGE TOWN"), COMPOUND_STRING("before FLANNERY")}},
        {3, 3, 1, 3, .words = {COMPOUND_STRING("FLANNERY's BADGE"), COMPOUND_STRING("PETALBURG CITY's")}},
        {4, 3, 1, 3, .words = {COMPOUND_STRING("is waiting"), COMPOUND_STRING("before NORMAN")}},
        {4, 3, 1, 4, .words = {COMPOUND_STRING("will phone you"), COMPOUND_STRING("NORMAN's BADGE")}},
        {5, 3, 1, 4, .words = {COMPOUND_STRING("MAUVILLE CITY"), COMPOUND_STRING("ROUTE 119")}},
        {5, 4, 1, 4, .words = {COMPOUND_STRING("FORTREE CITY"), COMPOUND_STRING("before WINONA")}},
        {5, 4, 1, 5, .words = {COMPOUND_STRING("second trial"), COMPOUND_STRING("MEGA EVOLUTION")}},
        {5, 4, 2, 5, .words = {COMPOUND_STRING("WINONA's BADGE"), COMPOUND_STRING("LILYCOVE CITY's")}},
        {6, 4, 2, 5, .words = {COMPOUND_STRING("is waiting"), COMPOUND_STRING("LILYCOVE CITY")}},
        {6, 5, 2, 5, .words = {COMPOUND_STRING("MOSSDEEP CITY"), COMPOUND_STRING("before TATE AND LIZA")}},
        {6, 5, 2, 6, .words = {COMPOUND_STRING("will phone you"), COMPOUND_STRING("TATE AND LIZA's BADGE")}},
        {7, 5, 2, 6, .words = {COMPOUND_STRING("will be on SOOTOPOLIS"), COMPOUND_STRING("SEAFLOOR CAVERN")}},
        {7, 5, 3, 6, .cavern = TRUE, .shore = TRUE, .words = {COMPOUND_STRING("east shore"), COMPOUND_STRING("four GYM LEADERS")}},
        {7, 5, 3, 6, .cavern = TRUE, .words = {COMPOUND_STRING("SOOTOPOLIS CITY"), COMPOUND_STRING("before JUAN")}},
        {7, 5, 3, 7, .cavern = TRUE, .words = {COMPOUND_STRING("JUAN's BADGE"), COMPOUND_STRING("EVER GRANDE CITY's")}},
        {8, 5, 3, 7, .cavern = TRUE, .words = {COMPOUND_STRING("is waiting"), COMPOUND_STRING("EVER GRANDE CITY")}},
        {8, 6, 3, 7, .cavern = TRUE, .words = {COMPOUND_STRING("will be in LITTLEROOT"), COMPOUND_STRING("once you are the CHAMPION")}},
        {8, 6, 3, 7, .cavern = TRUE, .champion = TRUE, .words = {COMPOUND_STRING("waits in LITTLEROOT"), COMPOUND_STRING("say goodbye")}},
        {8, 6, 3, 7, .cavern = TRUE, .champion = TRUE, .goodbye = TRUE, .words = {COMPOUND_STRING("has taught you"), COMPOUND_STRING("up to you")}},
    };
    u8 *text = Alloc(1000), *before = AllocZeroed(1000);
    u32 state;

    VarSet(VAR_MONOTYPE, TYPE_FIRE);
    before[0] = EOS;
    for (u32 i = 0; i < ARRAY_COUNT(sStages); i++)
    {
        SetBadges(sStages[i].badges);
        VarSet(VAR_MONOTYPE_MENTOR, sStages[i].scenes);
        VarSet(VAR_MONOTYPE_TRIALS, sStages[i].trials);
        VarSet(VAR_MONOTYPE_GYM_TIPS, sStages[i].heard == 0 ? 0 : ((2 << sStages[i].heard) - 2) << 8);
        sStages[i].cavern ? FlagSet(FLAG_KYOGRE_ESCAPED_SEAFLOOR_CAVERN) : FlagClear(FLAG_KYOGRE_ESCAPED_SEAFLOOR_CAVERN);
        sStages[i].shore ? FlagClear(FLAG_HIDE_SOOTOPOLIS_CITY_LEADERS) : FlagSet(FLAG_HIDE_SOOTOPOLIS_CITY_LEADERS);
        sStages[i].champion ? FlagSet(FLAG_SYS_GAME_CLEAR) : FlagClear(FLAG_SYS_GAME_CLEAR);
        sStages[i].goodbye ? FlagSet(FLAG_MENTOR_SAID_GOODBYE) : FlagClear(FLAG_MENTOR_SAID_GOODBYE);
        state = BufferMonotypeQuestEntry(QUEST_MENTOR);
        EXPECT_EQ(state, sStages[i].goodbye ? 2 : 1);
        StringCopy(text, gStringVar4);
        EXPECT(TextFits(text));
        for (u8 *c = text; *c != EOS; c++)
        {
            if (*c == CHAR_NEWLINE || *c == CHAR_PROMPT_SCROLL || *c == CHAR_PROMPT_CLEAR)
                *c = CHAR_SPACE;
        }
        EXPECT_NE(StringCompare(text, before), 0); // its own line
        EXPECT(TextContains(text, sStages[i].words[0]));
        EXPECT(TextContains(text, sStages[i].words[1]));
        StringCopy(before, text);
    }
    Free(text);
    Free(before);
    SetBadges(0);
    VarSet(VAR_MONOTYPE_MENTOR, 0);
    VarSet(VAR_MONOTYPE_TRIALS, 0);
    VarSet(VAR_MONOTYPE_GYM_TIPS, 0);
    FlagClear(FLAG_KYOGRE_ESCAPED_SEAFLOOR_CAVERN);
    FlagClear(FLAG_SYS_GAME_CLEAR);
    FlagClear(FLAG_MENTOR_SAID_GOODBYE);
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
                    FlagSet(FLAG_BADGE01_GET + i);
                else
                    FlagClear(FLAG_BADGE01_GET + i);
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

TEST("Monotype: the exchange list has every type's lines, each once, from its earliest member of the type")
{
    u32 type, n, m, atStart;
    enum Species species, preEvo;

    for (type = 0; type < NUMBER_OF_MON_TYPES; type++)
    {
        if (type == TYPE_NONE || type == TYPE_MYSTERY || type == TYPE_STELLAR)
            continue;
        for (n = 1, atStart = 0; (species = GetMonotypeExchangeSpecies(type, n)) != SPECIES_NONE; n++)
        {
            const struct SpeciesInfo *info = &gSpeciesInfo[species];

            EXPECT(HasType(species, type));
            EXPECT(!info->isRestrictedLegendary && !info->isSubLegendary && !info->isMythical && !info->isUltraBeast && !info->isParadox);
            EXPECT_LE(GetMonotypeExchangeBadges(type, n), NUM_BADGES);
            preEvo = GetSpeciesPreEvolution(species);
            EXPECT(preEvo == SPECIES_NONE || !HasType(preEvo, type));
            for (m = 1; m < n; m++)
                EXPECT_NE(GetMonotypeExchangeSpecies(type, m), species);
            if (GetMonotypeWildMinLevel(species) > 13) // not before the first Gym
                EXPECT_GT(GetMonotypeExchangeBadges(type, n), 0);
            atStart += GetMonotypeExchangeBadges(type, n) == 0;
        }
        EXPECT_GE(n - 1, 30);
        EXPECT_GE(atStart, 10);
        for (m = 0; m < MONOTYPE_EARLY_PICKS && gMonotypeEarlyWildMons[type][m] != SPECIES_NONE; m++) // what is wild on the first routes is on it
        {
            for (n = 1; (species = GetMonotypeExchangeSpecies(type, n)) != SPECIES_NONE && species != gMonotypeEarlyWildMons[type][m]; n++)
                ;
            EXPECT_NE(species, SPECIES_NONE);
        }
    }
}

static u32 FindExchangeLine(u32 type, enum Species species)
{
    u32 n;

    for (n = 1; GetMonotypeExchangeSpecies(type, n) != species; n++)
        EXPECT_NE(GetMonotypeExchangeSpecies(type, n), SPECIES_NONE);
    return n;
}

TEST("Monotype: the exchange takes three off-type Pokémon from the PC for the one asked for, once and once more per Badge")
{
    struct Pokemon *party = gParties[B_TRAINER_PLAYER];
    struct Pokemon mon;
    enum Item item = ITEM_ORAN_BERRY;
    bool32 shiny;
    u32 i;

    VarSet(VAR_MONOTYPE, TYPE_FIRE);
    VarSet(VAR_STARTER_MON, 0);
    VarSet(VAR_MONOTYPE_EXCHANGES, 0);
    for (i = 0; i < NUM_BADGES; i++)
        FlagClear(FLAG_BADGE01_GET + i);
    ZeroPlayerPartyMons();
    ResetPokemonStorageSystem();
    ClearBag();
    CreateMon(&party[0], SPECIES_TORCHIC, 20, 0, OTID_STRUCT_PLAYER_ID);
    for (i = 0; i < 4; i++) // three Mudkip, the last shiny, two of them holding a Berry, and a Vulpix the aide won't take
    {
        CreateMon(&mon, i == 3 ? SPECIES_VULPIX : SPECIES_MUDKIP, 10 + 10 * i, 0, OTID_STRUCT_PLAYER_ID);
        if (i < 2)
            SetMonData(&mon, MON_DATA_HELD_ITEM, &item);
        shiny = i == 2;
        SetMonData(&mon, MON_DATA_IS_SHINY, &shiny);
        SetBoxMonAt(0, i, &mon.box);
    }
    EXPECT_EQ(GetMonotypeExchangesLeft(), 1);
    EXPECT_EQ(StartMonotypeExchange(), 3);
    EXPECT(!IsMonotypeExchangeMon(GetBoxedMonPtr(0, 3)));
    EXPECT(!IsMonotypeExchangeMon(GetBoxedMonPtr(0, 4))); // an empty slot
    for (i = 0; i < 3; i++)
    {
        gSpecialVar_MonBoxId = 0;
        gSpecialVar_MonBoxPos = i;
        EXPECT(IsMonotypeExchangeMon(GetBoxedMonPtr(0, i)));
        EXPECT_EQ(RememberMonotypeExchangeMon(), i + 1);
        EXPECT(!IsMonotypeExchangeMon(GetBoxedMonPtr(0, i))); // can't be picked twice
        EXPECT_EQ(IsMonotypeExchangeMonSpecial(), i == 2);
    }
    EXPECT_EQ(DoMonotypeExchange(), MON_CANT_GIVE); // nothing asked for: nothing happens
    gSpecialVar_Result = FindExchangeLine(TYPE_FIRE, SPECIES_CHARMANDER); // a starter line: Badge 5
    SetMonotypeExchangeWanted();
    EXPECT_EQ(DoMonotypeExchange(), MON_CANT_GIVE);
    EXPECT_EQ(GetBoxMonDataAt(0, 0, MON_DATA_SPECIES), SPECIES_MUDKIP);
    gSpecialVar_Result = FindExchangeLine(TYPE_FIRE, SPECIES_GROWLITHE);
    SetMonotypeExchangeWanted();
    EXPECT_EQ(DoMonotypeExchange(), MON_GIVEN_TO_PARTY);
    for (i = 0; i < 3; i++)
        EXPECT_EQ(GetBoxMonDataAt(0, i, MON_DATA_SPECIES), SPECIES_NONE);
    EXPECT_EQ(GetBoxMonDataAt(0, 3, MON_DATA_SPECIES), SPECIES_VULPIX);
    EXPECT_EQ(GetMonData(&party[1], MON_DATA_SPECIES), SPECIES_GROWLITHE);
    EXPECT_EQ(GetMonData(&party[1], MON_DATA_LEVEL), 5);
    EXPECT(GetSetPokedexFlag(SpeciesToNationalPokedexNum(SPECIES_GROWLITHE), FLAG_GET_CAUGHT));
    EXPECT_EQ(gSpecialVar_0x8004, 2);
    EXPECT(CheckBagHasItem(ITEM_ORAN_BERRY, 2)); // what they held is back in the bag
    EXPECT_EQ(StartMonotypeExchange(), 0);
    EXPECT_EQ(GetMonotypeExchangesLeft(), 0);
    FlagSet(FLAG_BADGE01_GET);
    EXPECT_EQ(GetMonotypeExchangesLeft(), 1);
    FlagClear(FLAG_BADGE01_GET);
}

static void SetUpGiftTest(u32 type)
{
    VarSet(VAR_MONOTYPE, type);
    VarSet(VAR_STARTER_MON, 0);
    VarSet(VAR_MONOTYPE_EXCHANGES, 0);
    FlagClear(FLAG_RECEIVED_PETALBURG_GIFT);
    for (u32 i = 0; i < NUM_BADGES; i++)
        FlagClear(FLAG_BADGE01_GET + i);
    ZeroPlayerPartyMons();
    ResetPokemonStorageSystem();
    CreateMon(&gParties[B_TRAINER_PLAYER][0], gMonotypeStarters[type][0], 5, 0, OTID_STRUCT_PLAYER_ID);
    SetMap(MAP_PETALBURG_CITY_POKEMON_CENTER_1F);
}

TEST("Monotype: Petalburg's aide has a gift for the five types that are thin early, before the first Badge, there alone")
{
    for (u32 type = TYPE_NORMAL; type < NUMBER_OF_MON_TYPES; type++)
    {
        bool32 thin = type == TYPE_DRAGON || type == TYPE_FAIRY || type == TYPE_FIRE || type == TYPE_ICE || type == TYPE_STEEL;

        if (!IsValidMonotype(type))
            continue;
        SetUpGiftTest(type);
        EXPECT_EQ(IsMonotypeGiftHere(), thin);
        gSpecialVar_Result = 1; // the first line of a type's list opens without a Badge
        SetMonotypeExchangeWanted();
        if (!thin)
            EXPECT_EQ(DoMonotypeGift(), MON_CANT_GIVE);
        SetMap(MAP_OLDALE_TOWN_POKEMON_CENTER_1F);
        EXPECT(!IsMonotypeGiftHere());
        SetMap(MAP_PETALBURG_CITY_POKEMON_CENTER_1F);
        FlagSet(FLAG_BADGE02_GET); // any Badge
        EXPECT(!IsMonotypeGiftHere());
        EXPECT_EQ(DoMonotypeGift(), MON_CANT_GIVE);
        FlagClear(FLAG_BADGE02_GET);
    }
}

TEST("Monotype: Petalburg's gift is free, comes once, and leaves the exchange as it was")
{
    struct Pokemon *party = gParties[B_TRAINER_PLAYER];
    struct Pokemon mon;

    SetUpGiftTest(TYPE_DRAGON);
    CreateMon(&mon, SPECIES_MUDKIP, 10, 0, OTID_STRUCT_PLAYER_ID);
    SetBoxMonAt(0, 0, &mon.box);
    EXPECT_EQ(DoMonotypeGift(), MON_CANT_GIVE); // nothing chosen: nothing happens
    EXPECT(IsMonotypeGiftHere());
    gSpecialVar_Result = FindExchangeLine(TYPE_DRAGON, SPECIES_DRATINI); // a starter line: not before its Badges
    SetMonotypeExchangeWanted();
    EXPECT_EQ(DoMonotypeGift(), MON_CANT_GIVE);
    gSpecialVar_Result = FindExchangeLine(TYPE_DRAGON, SPECIES_DRUDDIGON);
    SetMonotypeExchangeWanted();
    EXPECT_EQ(DoMonotypeGift(), MON_GIVEN_TO_PARTY);
    EXPECT_EQ(GetMonData(&party[1], MON_DATA_SPECIES), SPECIES_DRUDDIGON);
    EXPECT_EQ(GetMonData(&party[1], MON_DATA_LEVEL), 5);
    EXPECT_EQ(GetBoxMonDataAt(0, 0, MON_DATA_SPECIES), SPECIES_MUDKIP); // nothing was taken for it
    EXPECT(!IsMonotypeGiftHere()); // once
    gSpecialVar_Result = FindExchangeLine(TYPE_DRAGON, SPECIES_DRUDDIGON);
    SetMonotypeExchangeWanted();
    EXPECT_EQ(DoMonotypeGift(), MON_CANT_GIVE);
    EXPECT_EQ(GetMonData(&party[2], MON_DATA_SPECIES), SPECIES_NONE);
    EXPECT_EQ(VarGet(VAR_MONOTYPE_EXCHANGES), 0);
    EXPECT_EQ(GetMonotypeExchangesLeft(), 1); // the exchange is still there
    EXPECT_EQ(StartMonotypeExchange(), 1);
}

TEST("Monotype: the quest log's Next Step tells of Petalburg's gift while it waits, and it fits the message box")
{
    u8 with[1000];

    SetUpGiftTest(TYPE_STEEL);
    FlagSet(FLAG_DEFEATED_RIVAL_ROUTE103);
    FlagSet(FLAG_SYS_POKEDEX_GET);
    FlagClear(FLAG_VISITED_RUSTBORO_CITY);
    VarSet(VAR_PETALBURG_CITY_STATE, 1);
    BufferMonotypeQuestEntry(QUEST_STORY);
    StringCopy(with, gStringVar4);
    EXPECT(TextFits(with));
    FlagSet(FLAG_RECEIVED_PETALBURG_GIFT);
    BufferMonotypeQuestEntry(QUEST_STORY);
    EXPECT_GT(StringLength(with), StringLength(gStringVar4));
    // Still told of in RUSTBORO, with the GYM: the way there first, then the first BADGE.
    FlagClear(FLAG_RECEIVED_PETALBURG_GIFT);
    FlagClear(FLAG_VISITED_RUSTBORO_CITY);
    EXPECT(NextStepSays(COMPOUND_STRING("has a free POKéMON")));
    EXPECT(NextStepSays(COMPOUND_STRING("PETALBURG WOODS")));
    FlagSet(FLAG_VISITED_RUSTBORO_CITY);
    EXPECT(NextStepSays(COMPOUND_STRING("Before that, see the PROFESSOR's aide")));
    FlagSet(FLAG_RECEIVED_PETALBURG_GIFT);
    EXPECT(NextStepSays(COMPOUND_STRING("Earn your first BADGE")));
    EXPECT(!NextStepSays(COMPOUND_STRING("PROFESSOR's aide")));
    FlagClear(FLAG_VISITED_RUSTBORO_CITY);
}

static bool32 EvolvesInto(enum Species species, enum Species target) // BaseForm is too slow for a loop
{
    const struct Evolution *evolutions = GetSpeciesEvolutions(species);

    if (species == target)
        return TRUE;
    for (u32 i = 0; evolutions != NULL && evolutions[i].method != EVOLUTIONS_END; i++)
    {
        if (EvolvesInto(evolutions[i].targetSpecies, target))
            return TRUE;
    }
    return FALSE;
}

// One evolves into the other.
static bool32 SharesFamily(enum Species a, enum Species b)
{
    return EvolvesInto(a, b) || EvolvesInto(b, a);
}

// The owner's condition (Dec 26): Petalburg's gift doubles nothing the run is given.
TEST("Monotype: Petalburg's gift is never of a family the run is given later, and the exchange still has those")
{
    static const u8 types[] = {TYPE_DRAGON, TYPE_FAIRY, TYPE_FIRE, TYPE_ICE, TYPE_STEEL};

    for (u32 i = 0; i < ARRAY_COUNT(types); i++)
    {
        u32 type = types[i], offered = 0, species;

        for (u32 n = 1; (species = GetMonotypeExchangeSpecies(type, n)) != SPECIES_NONE; n++)
        {
            bool32 doubled = SharesFamily(species, gMonotypeEggMons[type]) || SharesFamily(species, gMonotypeLegendaries[type]);

            for (u32 j = 0; j < 3; j++)
                doubled |= SharesFamily(species, gMonotypeStarters[type][j]);
            for (u32 j = 0; j < MONOTYPE_TRIALS; j++)
                doubled |= SharesFamily(species, GetMonotypeTrialInfo(type, j, 1));
            for (u32 j = 0; j < MONOTYPE_SPOTS; j++)
                doubled |= SharesFamily(species, GetMonotypeSpotLegendary(type, j));
            if (IsMonotypeGiftLine(type, n) && doubled)
                EXPECT_EQ(species, SPECIES_NONE); // prints the species
            if (GetMonotypeExchangeBadges(type, n) == 0 && !doubled)
                EXPECT(IsMonotypeGiftLine(type, n));
            offered += IsMonotypeGiftLine(type, n);
        }
        EXPECT_GE(offered, 10);
    }
    SetUpGiftTest(TYPE_STEEL);
    gSpecialVar_Result = FindExchangeLine(TYPE_STEEL, SPECIES_DURALUDON); // the Egg: not as the gift, chosen some other way
    SetMonotypeExchangeWanted();
    EXPECT_EQ(DoMonotypeGift(), MON_CANT_GIVE);
}

// Nobody should get two of a kind. A run is given its starter, Mr. Stone's Egg, three guardians, the
// Sky Pillar's legendary and the six spots': all of them different families. The early wild kinds are none of them either
// (the owner, Dec 26).
TEST("Monotype: no family is given twice, and no wild pick first appears after the run was given its family")
{
    for (u32 type = TYPE_NORMAL; type < NUMBER_OF_MON_TYPES; type++)
    {
        u16 given[3 + 1 + MONOTYPE_TRIALS + 1 + MONOTYPE_SPOTS];
        u8 stretch[ARRAY_COUNT(given)] = {0}; // from this many badges on
        u32 count = 0;

        if (!IsValidMonotype(type))
            continue;
        for (u32 i = 0; i < 3; i++)
            given[count++] = gMonotypeStarters[type][i];
        stretch[count] = 2;
        given[count++] = gMonotypeEggMons[type];
        for (u32 i = 0; i < MONOTYPE_TRIALS; i++)
        {
            stretch[count] = GetMonotypeTrialBadges(i);
            given[count++] = GetMonotypeTrialInfo(type, i, 1);
        }
        given[count++] = gMonotypeLegendaries[type];
        for (u32 i = 0; i < MONOTYPE_SPOTS; i++)
            given[count++] = GetMonotypeSpotLegendary(type, i);
        for (u32 i = 0; i < count; i++)
        {
            for (u32 j = 0; j < i; j++)
            {
                if (SharesFamily(given[i], given[j]))
                    EXPECT_EQ(given[i], SPECIES_NONE); // prints the species
            }
        }
        for (u32 i = 0; i < count; i++)
        {
            for (u32 j = 0; j < MONOTYPE_EARLY_PICKS; j++)
            {
                enum Species early = gMonotypeEarlyWildMons[type][j];

                if (early != SPECIES_NONE && SharesFamily(given[i], early))
                    EXPECT_EQ(early, SPECIES_NONE);
            }
        }
        for (u32 i = 3; i < 4 + MONOTYPE_TRIALS; i++)
        {
            for (u32 row = stretch[i]; row < NUM_BADGES; row++)
            {
                for (u32 k = 0; k < MONOTYPE_SEGMENT_PICKS && gMonotypeSegmentMons[type][row][k].species != SPECIES_NONE; k++)
                {
                    if (SharesFamily(given[i], gMonotypeSegmentMons[type][row][k].species))
                        EXPECT_EQ(given[i], SPECIES_NONE);
                }
            }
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
        FlagClear(FLAG_BADGE01_GET + i);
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
        FlagSet(FLAG_BADGE01_GET + i);
    EXPECT_EQ(GetMonotypeDenState(), 1);
    EXPECT(SetUpMonotypeDen());
    EXPECT_GT(VarGet(VAR_OBJ_GFX_ID_6), OBJ_EVENT_MON);
    EXPECT_EQ(GetMonData(&gParties[B_TRAINER_OPPONENT_A][0], MON_DATA_LEVEL), 24);
    FlagSet(FLAG_DAILY_TOTEM_DEN);
    EXPECT_EQ(GetMonotypeDenState(), 2);
    EXPECT(!SetUpMonotypeDen());
    EXPECT_EQ(BufferMonotypeQuestEntry(QUEST_DEN), 2);
}

TEST("Monotype: every evolution item the TM clerk sells can be used from the bag")
{
    u32 count = 0;

    for (enum Item item = ITEM_NONE; item < ITEMS_COUNT; item++)
    {
        if (GetItemShopCriteriaFunc(item) != ShopCriteria_EvoItemUnlocked)
            continue;
        count++;
        EXPECT_EQ(item, GetItemFieldFunc(item) == ItemUseOutOfBattle_EvolutionStone ? item : ITEM_NONE); // prints the item
    }
    EXPECT_GT(count, 20);
}

// The TM clerk's list (data/scripts/tm_shop.inc).
extern const u16 Common_TMShop_AllTMs[];

// Evolution items and partners that the clerk doesn't have to sell, each with the other way to the evolution. A test
// can't look through maps and scripts, so this list is kept by hand. An item's entry is the item, a partner's the
// species that has to be in the party.
static const u16 sNoShopEvoItems[] =
{
    ITEM_PRISM_SCALE,       // Feebas also evolves at Beauty 170: Pokéblocks, in Lilycove's Contest Lobby
    ITEM_OVAL_STONE,        // Happiny: the wild Chansey, a Normal pick after Badge 7, holds it half the time
    ITEM_DEEP_SEA_TOOTH,    // Clamperl: Captain Stern in Slateport gives this one or the Scale for the Scanner
    ITEM_DEEP_SEA_SCALE,
    ITEM_POKE_BALL,         // Nincada leaves a Shedinja: every Poké Mart sells the Ball
    ITEM_SCROLL_OF_DARKNESS, // Kubfu holds it at its legendary spot
    ITEM_SCROLL_OF_WATERS,  // Kubfu's other form: the Scroll is given in the Desert Ruins
    // NOT another way: no Sweet can be had, so Milcery (Fairy) stays as it is. Open, to be decided.
    ITEM_STRAWBERRY_SWEET, ITEM_LOVE_SWEET, ITEM_BERRY_SWEET, ITEM_CLOVER_SWEET, ITEM_FLOWER_SWEET, ITEM_STAR_SWEET,
    ITEM_RIBBON_SWEET,
};
static const u16 sEvoPartners[] =
{
    SPECIES_SHELMET,        // Karrablast: a wild Bug pick of the same stretch
    SPECIES_KARRABLAST,     // Shelmet: the same, the other way round
};

static bool32 IsInList(const u16 *list, u32 count, u32 value)
{
    for (u32 i = 0; i < count; i++)
    {
        if (list[i] == value)
            return TRUE;
    }
    return FALSE;
}

// On the clerk's list, and held back until its Badge if it has one.
static bool32 IsSoldByTMClerk(enum Item item)
{
    for (u32 i = 0; Common_TMShop_AllTMs[i] != ITEM_NONE; i++)
    {
        if (Common_TMShop_AllTMs[i] == item)
            return GetEvoItemShopBadges(item) == 0 || GetItemShopCriteriaFunc(item) == ShopCriteria_EvoItemUnlocked;
    }
    return FALSE;
}

// How many evolutions of `species` and of what it grows into, within the type, can't be had: they need an item that
// is neither sold nor excepted, or a partner that is not excepted or not of the type. Each is printed.
static u32 CountStuckEvolutions(enum Species species, enum Type type, u32 depth)
{
    const struct Evolution *evolutions = GetSpeciesEvolutions(species);
    u32 stuck = 0;

    for (u32 i = 0; evolutions != NULL && evolutions[i].method != EVOLUTIONS_END && depth < 3; i++)
    {
        enum Species target = evolutions[i].targetSpecies;
        bool32 needs = FALSE, met = FALSE, seen = FALSE;

        if (evolutions[i].method == EVO_NONE || IsRegionLocked(&evolutions[i]) || !HasType(target, type))
            continue;
        for (u32 j = 0; j < i; j++)
            seen |= evolutions[j].targetSpecies == target && !IsRegionLocked(&evolutions[j]);
        if (seen)
            continue;
        for (u32 j = i; evolutions[j].method != EVOLUTIONS_END; j++) // any of the ways to this one will do
        {
            const struct Evolution *way = &evolutions[j];
            enum Item item = way->method == EVO_ITEM ? way->param : ITEM_NONE;
            enum Species partner = SPECIES_NONE;
            bool32 otherType = FALSE;

            if (way->targetSpecies != target || IsRegionLocked(way))
                continue;
            for (u32 k = 0; way->params != NULL && way->params[k].condition != CONDITIONS_END; k++)
            {
                if (way->params[k].condition == IF_HOLD_ITEM || way->params[k].condition == IF_BAG_ITEM_COUNT)
                    item = way->params[k].arg1;
                if (way->params[k].condition == IF_SPECIES_IN_PARTY || way->params[k].condition == IF_TRADE_PARTNER_SPECIES)
                    partner = way->params[k].arg1;
                if (way->params[k].condition == IF_TYPE_IN_PARTY && way->params[k].arg1 != type)
                    otherType = TRUE;
            }
            if (item == ITEM_NONE && partner == SPECIES_NONE && !otherType)
                continue;
            needs = TRUE;
            if (otherType)
                continue;
            if (partner != SPECIES_NONE)
                met |= HasType(partner, type) && IsInList(sEvoPartners, ARRAY_COUNT(sEvoPartners), partner);
            else
                met |= IsSoldByTMClerk(item) || IsInList(sNoShopEvoItems, ARRAY_COUNT(sNoShopEvoItems), item);
        }
        if (needs && !met)
        {
            Test_MgbaPrintf("type %d: %S can't become %S", type, GetSpeciesName(species), GetSpeciesName(target));
            stuck++;
        }
        stuck += CountStuckEvolutions(target, type, depth + 1);
    }
    return stuck;
}

TEST("Monotype: every evolution of a pick that needs an item or a partner can be had")
{
    u32 type, stuck = 0;
    enum Species species;

    for (type = 0; type < NUMBER_OF_MON_TYPES; type++)
    {
        if (!IsValidMonotype(type))
            continue;
        for (u32 i = 0; i < 3; i++)
            stuck += CountStuckEvolutions(gMonotypeStarters[type][i], type, 0);
        for (u32 i = 0; i < MONOTYPE_EARLY_PICKS; i++)
            stuck += CountStuckEvolutions(gMonotypeEarlyWildMons[type][i], type, 0);
        for (u32 row = 0; row < NUM_BADGES; row++)
        {
            for (u32 i = 0; i < MONOTYPE_SEGMENT_PICKS; i++)
                stuck += CountStuckEvolutions(gMonotypeSegmentMons[type][row][i].species, type, 0);
        }
        for (u32 i = 0; i < MONOTYPE_RARE_PICKS; i++)
            stuck += CountStuckEvolutions(gMonotypeRareMons[type][i], type, 0);
        stuck += CountStuckEvolutions(gMonotypeEggMons[type], type, 0);
        for (u32 i = 0; i < MONOTYPE_TRIALS; i++)
            stuck += CountStuckEvolutions(GetMonotypeTrialInfo(type, i, 1), type, 0);
        stuck += CountStuckEvolutions(gMonotypeLegendaries[type], type, 0);
        for (u32 i = 0; i < MONOTYPE_SPOTS; i++)
            stuck += CountStuckEvolutions(GetMonotypeSpotLegendary(type, i), type, 0);
        for (u32 n = 1; (species = GetMonotypeExchangeSpecies(type, n)) != SPECIES_NONE; n++)
            stuck += CountStuckEvolutions(species, type, 0);
    }
    EXPECT_EQ(stuck, 0);
}

TEST("Monotype: each Gym Leader has a rematch team, tailored like the first fight")
{
    static const u16 rematches[][2] =
    {
        {TRAINER_ROXANNE_1, TRAINER_ROXANNE_5}, {TRAINER_BRAWLY_1, TRAINER_BRAWLY_5}, {TRAINER_WATTSON_1, TRAINER_WATTSON_5},
        {TRAINER_FLANNERY_1, TRAINER_FLANNERY_5}, {TRAINER_NORMAN_1, TRAINER_NORMAN_5}, {TRAINER_WINONA_1, TRAINER_WINONA_5},
        {TRAINER_TATE_AND_LIZA_1, TRAINER_TATE_AND_LIZA_5}, {TRAINER_JUAN_1, TRAINER_JUAN_5},
    };
    // The test build has its own trainer data, so the teams themselves are read from the ROM by
    // agents/sim/boss_teams.py; this pins which trainers get pairs and generated moves.
    for (u32 i = 0; i < ARRAY_COUNT(rematches); i++)
    {
        EXPECT(IsMonotypeGymRematch(GetTrainerStructFromId(rematches[i][1])));
        EXPECT(!IsMonotypeGymRematch(GetTrainerStructFromId(rematches[i][0])));
    }
    EXPECT(!IsMonotypeGymRematch(GetTrainerStructFromId(TRAINER_WALLACE)));
}

// Past four levels down a boss trades Pokémon or moves instead.
TEST("Monotype: no Gym, Elite Four member or Champion is more than four levels down against any type")
{
    static const u16 bosses[] = {TRAINER_ROXANNE_1, TRAINER_BRAWLY_1, TRAINER_WATTSON_1, TRAINER_FLANNERY_1, TRAINER_NORMAN_1, TRAINER_WINONA_1,
                                 TRAINER_TATE_AND_LIZA_1, TRAINER_JUAN_1, TRAINER_SIDNEY, TRAINER_PHOEBE, TRAINER_GLACIA, TRAINER_DRAKE, TRAINER_WALLACE};

    for (enum Type type = TYPE_NONE + 1; type < NUMBER_OF_MON_TYPES; type++)
    {
        VarSet(VAR_MONOTYPE, type);
        for (u32 i = 0; i < ARRAY_COUNT(bosses); i++)
            EXPECT(GetMonotypeBossLevelShift(GetTrainerStructFromId(bosses[i])) >= -4);
    }
    VarSet(VAR_MONOTYPE, TYPE_NONE);
}

// The game's own teams: the test build has other trainer data in gTrainers.
static const struct Trainer sGameTrainers[DIFFICULTY_COUNT][TRAINERS_COUNT] =
{
#include "../src/data/trainers.h"
};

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

// The second combined measurement, put into the game (the owner, Dec 29; BAL-034).
TEST("Monotype: the others of nine bosses stand nearer their ace, in the pairs and spares too")
{
    static const struct { u16 trainer; u8 own[PARTY_SIZE], size, listed[2]; } bosses[] = // listed: the first pair's levels
    {
        {TRAINER_FLANNERY_1, {33, 33, 31, 31, 33}, 5, {33, 33}},
        {TRAINER_NORMAN_1, {31, 31, 32, 33, 34}, 5, {32, 32}},
        {TRAINER_WINONA_1, {42, 42, 42, 42, 42, 42}, 6, {42, 42}},
        {TRAINER_TATE_AND_LIZA_1, {50, 50, 50, 50, 50, 50}, 6, {50, 50}},
        {TRAINER_JUAN_1, {59, 59, 58, 58, 59, 59}, 6, {58, 58}},
        {TRAINER_PHOEBE, {67, 67, 68, 68, 68, 68}, 6, {68, 68}},
        {TRAINER_GLACIA, {70, 70, 71, 71, 71, 71}, 6, {71, 71}},
        {TRAINER_DRAKE, {67, 67, 68, 69, 69, 70}, 6, {69, 69}},
        {TRAINER_WALLACE, {68, 68, 69, 70, 71, 72}, 6, {71, 71}},
    };

    for (u32 i = 0; i < ARRAY_COUNT(bosses); i++)
    {
        const struct Trainer *trainer = &sGameTrainers[DIFFICULTY_NORMAL][bosses[i].trainer];

        EXPECT(trainer->partySize == bosses[i].size);
        for (u32 j = 0; j < bosses[i].size; j++)
            EXPECT_EQ(trainer->party[j].lvl, bosses[i].own[j]);
        for (u32 j = 0; j < 2; j++)
            EXPECT_EQ(trainer->party[bosses[i].size + j].lvl, bosses[i].listed[j]);
    }
}

TEST("Monotype: Roxanne, Winona and Tate & Liza send their own first two against every type, their rematches their pairs")
{
    static const struct { u8 row; u16 first, rematch; u8 type; } gyms[] = // type: one that faced the first pair
    {
        {0, TRAINER_ROXANNE_1, TRAINER_ROXANNE_5, TYPE_FIGHTING},
        {5, TRAINER_WINONA_1, TRAINER_WINONA_5, TYPE_ELECTRIC},
        {6, TRAINER_TATE_AND_LIZA_1, TRAINER_TATE_AND_LIZA_5, TYPE_DARK},
    };
    u32 picks[PARTY_SIZE];

    for (u32 i = 0; i < ARRAY_COUNT(gyms); i++)
    {
        const struct Trainer *first = &sGameTrainers[DIFFICULTY_NORMAL][gyms[i].first];
        const struct Trainer *rematch = &sGameTrainers[DIFFICULTY_NORMAL][gyms[i].rematch];

        for (u32 type = TYPE_NONE + 1; type < NUMBER_OF_MON_TYPES; type++)
        {
            PickMonotypeBossParty(gyms[i].row, first, FALSE, type, picks, first->partySize);
            for (u32 j = 0; j < first->partySize; j++)
                EXPECT_EQ(picks[j], j);
        }
        PickMonotypeBossParty(gyms[i].row, rematch, TRUE, gyms[i].type, picks, rematch->partySize);
        EXPECT_EQ(picks[0], rematch->partySize);
        EXPECT_EQ(picks[1], rematch->partySize + 1);
    }
}

TEST("Monotype: Brawly and the rival on Route 110 play plainly, Wally on Victory Road, Sidney and Glacia sharply")
{
    static const u16 plain[] = {TRAINER_BRAWLY_1, TRAINER_BRENDAN_ROUTE_110_MUDKIP, TRAINER_BRENDAN_ROUTE_110_TREECKO, TRAINER_BRENDAN_ROUTE_110_TORCHIC,
                                TRAINER_MAY_ROUTE_110_MUDKIP, TRAINER_MAY_ROUTE_110_TREECKO, TRAINER_MAY_ROUTE_110_TORCHIC};
    static const u16 sharp[] = {TRAINER_WALLY_VR_1, TRAINER_SIDNEY, TRAINER_GLACIA};
    static const u16 asListed[] = {TRAINER_BRAWLY_5, TRAINER_WALLY_VR_2, TRAINER_WALLY_MAUVILLE, TRAINER_BRENDAN_ROUTE_119_MUDKIP, TRAINER_PHOEBE};
    const u64 more = AI_FLAG_BASIC_TRAINER | AI_FLAG_SMART_SWITCHING | AI_FLAG_PP_STALL_PREVENTION | AI_FLAG_WEIGH_ABILITY_PREDICTION;
    const u64 listed = AI_FLAG_BASIC_TRAINER | AI_FLAG_ACE_POKEMON;

    for (u32 i = 0; i < ARRAY_COUNT(plain); i++)
        EXPECT(GetMonotypeBossAiFlags(plain[i], listed) == (AI_FLAG_CHECK_BAD_MOVE | AI_FLAG_ACE_POKEMON));
    for (u32 i = 0; i < ARRAY_COUNT(sharp); i++)
        EXPECT(GetMonotypeBossAiFlags(sharp[i], listed) == (listed | more));
    for (u32 i = 0; i < ARRAY_COUNT(asListed); i++)
        EXPECT(GetMonotypeBossAiFlags(asListed[i], listed) == listed);
    // and the battle's AI asks for them
    gBattleTypeFlags = BATTLE_TYPE_TRAINER;
    gBattlerPositions[B_BATTLER_1] = B_POSITION_OPPONENT_LEFT;
    EXPECT((GetAiFlags(TRAINER_SIDNEY, B_BATTLER_1) & more) == more);
    EXPECT(!(GetAiFlags(TRAINER_BRAWLY_1, B_BATTLER_1) & (AI_FLAG_CHECK_VIABILITY | AI_FLAG_TRY_TO_FAINT)));
}

TEST("Monotype: the rival on Route 119, in Lilycove and at Ever Grande comes with one Pokémon fewer")
{
    static const struct { u16 trainer; u8 size, below; } fights[] = // below: the others, under the lead
    {
        {TRAINER_BRENDAN_ROUTE_119_MUDKIP, 3, 4},
        {TRAINER_MAY_LILYCOVE_TORCHIC, 4, 3},
        {TRAINER_BRENDAN_EVER_GRANDE, 5, 2},
    };
    struct Pokemon *party = gParties[B_TRAINER_OPPONENT_A];

    VarSet(VAR_MONOTYPE, TYPE_WATER);
    for (u32 i = 0; i < ARRAY_COUNT(fights); i++)
    {
        EXPECT_EQ(MonotypeBuildGeneratedBoss(party, GetTrainerStructFromId(fights[i].trainer)), fights[i].size);
        for (u32 j = 0; j + 1 < fights[i].size; j++)
            EXPECT_EQ(GetMonData(&party[j], MON_DATA_LEVEL), GetMonData(&party[fights[i].size - 1], MON_DATA_LEVEL) - fights[i].below);
        for (u32 j = fights[i].size; j < PARTY_SIZE; j++)
            EXPECT_EQ(GetMonData(&party[j], MON_DATA_SPECIES), SPECIES_NONE);
    }
    VarSet(VAR_MONOTYPE, TYPE_NONE);
}

// The owner, Dec 29: the rival's last team is one fewer and keeps its Mega. The lowest goes, of two alike the later one,
// but not the last of the highest (the ace) and not the holder of the Mega Stone.
TEST("Monotype: the Pokémon a team comes without is never the ace nor the Mega Stone's holder")
{
    struct Pokemon *party = gParties[B_TRAINER_OPPONENT_A];
    u16 stone = ITEM_SCEPTILITE;

    ZeroEnemyPartyMons();
    CreateMon(&party[0], SPECIES_ZIGZAGOON, 40, 0, OTID_STRUCT_PLAYER_ID);
    CreateMon(&party[1], SPECIES_SCEPTILE, 40, 0, OTID_STRUCT_PLAYER_ID);
    CreateMon(&party[2], SPECIES_SWAMPERT, 42, 0, OTID_STRUCT_PLAYER_ID);
    EXPECT_EQ(GetItemHoldEffect(stone), HOLD_EFFECT_MEGA_STONE);
    SetMonData(&party[1], MON_DATA_HELD_ITEM, &stone);
    EXPECT_EQ(MonotypeDropLowestMon(party, 3), 2); // without the stone the later of the two at 40, Sceptile, would go
    EXPECT_EQ(GetMonData(&party[0], MON_DATA_SPECIES), SPECIES_SCEPTILE);
    EXPECT_EQ(GetMonData(&party[0], MON_DATA_HELD_ITEM), ITEM_SCEPTILITE);
    EXPECT_EQ(GetMonData(&party[1], MON_DATA_SPECIES), SPECIES_SWAMPERT);
    EXPECT_EQ(GetMonData(&party[2], MON_DATA_SPECIES), SPECIES_NONE);
    EXPECT_EQ(MonotypeDropLowestMon(party, 2), 2); // the stone's holder and the ace: nobody may go
    ZeroEnemyPartyMons();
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

TEST("Monotype: Juan and the League have their harder teams: levels, held items, a sixth Pokémon and the shifts per type")
{
    static const struct { u16 trainer, sixth, sixthItem, ace, aceItem; u8 aceLevel; } bosses[] =
    {
        {TRAINER_JUAN_1, SPECIES_WALREIN, ITEM_LEFTOVERS, SPECIES_KINGDRA, ITEM_CHESTO_BERRY, 59},
        {TRAINER_SIDNEY, SPECIES_HOUNDOOM, ITEM_LIFE_ORB, SPECIES_ABSOL, ITEM_ABSOLITE, 67},
        {TRAINER_PHOEBE, SPECIES_DUSKNOIR, ITEM_LEFTOVERS, SPECIES_BANETTE, ITEM_BANETTITE, 68},
        {TRAINER_GLACIA, SPECIES_LAPRAS, ITEM_NONE, SPECIES_GLALIE, ITEM_GLALITITE, 71},
        {TRAINER_DRAKE, SPECIES_DRAGONITE, ITEM_NONE, SPECIES_SALAMENCE, ITEM_SALAMENCITE, 70},
        {TRAINER_WALLACE, SPECIES_MILOTIC, ITEM_LEFTOVERS, SPECIES_GYARADOS, ITEM_GYARADOSITE, 72},
    };
    static const struct { u16 trainer; u8 type; s8 shift; } shifts[] =
    {
        {TRAINER_JUAN_1, TYPE_FLYING, -3}, {TRAINER_JUAN_1, TYPE_DRAGON, -2}, {TRAINER_SIDNEY, TYPE_PSYCHIC, -4}, {TRAINER_PHOEBE, TYPE_PSYCHIC, -4},
        {TRAINER_GLACIA, TYPE_POISON, -1}, {TRAINER_DRAKE, TYPE_ELECTRIC, -3}, {TRAINER_WALLACE, TYPE_ICE, -4}, {TRAINER_WALLACE, TYPE_WATER, -3},
    };

    for (u32 i = 0; i < ARRAY_COUNT(bosses); i++)
    {
        const struct Trainer *trainer = &sGameTrainers[DIFFICULTY_NORMAL][bosses[i].trainer];

        EXPECT(trainer->partySize == PARTY_SIZE);
        EXPECT_EQ(trainer->party[4].species, bosses[i].sixth);
        EXPECT_EQ(trainer->party[4].heldItem, bosses[i].sixthItem);
        EXPECT_EQ(trainer->party[5].species, bosses[i].ace);
        EXPECT_EQ(trainer->party[5].heldItem, bosses[i].aceItem);
        EXPECT_EQ(trainer->party[5].lvl, bosses[i].aceLevel);
    }
    // Sidney's two spares against Psychic, where sMonotypeSwaps counts them from the end of his list.
    const struct Trainer *sidney = &sGameTrainers[DIFFICULTY_NORMAL][TRAINER_SIDNEY];
    EXPECT_EQ(sidney->party[sidney->poolSize - 1].species, SPECIES_LIEPARD);
    EXPECT_EQ(sidney->party[sidney->poolSize - 2].species, SPECIES_SKUNTANK);
    EXPECT_EQ(sidney->party[sidney->poolSize - 2].heldItem, ITEM_SITRUS_BERRY);
    for (u32 i = 0; i < ARRAY_COUNT(shifts); i++)
    {
        VarSet(VAR_MONOTYPE, shifts[i].type);
        EXPECT_EQ(GetMonotypeBossLevelShift(GetTrainerStructFromId(shifts[i].trainer)), shifts[i].shift);
    }
    VarSet(VAR_MONOTYPE, TYPE_NONE);
}

TEST("Monotype: the Leaders' rematch teams are Lv60, their aces Lv62")
{
    static const u16 rematches[] =
    {
        TRAINER_ROXANNE_5, TRAINER_BRAWLY_5, TRAINER_WATTSON_5, TRAINER_FLANNERY_5,
        TRAINER_NORMAN_5, TRAINER_WINONA_5, TRAINER_TATE_AND_LIZA_5, TRAINER_JUAN_5,
    };

    for (u32 i = 0; i < ARRAY_COUNT(rematches); i++)
    {
        const struct Trainer *trainer = &sGameTrainers[DIFFICULTY_NORMAL][rematches[i]];

        for (u32 j = 0; j < max(trainer->partySize, trainer->poolSize); j++)
            EXPECT(trainer->party[j].lvl == 60 || trainer->party[j].lvl == 62); // the swaps too
        EXPECT_EQ(trainer->party[PARTY_SIZE - 1].lvl, 62);
    }
}

TEST("Monotype: Roxanne and Brawly are a level higher against the types that beat them over 90%, the first fight only")
{
    VarSet(VAR_MONOTYPE, TYPE_ICE);
    EXPECT_EQ(GetMonotypeBossLevelShift(GetTrainerStructFromId(TRAINER_ROXANNE_1)), 1);
    EXPECT_EQ(GetMonotypeBossLevelShift(GetTrainerStructFromId(TRAINER_ROXANNE_5)), 0);
    EXPECT(GetMonotypeBossLevelShift(GetTrainerStructFromId(TRAINER_BRAWLY_1)) <= 0);
    VarSet(VAR_MONOTYPE, TYPE_PSYCHIC);
    EXPECT_EQ(GetMonotypeBossLevelShift(GetTrainerStructFromId(TRAINER_BRAWLY_1)), 1);
    VarSet(VAR_MONOTYPE, TYPE_ROCK);
    EXPECT_EQ(GetMonotypeBossLevelShift(GetTrainerStructFromId(TRAINER_ROXANNE_1)), 0);
    VarSet(VAR_MONOTYPE, TYPE_NONE);
    EXPECT_EQ(GetMonotypeBossLevelShift(GetTrainerStructFromId(TRAINER_ROXANNE_1)), 0);
}

// The owner's picks after 159 played games (tickets BAL-006, 009, 010, 012 to 014 and 016).
TEST("Monotype: Roxanne and Brawly are two levels lower, their Gyms' trainers still under them")
{
    static const struct { u16 leader; u8 ace; u16 trainers[6]; } gyms[] =
    {
        {TRAINER_ROXANNE_1, 11, {TRAINER_JOSH, TRAINER_TOMMY, TRAINER_MARC}},
        {TRAINER_BRAWLY_1, 16, {TRAINER_TAKAO, TRAINER_JOCELYN, TRAINER_LAURA, TRAINER_BRENDEN, TRAINER_CRISTIAN, TRAINER_LILITH}},
    };

    for (u32 i = 0; i < ARRAY_COUNT(gyms); i++)
    {
        const struct Trainer *leader = &sGameTrainers[DIFFICULTY_NORMAL][gyms[i].leader];

        EXPECT_EQ(leader->party[leader->partySize - 1].lvl, gyms[i].ace);
        for (u32 j = 0; j < leader->poolSize; j++)
            EXPECT_LE(leader->party[j].lvl, gyms[i].ace);
        for (u32 j = 0; j < ARRAY_COUNT(gyms[i].trainers) && gyms[i].trainers[j] != TRAINER_NONE; j++)
        {
            const struct Trainer *trainer = &sGameTrainers[DIFFICULTY_NORMAL][gyms[i].trainers[j]];

            for (u32 k = 0; k < trainer->partySize; k++)
                EXPECT_LE(trainer->party[k].lvl + 2, gyms[i].ace);
        }
    }
}

TEST("Monotype: no Leader is raised against a type that loses to them, and Tate & Liza are against the types that always won")
{
    static const struct { u16 trainer; u8 type; s8 shift; } shifts[] =
    {
        {TRAINER_WINONA_1, TYPE_GRASS, 0}, {TRAINER_WINONA_1, TYPE_DARK, 0}, {TRAINER_FLANNERY_1, TYPE_DRAGON, 0}, {TRAINER_NORMAN_1, TYPE_ICE, 0},
        {TRAINER_JUAN_1, TYPE_POISON, 0}, {TRAINER_JUAN_1, TYPE_ICE, -1}, {TRAINER_JUAN_1, TYPE_GRASS, 0}, {TRAINER_JUAN_1, TYPE_ELECTRIC, 0},
        {TRAINER_JUAN_1, TYPE_GHOST, 0}, {TRAINER_JUAN_1, TYPE_PSYCHIC, 1}, {TRAINER_JUAN_1, TYPE_ROCK, -4},
        {TRAINER_TATE_AND_LIZA_1, TYPE_DARK, 3}, {TRAINER_TATE_AND_LIZA_1, TYPE_GHOST, 3}, {TRAINER_TATE_AND_LIZA_1, TYPE_STEEL, 3},
        {TRAINER_TATE_AND_LIZA_1, TYPE_BUG, 1}, {TRAINER_TATE_AND_LIZA_1, TYPE_FIRE, 1},
    };

    for (u32 i = 0; i < ARRAY_COUNT(shifts); i++)
    {
        VarSet(VAR_MONOTYPE, shifts[i].type);
        EXPECT_EQ(GetMonotypeBossLevelShift(GetTrainerStructFromId(shifts[i].trainer)), shifts[i].shift);
    }
    VarSet(VAR_MONOTYPE, TYPE_NONE);
}

TEST("Monotype: the rival and Wally are not raised against the types that lose to them, and the rival in Rustboro is a level lower")
{
    // Fighting in Rustboro (two) and Dark on Route 110 (one) also have levels taken off: they still lost nearly every try.
    // The lead, two levels above the rest, comes out last.
    static const struct { u16 trainer; u8 type, size, ace; } fights[] =
    {
        {TRAINER_MAY_RUSTBORO_TORCHIC, TYPE_FIGHTING, 2, 13}, {TRAINER_MAY_RUSTBORO_TORCHIC, TYPE_BUG, 2, 15}, {TRAINER_BRENDAN_RUSTBORO_MUDKIP, TYPE_GHOST, 2, 15},
        {TRAINER_MAY_RUSTBORO_TORCHIC, TYPE_WATER, 2, 15}, {TRAINER_MAY_RUSTBORO_TORCHIC, TYPE_NORMAL, 2, 16},
        {TRAINER_MAY_ROUTE_110_TORCHIC, TYPE_ELECTRIC, 3, 20}, {TRAINER_MAY_ROUTE_110_TORCHIC, TYPE_DARK, 3, 19}, {TRAINER_MAY_ROUTE_110_TORCHIC, TYPE_NORMAL, 3, 19},
        {TRAINER_WALLY_MAUVILLE, TYPE_GRASS, 3, 21}, {TRAINER_WALLY_MAUVILLE, TYPE_DRAGON, 3, 21}, {TRAINER_WALLY_MAUVILLE, TYPE_BUG, 3, 23},
    };
    struct Pokemon *party = gParties[B_TRAINER_OPPONENT_A];

    for (u32 i = 0; i < ARRAY_COUNT(fights); i++)
    {
        VarSet(VAR_MONOTYPE, fights[i].type);
        EXPECT_EQ(MonotypeBuildGeneratedBoss(party, GetTrainerStructFromId(fights[i].trainer)), fights[i].size);
        EXPECT_EQ(GetMonData(&party[fights[i].size - 1], MON_DATA_LEVEL), fights[i].ace);
    }
    // At Lv20 the lead against Dark was a Lucario, and that fight was lost nearly every time.
    VarSet(VAR_MONOTYPE, TYPE_DARK);
    MonotypeBuildGeneratedBoss(party, GetTrainerStructFromId(TRAINER_BRENDAN_ROUTE_110_MUDKIP));
    EXPECT_EQ(GetMonData(&party[2], MON_DATA_SPECIES), SPECIES_RIOLU);
    VarSet(VAR_MONOTYPE, TYPE_NONE);
}

TEST("Monotype: Tate & Liza switch, and Wallace switches and has better held items on his two weakest Pokémon")
{
    static const struct { u16 species, item, move; } sets[] =
    {
        {SPECIES_WAILORD, ITEM_CHOICE_SCARF, MOVE_EARTHQUAKE}, {SPECIES_SEAKING, ITEM_CHOICE_BAND, MOVE_MEGAHORN},
    };
    const struct Trainer *twins = &sGameTrainers[DIFFICULTY_NORMAL][TRAINER_TATE_AND_LIZA_1];
    const struct Trainer *wallace = &sGameTrainers[DIFFICULTY_NORMAL][TRAINER_WALLACE];

    EXPECT(twins->aiFlags & AI_FLAG_SMART_SWITCHING);
    EXPECT(wallace->aiFlags & AI_FLAG_SMART_SWITCHING);
    for (u32 i = 0; i < ARRAY_COUNT(sets); i++)
    {
        const struct TrainerMon *mon = NULL;
        bool32 knows = FALSE;

        for (u32 j = 0; j < wallace->poolSize; j++)
        {
            if (wallace->party[j].species == sets[i].species)
                mon = &wallace->party[j];
        }
        ASSUME(mon != NULL);
        EXPECT_EQ(mon->heldItem, sets[i].item);
        for (u32 j = 0; j < MAX_MON_MOVES; j++)
            knows |= mon->moves[j] == sets[i].move;
        EXPECT(knows);
    }
}

TEST("Monotype: Maxie at the Space Center and Archie in the Seafloor Cavern stand at the player's level, under the next Leader")
{
    static const struct { u16 trainer; u8 ace, below; } bosses[] =
    {
        {TRAINER_MAXIE_MOSSDEEP, 52, 59}, {TRAINER_ARCHIE, 50, 59},
    };

    for (u32 i = 0; i < ARRAY_COUNT(bosses); i++)
    {
        const struct Trainer *trainer = &sGameTrainers[DIFFICULTY_NORMAL][bosses[i].trainer];
        u32 items = 0;

        EXPECT_EQ(trainer->party[trainer->partySize - 1].lvl, bosses[i].ace);
        for (u32 j = 0; j < trainer->partySize; j++)
        {
            EXPECT_GE(trainer->party[j].lvl, 47);
            EXPECT_LT(trainer->party[j].lvl, bosses[i].below);
            items += trainer->party[j].heldItem != ITEM_NONE;
        }
        EXPECT_GE(items, 2);
    }
}

TEST("Monotype: the four in-game trades ask for and give Pokémon of the player's type")
{
    u16 give, want;

    VarSet(VAR_MONOTYPE, TYPE_NONE);
    EXPECT(!GetMonotypeTrade(0, &give, &want)); // no type picked: Emerald's own trades
    for (u32 type = 0; type < NUMBER_OF_MON_TYPES; type++)
    {
        if (GetMonotypeMentorName(type) == NULL)
            continue;
        VarSet(VAR_MONOTYPE, type);
        for (u32 trade = 0; trade < 4; trade++)
        {
            EXPECT(GetMonotypeTrade(trade, &give, &want));
            EXPECT(GetSpeciesType(give, 0) == type || GetSpeciesType(give, 1) == type);
            EXPECT(GetSpeciesType(want, 0) == type || GetSpeciesType(want, 1) == type);
        }
    }
    VarSet(VAR_MONOTYPE, TYPE_NONE);
}

// Whether "a" stands right before this species' name in the expanded text and the name begins with a vowel.
static bool32 HasAWithVowelName(const u8 *text, const u8 *name)
{
    u32 length = StringLength(name);
    u8 first = name[0] >= CHAR_a && name[0] <= CHAR_z ? name[0] - CHAR_a + CHAR_A : name[0];

    if (first != CHAR_A && first != CHAR_E && first != CHAR_I && first != CHAR_O && first != CHAR_U)
        return FALSE;
    for (u32 i = 0; text[i] != EOS; i++)
    {
        u8 before = i == 0 ? CHAR_SPACE : text[i - 1];
        u8 after = text[i + 1];

        if ((text[i] == CHAR_a || text[i] == CHAR_A)
         && (before == CHAR_SPACE || before == CHAR_NEWLINE || before == CHAR_PROMPT_SCROLL || before == CHAR_PROMPT_CLEAR)
         && (after == CHAR_SPACE || after == CHAR_NEWLINE || after == CHAR_PROMPT_SCROLL || after == CHAR_PROMPT_CLEAR)
         && StringCompareN(&text[i + 2], name, length) == 0)
            return TRUE;
    }
    return FALSE;
}

TEST("Monotype: no in-game trade line says \"a\" before a vowel, and each fits the message box, for every type")
{
    extern const u8 RustboroCity_House1_Text_IllTradeIfYouWant[], RustboroCity_House1_Text_DoesntLookLikeMonToMe[];
    extern const u8 FortreeCity_House1_Text_YouWillTradeWontYou[], FortreeCity_House1_Text_MonYouTakeCare[], FortreeCity_House1_Text_ThisIsntAMon[];
    extern const u8 PacifidlogTown_House3_Text_WillingToTradeIt[], PacifidlogTown_House3_Text_ItsSubtlyDifferentThankYou[], PacifidlogTown_House3_Text_WontAcceptAnyLessThanRealMon[];
    extern const u8 BattleFrontier_Lounge6_Text_WouldYouLikeToTrade[], BattleFrontier_Lounge6_Text_PromiseIllBeGoodToIt[], BattleFrontier_Lounge6_Text_DontTradeForAnythingButMon[];
    u16 GetInGameTradeSpeciesInfo(void);
    const struct { u32 trade; const u8 *text; } lines[] =
    {
        {INGAME_TRADE_SEEDOT, RustboroCity_House1_Text_IllTradeIfYouWant},
        {INGAME_TRADE_SEEDOT, RustboroCity_House1_Text_DoesntLookLikeMonToMe},
        {INGAME_TRADE_PLUSLE, FortreeCity_House1_Text_YouWillTradeWontYou},
        {INGAME_TRADE_PLUSLE, FortreeCity_House1_Text_MonYouTakeCare},
        {INGAME_TRADE_PLUSLE, FortreeCity_House1_Text_ThisIsntAMon},
        {INGAME_TRADE_HORSEA, PacifidlogTown_House3_Text_WillingToTradeIt},
        {INGAME_TRADE_HORSEA, PacifidlogTown_House3_Text_ItsSubtlyDifferentThankYou},
        {INGAME_TRADE_HORSEA, PacifidlogTown_House3_Text_WontAcceptAnyLessThanRealMon},
        {INGAME_TRADE_MEOWTH, BattleFrontier_Lounge6_Text_WouldYouLikeToTrade},
        {INGAME_TRADE_MEOWTH, BattleFrontier_Lounge6_Text_PromiseIllBeGoodToIt},
        {INGAME_TRADE_MEOWTH, BattleFrontier_Lounge6_Text_DontTradeForAnythingButMon},
    };
    u32 wrong = 0;

    for (u32 type = 0; type < NUMBER_OF_MON_TYPES; type++)
    {
        if (GetMonotypeMentorName(type) == NULL)
            continue;
        VarSet(VAR_MONOTYPE, type);
        for (u32 i = 0; i < ARRAY_COUNT(lines); i++)
        {
            gSpecialVar_0x8005 = lines[i].trade;
            GetInGameTradeSpeciesInfo(); // the two names, as the game fills them in
            StringExpandPlaceholders(gStringVar4, lines[i].text);
            if (HasAWithVowelName(gStringVar4, gStringVar1) || HasAWithVowelName(gStringVar4, gStringVar2))
            {
                Test_MgbaPrintf("line %d says \"a\" before \"%S\" or \"%S\"", i, gStringVar1, gStringVar2);
                wrong++;
            }
            if (!TextFits(lines[i].text))
            {
                Test_MgbaPrintf("line %d is too wide with \"%S\" and \"%S\"", i, gStringVar1, gStringVar2);
                wrong++;
            }
        }
    }
    VarSet(VAR_MONOTYPE, TYPE_NONE);
    EXPECT_EQ(wrong, 0);
}

TEST("Monotype: the mentor's TMs for a lost Gym fight are all different attacks, and a party that can't learn one gets another")
{
    ZeroPlayerPartyMons(); // with nobody to teach, each Gym's first TM: those are all different
    for (u32 type = 0; type < NUMBER_OF_MON_TYPES; type++)
    {
        if (GetMonotypeMentorName(type) == NULL)
            continue; // not a type to pick
        for (u32 gym = 0; gym < NUM_BADGES; gym++)
        {
            u32 tm = GetMonotypeGymTm(type, gym);
            EXPECT(GetItemPocket(tm) == POCKET_TM_HM);
            EXPECT(GetMovePower(GetItemTMHMMoveId(tm)) != 0);
            for (u32 other = 0; other < gym; other++)
                EXPECT_NE(tm, GetMonotypeGymTm(type, other));
            for (u32 scene = 0; scene < 5; scene++)
                EXPECT_NE(tm, GetMonotypeMentorGift(type, scene));
        }
    }
    // A party that can't learn the first TM gets a spare it can learn (Ralts: no Water Pulse).
    EXPECT(!CanLearnTeachableMove(SPECIES_RALTS, GetItemTMHMMoveId(GetMonotypeGymTm(TYPE_FAIRY, 0))));
    CreateMon(&gParties[B_TRAINER_PLAYER][0], SPECIES_RALTS, 10, 0, OTID_STRUCT_PLAYER_ID);
    EXPECT(CanLearnTeachableMove(SPECIES_RALTS, GetItemTMHMMoveId(GetMonotypeGymTm(TYPE_FAIRY, 0))));
    ZeroPlayerPartyMons();
}

// The owner, Dec 28 (TXT-032): before a Gym the mentor advises, and hands over nothing.
TEST("Monotype: the mentor advises once before Gyms 2 to 8, while that Gym is the next one, and still has the TM for a loss")
{
    bool8 SetUpMonotypeGymTip(void);
    void SetMonotypeGymAdviceHeard(void);
    u32 gym;

    VarSet(VAR_MONOTYPE, TYPE_WATER);
    VarSet(VAR_MONOTYPE_GYM_TIPS, 0);
    SetBadges(0);
    for (gym = 0; gym < NUM_BADGES; gym++) // Roxanne's is part of Oldale's scene
    {
        gSpecialVar_0x8004 = gym;
        EXPECT(!SetUpMonotypeGymTip());
    }
    for (gym = 1; gym < NUM_BADGES; gym++)
    {
        SetBadges(gym);
        gSpecialVar_0x8004 = gym == 7 ? 1 : gym + 1; // the Gym after it, or one already won
        EXPECT(!SetUpMonotypeGymTip());
        gSpecialVar_0x8004 = gym;
        EXPECT(SetUpMonotypeGymTip());
        SetMonotypeGymAdviceHeard();
        EXPECT(!SetUpMonotypeGymTip()); // once
        EXPECT_EQ(VarGet(VAR_MONOTYPE_GYM_TIPS) & 0xFF, 0); // no TM is counted as handed over
    }
    // Having heard the advice doesn't cost the TM after a loss.
    ZeroPlayerPartyMons();
    ResetPokemonStorageSystem();
    EXPECT_EQ(BufferMonotypeLossAnswerFor(4, SPECIES_SNORLAX, ABILITY_THICK_FAT), MONOTYPE_ANSWER_TM_GIVE);
    SetBadges(0);
    VarSet(VAR_MONOTYPE_GYM_TIPS, 0);
}

static bool32 IsAdvisedMonOfType(u32 type, u32 gym, enum Species species)
{
    for (u32 i = 0; i < MONOTYPE_EARLY_PICKS; i++)
    {
        if (gMonotypeEarlyWildMons[type][i] == species || (gym == 0 && i < 3 && gMonotypeStarters[type][i] == species))
            return TRUE;
    }
    for (u32 stretch = 0; stretch < gym; stretch++)
    {
        for (u32 i = 0; i < MONOTYPE_SEGMENT_PICKS; i++)
        {
            if (gMonotypeSegmentMons[type][stretch][i].species == species)
                return TRUE;
        }
    }
    return FALSE;
}

TEST("Monotype: the mentor's advice before a Gym holds for every type: catchable by then, on sale by then, learnable")
{
    for (u32 type = 0; type < NUMBER_OF_MON_TYPES; type++)
    {
        if (GetMonotypeMentorName(type) == NULL)
            continue;
        VarSet(VAR_MONOTYPE, type);
        for (u32 gym = 0; gym < NUM_BADGES; gym++)
        {
            const struct MonotypeGymAdvice *advice = GetMonotypeGymAdvice(type, gym);

            EXPECT_NE(advice[1].species, SPECIES_NONE); // two or three
            for (u32 i = 0; i < MONOTYPE_ADVICE_PICKS && advice[i].species != SPECIES_NONE; i++)
            {
                enum Move move = GetItemTMHMMoveId(advice[i].tm);

                EXPECT(IsAdvisedMonOfType(type, gym, advice[i].species));
                EXPECT_EQ(GetItemPocket(advice[i].tm), POCKET_TM_HM);
                EXPECT_LE(GetItemTMHMIndex(advice[i].tm), gTMsForSaleByBadges[gym]);
                EXPECT(CanLearnTeachableMove(advice[i].species, move));
                EXPECT_NE(GetMovePower(move), 0);
                if (gym != 0)
                    EXPECT_NE(advice[i].map, 0);
                if (advice[i].map != 0)
                    EXPECT(IsPickOf(advice[i].map, advice[i].species));
                for (u32 scene = 0; scene < 5; scene++) // never one the mentor has given by then
                {
                    static const u8 sBadges[] = {0, 1, 2, 5, 6};

                    if (sBadges[scene] <= gym)
                        EXPECT_NE(advice[i].tm, GetMonotypeMentorGift(type, scene));
                }
            }
        }
    }
    VarSet(VAR_MONOTYPE, TYPE_NONE);
}

TEST("Monotype: the mentor's words before a Gym name the table's Pokémon, places and TMs, and fit the message box")
{
    void BufferMonotypeGymTip(void);
    u32 type, first = 0;
    u8 *text, name[40];

    PARAMETRIZE { first = 0; } // in sixths: all types at once passes the test's time limit
    PARAMETRIZE { first = 4; }
    PARAMETRIZE { first = 8; }
    PARAMETRIZE { first = 12; }
    PARAMETRIZE { first = 16; }
    PARAMETRIZE { first = 20; }
    text = Alloc(1000);
    StringCopy(gSaveBlock2Ptr->playerName, COMPOUND_STRING("WWWWWWW"));
    ZeroPlayerPartyMons(); // no team: the wild Pokémon are the table's own forms
    for (type = first; type < min(first + 4, NUMBER_OF_MON_TYPES); type++)
    {
        if (GetMonotypeMentorName(type) == NULL)
            continue;
        VarSet(VAR_MONOTYPE, type);
        for (u32 gym = 1; gym < NUM_BADGES; gym++)
        {
            const struct MonotypeGymAdvice *advice = GetMonotypeGymAdvice(type, gym);
            u32 picks = 0, said = 0;

            SetBadges(gym);
            gSpecialVar_0x8004 = gym;
            BufferMonotypeGymTip();
            EXPECT_LT(StringLength(gStringVar4), 1000);
            StringCopy(text, gStringVar4);
            EXPECT(TextFits(text));
            // the sentences may break anywhere: spaces for the breaks
            for (u8 *c = text; *c != EOS; c++)
            {
                if (*c == CHAR_NEWLINE || *c == CHAR_PROMPT_SCROLL || *c == CHAR_PROMPT_CLEAR)
                    *c = CHAR_SPACE;
            }
            for (; picks < MONOTYPE_ADVICE_PICKS && advice[picks].species != SPECIES_NONE; picks++)
            {
                u8 *end = StringCopy(name, COMPOUND_STRING("can learn "));

                BufferMonotypeCapitals(end, GetMoveName(GetItemTMHMMoveId(advice[picks].tm)));
                EXPECT(TextContains(text, name));
                BufferMonotypeCapitals(name, GetSpeciesName(advice[picks].species));
                EXPECT(TextContains(text, name));
                GetMapNameGeneric(name, Overworld_GetMapHeaderByGroupAndId(MAP_GROUP(advice[picks].map), MAP_NUM(advice[picks].map))->regionMapSectionId);
                EXPECT(TextContains(text, name));
            }
            for (u8 *c = text; *c != EOS; c++)
                said += StringCompareN(c, COMPOUND_STRING("can learn "), 10) == 0;
            EXPECT_EQ(said, picks); // and no others
            EXPECT(TextContains(text, COMPOUND_STRING("sells")));
        }
    }
    Free(text);
    SetBadges(0);
    VarSet(VAR_MONOTYPE, TYPE_NONE);
}

TEST("Monotype: the mentor's Hyper Training raises one stat once, and not an Egg's")
{
    struct Pokemon *mon = &gParties[B_TRAINER_PLAYER][0];
    u32 iv = 0, attack;

    CreateMon(mon, SPECIES_WOBBUFFET, 50, 0, OTID_STRUCT_PLAYER_ID);
    SetMonData(mon, MON_DATA_ATK_IV, &iv);
    CalculateMonStats(mon);
    attack = GetMonData(mon, MON_DATA_ATK);
    gSpecialVar_0x8004 = 0;
    gSpecialVar_Result = STAT_ATK;
    EXPECT(MonotypeHyperTrain());
    EXPECT_GT(GetMonData(mon, MON_DATA_ATK), attack);
    gSpecialVar_Result = STAT_ATK;
    EXPECT(!MonotypeHyperTrain()); // already at its best: the script keeps the Bottle Cap
    gSpecialVar_0x8004 = PARTY_SIZE;
    EXPECT(!MonotypeHyperTrain());
    EXPECT_EQ(GetMonotypeDenInfo(3, 3, 2), ITEM_BOTTLE_CAP); // every fourth day's den reward
    gSpecialVar_0x8004 = 0;
    gSpecialVar_Result = NUM_STATS; // a Gold Bottle Cap: every stat that is left
    attack = GetMonData(mon, MON_DATA_ATK);
    SetMonData(mon, MON_DATA_SPEED_IV, &iv);
    CalculateMonStats(mon);
    iv = GetMonData(mon, MON_DATA_SPEED);
    EXPECT(MonotypeHyperTrain());
    EXPECT_EQ(GetMonData(mon, MON_DATA_ATK), attack);
    EXPECT_GT(GetMonData(mon, MON_DATA_SPEED), iv);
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

TEST("Monotype: a bag saved with 30 item slots loads into the bigger pocket with nothing lost")
{
    struct Bag *bag = &gSaveBlock1Ptr->bag;
    struct ItemSlot *old = (struct ItemSlot *)bag;
    u32 rest = sizeof(*bag) / sizeof(*old) - BAG_ITEMS_COUNT;
    u32 after = gSaveBlock1Ptr->berryBlenderRecords[0];

    for (u32 i = 0; i < BAG_OLD_ITEMS_COUNT + rest; i++)
    {
        old[i].itemId = i + 1;
        old[i].quantity = i + 1000;
    }
    gSaveBlock1Ptr->bagLayout = 0;
    UpdateOldBagLayout();
    for (u32 run = 0; run < 2; run++) // the second time nothing may move
    {
        for (u32 i = 0; i < BAG_OLD_ITEMS_COUNT; i++)
            EXPECT_EQ(bag->items[i].itemId, i + 1);
        for (u32 i = BAG_OLD_ITEMS_COUNT; i < BAG_ITEMS_COUNT; i++)
            EXPECT_EQ(bag->items[i].itemId, ITEM_NONE);
        EXPECT_EQ(bag->keyItems[0].itemId, BAG_OLD_ITEMS_COUNT + 1);
        EXPECT_EQ(bag->berries[BAG_BERRIES_COUNT - 1].itemId, BAG_OLD_ITEMS_COUNT + rest);
        EXPECT_EQ(bag->berries[BAG_BERRIES_COUNT - 1].quantity, BAG_OLD_ITEMS_COUNT + rest + 999);
        UpdateOldBagLayout();
    }
    EXPECT_EQ(gSaveBlock1Ptr->berryBlenderRecords[0], after);
    ClearBag();
}

TEST("Monotype: a caught Low Key Toxtricity stays Low Key after the battle")
{
    struct Pokemon *mon = &gParties[B_TRAINER_PLAYER][0];
    enum Species species;

    PARAMETRIZE { species = SPECIES_TOXTRICITY_AMPED; }
    PARAMETRIZE { species = SPECIES_TOXTRICITY_LOW_KEY; }

    ZeroPlayerPartyMons();
    CreateMon(mon, species, 40, 0, OTID_STRUCT_PLAYER_ID);
    TryBoxMonFormChange(&mon->box, FORM_CHANGE_END_BATTLE);
    EXPECT_EQ(GetMonData(mon, MON_DATA_SPECIES), species);
    TryBoxMonFormChange(&mon->box, FORM_CHANGE_FAINT);
    EXPECT_EQ(GetMonData(mon, MON_DATA_SPECIES), species);
}

TEST("Monotype: the menus show Raging Bull as its user's type")
{
    static const struct { u16 species; u8 type; } breeds[] =
    {
        {SPECIES_TAUROS, TYPE_NORMAL},
        {SPECIES_TAUROS_PALDEA_COMBAT, TYPE_FIGHTING},
        {SPECIES_TAUROS_PALDEA_BLAZE, TYPE_FIRE},
        {SPECIES_TAUROS_PALDEA_AQUA, TYPE_WATER},
    };

    for (u32 i = 0; i < ARRAY_COUNT(breeds); i++)
    {
        ZeroPlayerPartyMons();
        CreatePartyMon(0, breeds[i].species);
        EXPECT_EQ(MonotypeShownMoveType(&gParties[B_TRAINER_PLAYER][0], MOVE_RAGING_BULL), breeds[i].type);
        EXPECT_EQ(MonotypeShownMoveType(&gParties[B_TRAINER_PLAYER][0], MOVE_TACKLE), TYPE_NORMAL);
    }
    ZeroPlayerPartyMons();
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

TEST("Monotype: every TM's text fits the Bag's three lines")
{
    u8 line[96];

    for (u32 tm = 1; tm <= NUM_ALL_MACHINES; tm++)
    {
        const u8 *str = GetItemDescription(GetTMHMItemId(tm));
        u32 lines = 0, widest = 0;

        do
        {
            u8 *end;

            for (end = line; *str != CHAR_NEWLINE && *str != EOS && end < &line[sizeof(line) - 1]; )
                *end++ = *str++;
            *end = EOS;
            widest = max(widest, GetStringWidth(FONT_NARROW, line, 0));
            lines++;
        } while (*str++ == CHAR_NEWLINE);
        EXPECT_LE(lines, 3);
        EXPECT_LE(widest, 108);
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
        FlagClear(FLAG_BADGE01_GET + i);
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

static u32 PicPixel(const u8 *pic, s32 x, s32 y)
{
    const u8 *tile = pic + ((y / 8) * 8 + x / 8) * TILE_SIZE_4BPP;

    return (tile[(y % 8) * 4 + (x % 8) / 2] >> ((x % 2) * 4)) & 0xF;
}

// How many places in the battler's picture miss the rim: a transparent pixel beside one of the Pokemon's own, or one
// of its own on the left, right or top edge of the frame. 0xFFFF: its palette has no rim colour.
static u32 CountRimHoles(enum BattlerId battler, const u8 *pic)
{
    u32 rim, holes = 0;
    u16 color = GetMonotypeRimColor(battler);
    s32 x, y;

    for (rim = 1; rim < 16 && gPlttBufferUnfaded[OBJ_PLTT_ID(battler) + rim] != color; rim++)
        ;
    if (rim == 16 || color == RGB_BLACK)
        return 0xFFFF;
    for (y = 0; y < 64; y++)
    {
        for (x = 0; x < 64; x++)
        {
            u32 pixel = PicPixel(pic, x, y);

            if (pixel != 0)
                holes += pixel != rim && (x == 0 || x == 63 || y == 0);
            else
                holes += (x > 0 && PicPixel(pic, x - 1, y) != 0 && PicPixel(pic, x - 1, y) != rim)
                      || (x < 63 && PicPixel(pic, x + 1, y) != 0 && PicPixel(pic, x + 1, y) != rim)
                      || (y > 0 && PicPixel(pic, x, y - 1) != 0 && PicPixel(pic, x, y - 1) != rim)
                      || (y < 63 && PicPixel(pic, x, y + 1) != 0 && PicPixel(pic, x, y + 1) != rim);
        }
    }
    return holes;
}

TEST("Monotype: the rim in the team's colour goes round the player's own Pokemon and no one else's")
{
    // Wailord and Barbaracle reach the edges of their frame, Swoobat uses all fifteen colours.
    static const u16 species[] = {SPECIES_GYARADOS, SPECIES_WAILORD, SPECIES_BARBARACLE, SPECIES_SWOOBAT};
    u8 *plain = Alloc(MON_PIC_SIZE * MAX_MON_PIC_FRAMES);
    bool32 inBattle = gMain.inBattle;
    u32 flags = gBattleTypeFlags;
    u32 i, type;

    AllocateBattleSpritesData();
    AllocateMonSpritesGfx();
    gBattleStruct = AllocZeroed(sizeof(*gBattleStruct));
    gMain.inBattle = TRUE; // IsContest() says yes outside a battle
    gBattleTypeFlags = 0;
    gBattlersCount = MAX_BATTLERS_COUNT;
    for (i = 0; i < MAX_BATTLERS_COUNT; i++)
    {
        gBattlerPositions[i] = i;
        gBattlerPartyIndexes[i] = i / 2;
    }

    VarSet(VAR_MONOTYPE, TYPE_WATER);
    for (i = 0; i < ARRAY_COUNT(species); i++)
    {
        struct Pokemon *mon = &gParties[B_TRAINER_PLAYER][0];

        CreatePartyMon(0, species[i]);
        BattleLoadMonSpriteGfx(mon, B_BATTLER_0);
        EXPECT_EQ(CountRimHoles(B_BATTLER_0, gMonSpritesGfxPtr->spritesGfx[B_POSITION_PLAYER_LEFT]), 0);
        // the second one of a double battle
        BattleLoadMonSpriteGfx(mon, B_BATTLER_2);
        EXPECT_EQ(CountRimHoles(B_BATTLER_2, gMonSpritesGfxPtr->spritesGfx[B_POSITION_PLAYER_RIGHT]), 0);
        // the foe's picture is the one in the game's files
        BattleLoadMonSpriteGfx(mon, B_BATTLER_1);
        HandleLoadSpecialPokePic(TRUE, plain, species[i], GetMonData(mon, MON_DATA_PERSONALITY));
        EXPECT_EQ(GetMonotypeRimColor(B_BATTLER_1), RGB_BLACK);
        EXPECT_EQ(memcmp(plain, gMonSpritesGfxPtr->spritesGfx[B_POSITION_OPPONENT_LEFT], MON_PIC_SIZE), 0);
    }

    // Each type has a colour of its own to show; no type chosen, no rim.
    for (type = TYPE_NORMAL; type < TYPE_STELLAR; type++)
    {
        if (!IsValidMonotype(type))
            continue;
        VarSet(VAR_MONOTYPE, type);
        EXPECT_NE(GetMonotypeRimColor(B_BATTLER_0), RGB_BLACK);
    }
    VarSet(VAR_MONOTYPE, TYPE_NONE);
    EXPECT_EQ(GetMonotypeRimColor(B_BATTLER_0), RGB_BLACK);

    // Wally's catching lesson is not the player's Pokemon, and a partner trainer's aren't either.
    VarSet(VAR_MONOTYPE, TYPE_WATER);
    gBattleTypeFlags = BATTLE_TYPE_CATCH_TUTORIAL;
    EXPECT_EQ(GetMonotypeRimColor(B_BATTLER_0), RGB_BLACK);
    gBattleTypeFlags = BATTLE_TYPE_DOUBLE | BATTLE_TYPE_TRAINER | BATTLE_TYPE_MULTI;
    EXPECT_NE(GetMonotypeRimColor(B_BATTLER_0), RGB_BLACK);
    EXPECT_EQ(GetMonotypeRimColor(B_BATTLER_2), RGB_BLACK);

    VarSet(VAR_MONOTYPE, TYPE_NONE);
    gBattleTypeFlags = flags;
    gMain.inBattle = inBattle;
    gBattlersCount = 0;
    TRY_FREE_AND_SET_NULL(gBattleStruct);
    FreeMonSpritesGfx();
    FreeBattleSpritesData();
    Free(plain);
}

// The party screen's cursor over two columns of three: every press lands on a card that is there, on CONFIRM or on
// CANCEL, and each of them can be reached from each.
TEST("Party grid: the cursor reaches every card and never an empty one")
{
    static const s8 dirs[] = {PARTY_GRID_UP, PARTY_GRID_DOWN, PARTY_GRID_LEFT, PARTY_GRID_RIGHT};
    for (u32 count = 1; count <= PARTY_SIZE; count++)
    {
        for (u32 confirm = FALSE; confirm <= TRUE; confirm++)
        {
            u32 valid = ((1 << count) - 1) | (confirm ? 1 << PARTY_SIZE : 0) | (1 << (PARTY_SIZE + 1));
            for (u32 start = 0; start < PARTY_SIZE + 2; start++)
            {
                if (!(valid & (1 << start)))
                    continue;
                // One bit a place and remembered column: the column is the last card's.
                u32 seen[2] = {0, 0};
                seen[start < PARTY_SIZE ? start % 2 : 0] = 1 << start;
                for (u32 round = 0; round < 16; round++)
                {
                    for (u32 column = 0; column < 2; column++)
                    {
                        for (u32 slot = 0; slot < PARTY_SIZE + 2; slot++)
                        {
                            for (u32 d = 0; (seen[column] & (1 << slot)) && d < ARRAY_COUNT(dirs); d++)
                            {
                                s32 next = MonotypePartyGridStep(slot, dirs[d], count, confirm, column);
                                EXPECT(next >= 0 && next < PARTY_SIZE + 2 && (valid & (1 << next)));
                                seen[next < PARTY_SIZE ? next % 2 : column] |= 1 << next;
                            }
                        }
                    }
                }
                EXPECT_EQ(seen[0] | seen[1], valid);
            }
        }
    }
    EXPECT_EQ(MonotypePartyGridStep(0, PARTY_GRID_DOWN, PARTY_SIZE, FALSE, 0), 2);
    EXPECT_EQ(MonotypePartyGridStep(2, PARTY_GRID_RIGHT, PARTY_SIZE, FALSE, 0), 3);
    EXPECT_EQ(MonotypePartyGridStep(5, PARTY_GRID_DOWN, PARTY_SIZE, FALSE, 1), PARTY_SIZE + 1);
    EXPECT_EQ(MonotypePartyGridStep(PARTY_SIZE + 1, PARTY_GRID_UP, PARTY_SIZE, FALSE, 1), 5);
}

TEST("Party grid: a tag battle's two party screens have the cards too")
{
    EXPECT(MonotypePartyGridLayout(PARTY_LAYOUT_MULTI));
    EXPECT(MonotypePartyGridLayout(PARTY_LAYOUT_MULTI_SHOWCASE));
}

// In the battle the places 0, 2 and 3 are yours and 1, 4 and 5 the partner's; before it 0 to 2 are yours.
TEST("Party grid: in a tag battle your cards are the left column, your partner's the right")
{
    u32 tag = 0, showcase = 0;
    for (u32 slot = 0; slot < PARTY_SIZE; slot++)
    {
        u32 cell = MonotypePartyCardCell(PARTY_LAYOUT_MULTI, slot);
        EXPECT_EQ(cell % 2, slot == 1 || slot == 4 || slot == 5);
        tag |= 1 << cell;
        cell = MonotypePartyCardCell(PARTY_LAYOUT_MULTI_SHOWCASE, slot);
        EXPECT_EQ(cell % 2, slot >= MULTI_PARTY_SIZE);
        showcase |= 1 << cell;
        EXPECT_EQ(MonotypePartyCardCell(PARTY_LAYOUT_SINGLE, slot), slot);
    }
    EXPECT_EQ(tag, (1 << PARTY_SIZE) - 1); // six places, six cards
    EXPECT_EQ(showcase, (1 << PARTY_SIZE) - 1);
    EXPECT_EQ(MonotypePartyCardCell(PARTY_LAYOUT_MULTI, PARTY_SIZE + 1), PARTY_SIZE + 1); // CANCEL
}

// Every team size of one to three on each side: from each Pokémon and CANCEL, each of them is reached and no other place.
TEST("Party grid: a tag battle's cursor reaches every Pokemon and never an empty place")
{
    static const s8 dirs[] = {PARTY_GRID_UP, PARTY_GRID_DOWN, PARTY_GRID_LEFT, PARTY_GRID_RIGHT};
    static const u8 sPlaces[2][MULTI_PARTY_SIZE] = {{0, 2, 3}, {1, 4, 5}};
    const u32 cancel = PARTY_SIZE + 1;

    for (u32 yours = 1; yours <= MULTI_PARTY_SIZE; yours++)
    {
        for (u32 theirs = 1; theirs <= MULTI_PARTY_SIZE; theirs++)
        {
            u32 taken = 0;
            for (u32 i = 0; i < yours; i++)
                taken |= 1 << sPlaces[0][i];
            for (u32 i = 0; i < theirs; i++)
                taken |= 1 << sPlaces[1][i];
            u32 valid = taken | (1 << cancel);

            for (u32 start = 0; start <= cancel; start++)
            {
                if (!(valid & (1 << start)))
                    continue;
                // A place and the last card the cursor stood on, which CANCEL goes back from.
                u32 seen[PARTY_SIZE] = {0};
                u32 reached = 1 << start;
                seen[start < PARTY_SIZE ? start : 0] = 1 << start;
                for (u32 round = 0; round < 16; round++)
                {
                    for (u32 last = 0; last < PARTY_SIZE; last++)
                    {
                        for (u32 slot = 0; slot <= cancel; slot++)
                        {
                            for (u32 d = 0; (seen[last] & (1 << slot)) && d < ARRAY_COUNT(dirs); d++)
                            {
                                s32 next = MonotypePartyTagStep(slot, dirs[d], taken, last);
                                EXPECT(next >= 0 && next <= cancel && (valid & (1 << next)));
                                seen[next < PARTY_SIZE ? next : last] |= 1 << next;
                                reached |= 1 << next;
                            }
                        }
                    }
                }
                EXPECT_EQ(reached, valid);
            }
        }
    }
    // Your two and the partner's three: down from your second goes to CANCEL, and left of the partner's third is no card.
    EXPECT_EQ(MonotypePartyTagStep(2, PARTY_GRID_DOWN, 0x37, 2), cancel);
    EXPECT_EQ(MonotypePartyTagStep(5, PARTY_GRID_LEFT, 0x37, 5), 5);
    EXPECT_EQ(MonotypePartyTagStep(cancel, PARTY_GRID_UP, 0x37, 0), 2);
    EXPECT_EQ(MonotypePartyTagStep(cancel, PARTY_GRID_UP, 0x37, 1), 5);
}

TEST("Party grid: the EXP bar goes from empty to full within a level")
{
    struct Pokemon *mon = &gParties[B_TRAINER_PLAYER][0];
    CreateMon(mon, SPECIES_GOLDUCK, 30, 0, OTID_STRUCT_PRESET(0));
    u32 rate = gSpeciesInfo[SPECIES_GOLDUCK].growthRate;
    u32 from = gExperienceTables[rate][30], to = gExperienceTables[rate][31], exp;
    EXPECT_EQ(MonotypePartyExpWidth(mon, 34), 0);
    exp = from + (to - from) / 2;
    SetMonData(mon, MON_DATA_EXP, &exp);
    EXPECT(MonotypePartyExpWidth(mon, 34) >= 16 && MonotypePartyExpWidth(mon, 34) <= 17);
    exp = to - 1;
    SetMonData(mon, MON_DATA_EXP, &exp);
    EXPECT(MonotypePartyExpWidth(mon, 34) >= 33);
    CreateMon(mon, SPECIES_GOLDUCK, MAX_LEVEL, 0, OTID_STRUCT_PRESET(0));
    EXPECT_EQ(MonotypePartyExpWidth(mon, 34), 0);
}

// The palettes in the ROM are the ones app/dev_scripts/monotype_rich_palettes.py makes, not the .pal files.
TEST("Monotype: Pokemon have the richer colours")
{
    static const u16 sMudkip[] = {0x5353, 0x3D20, 0x7284, 0x7B6F, 0x4563, 0x1860, 0x7B14, 0x7337,
                                  0x520C, 0x7FD6, 0x0114, 0x0DFD, 0x1EFF, 0x7FFF, 0x1D0A, 0x1860};
    static const u16 sMudkipShiny[] = {0x5353, 0x4C0C, 0x7DF9, 0x7EBF, 0x6514, 0x1844, 0x43BF, 0x63BF,
                                       0x023B, 0x7F5E, 0x0131, 0x0A1D, 0x2B1F, 0x7FFF, 0x1D0A, 0x1844};
    const u16 *normal = GetMonSpritePalFromSpecies(SPECIES_MUDKIP, FALSE, FALSE);
    const u16 *shiny = GetMonSpritePalFromSpecies(SPECIES_MUDKIP, TRUE, FALSE);
    u32 i;

    for (i = 0; i < ARRAY_COUNT(sMudkip); i++)
    {
        EXPECT_EQ(normal[i], sMudkip[i]);
        EXPECT_EQ(shiny[i], sMudkipShiny[i]);
    }
}

// The party menu prints a field move pale grey where choosing it would only say it can't be used (UI-010).
TEST("Monotype: a field move is greyed where it can't be used")
{
    struct MapHeader header = gMapHeader;
    u32 i;

    for (i = 0; i < NUM_BADGES; i++)
        FlagSet(FLAG_BADGE01_GET + i);
    FlagClear(FLAG_SYS_USE_FLASH);
    gPostMenuFieldCallback = NULL;
    gFieldCallback2 = NULL;

    // A route: Fly works, there is nothing to light and no cave to leave.
    gMapHeader.mapType = MAP_TYPE_ROUTE;
    gMapHeader.cave = FALSE;
    gMapHeader.allowEscaping = FALSE;
    EXPECT(MonotypeFieldMoveWorksHere(FIELD_MOVE_FLY));
    EXPECT(!MonotypeFieldMoveWorksHere(FIELD_MOVE_FLASH));
    EXPECT(!MonotypeFieldMoveWorksHere(FIELD_MOVE_DIG));

    // Indoors: neither.
    gMapHeader.mapType = MAP_TYPE_INDOOR;
    EXPECT(!MonotypeFieldMoveWorksHere(FIELD_MOVE_FLY));
    EXPECT(!MonotypeFieldMoveWorksHere(FIELD_MOVE_FLASH));

    // A dark cave: Flash until it is lit, Dig, not Fly.
    gMapHeader.mapType = MAP_TYPE_UNDERGROUND;
    gMapHeader.cave = TRUE;
    gMapHeader.allowEscaping = TRUE;
    EXPECT(!MonotypeFieldMoveWorksHere(FIELD_MOVE_FLY));
    EXPECT(MonotypeFieldMoveWorksHere(FIELD_MOVE_FLASH));
    EXPECT(MonotypeFieldMoveWorksHere(FIELD_MOVE_DIG));
    // Asking prepares nothing: no move is under way until one is chosen.
    EXPECT_EQ((uintptr_t)gPostMenuFieldCallback, 0);
    EXPECT_EQ((uintptr_t)gFieldCallback2, 0);
    FlagSet(FLAG_SYS_USE_FLASH);
    EXPECT(!MonotypeFieldMoveWorksHere(FIELD_MOVE_FLASH));

    // Without its Badge a move does not work anywhere.
    gMapHeader.mapType = MAP_TYPE_ROUTE;
    FlagClear(FLAG_BADGE03_GET);
    EXPECT(!MonotypeFieldMoveWorksHere(FIELD_MOVE_FLY));

    FlagClear(FLAG_SYS_USE_FLASH);
    for (i = 0; i < NUM_BADGES; i++)
        FlagClear(FLAG_BADGE01_GET + i);
    gMapHeader = header;
}

static void RunSprites(u32 frames)
{
    while (frames--)
        AnimateSprites();
}

// The START MEGA tab goes with the Mega trigger and nothing else (UI-025).
TEST("Monotype: START MEGA stands on the trigger only while a Mega Evolution is possible")
{
    u32 flags = gBattleTypeFlags, tab;
    const struct Sprite *trigger;

    ResetSpriteData();
    FreeAllSpritePalettes();
    gBattleStruct = AllocZeroed(sizeof(*gBattleStruct));
    gBattleStruct->gimmick.triggerSpriteId = 0xFF;
    gBattleTypeFlags = 0;
    gBattlersCount = 2;
    gBattlerPositions[B_BATTLER_0] = B_POSITION_PLAYER_LEFT;
    gHealthboxSpriteIds[B_BATTLER_0] = CreateSprite(&gDummySpriteTemplate, 158, 88, 0);

    gBattleStruct->gimmick.usableGimmick[B_BATTLER_0] = GIMMICK_NONE;
    CreateGimmickTriggerSprite(B_BATTLER_0);
    EXPECT_EQ(MonotypeMegaTabSpriteId(), MAX_SPRITES);

    gBattleStruct->gimmick.usableGimmick[B_BATTLER_0] = GIMMICK_MEGA;
    CreateGimmickTriggerSprite(B_BATTLER_0);
    tab = MonotypeMegaTabSpriteId();
    EXPECT_NE(tab, MAX_SPRITES);
    RunSprites(30); // the trigger slides out from behind the health box, the tab with it
    trigger = &gSprites[gBattleStruct->gimmick.triggerSpriteId];
    EXPECT_EQ(gSprites[tab].x, trigger->x - 4);
    EXPECT_EQ(gSprites[tab].y, trigger->y - 21);

    HideGimmickTriggerSprite(); // the move is chosen
    RunSprites(30);
    EXPECT_EQ(MonotypeMegaTabSpriteId(), MAX_SPRITES);

    // A double battle's second Pokemon has its partner's health box above the mark: the tab stands beside it.
    gBattleTypeFlags = BATTLE_TYPE_DOUBLE;
    gBattlerPositions[B_BATTLER_0] = B_POSITION_PLAYER_RIGHT;
    CreateGimmickTriggerSprite(B_BATTLER_0);
    tab = MonotypeMegaTabSpriteId();
    RunSprites(30);
    trigger = &gSprites[gBattleStruct->gimmick.triggerSpriteId];
    EXPECT_EQ(gSprites[tab].x, trigger->x - 26);
    DestroyGimmickTriggerSprite();
    EXPECT_EQ(MonotypeMegaTabSpriteId(), MAX_SPRITES);

    // One Mega Evolution a battle.
    gBattleStruct->gimmick.activated[B_BATTLER_0][GIMMICK_MEGA] = TRUE;
    CreateGimmickTriggerSprite(B_BATTLER_0);
    EXPECT_EQ(MonotypeMegaTabSpriteId(), MAX_SPRITES);

    gBattleTypeFlags = flags;
    gBattlersCount = 0;
    ResetSpriteData();
    FreeAllSpritePalettes();
    TRY_FREE_AND_SET_NULL(gBattleStruct);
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

TEST("Monotype: the aura's stage follows the Badges, and has a name for the Trainer Card")
{
    static const u8 stages[] = {MONOTYPE_AURA_ROOKIE, MONOTYPE_AURA_ROOKIE, MONOTYPE_AURA_ROOKIE,
                                MONOTYPE_AURA_EXPERT, MONOTYPE_AURA_EXPERT, MONOTYPE_AURA_EXPERT,
                                MONOTYPE_AURA_MASTER, MONOTYPE_AURA_MASTER, MONOTYPE_AURA_MASTER};
    u8 title[32];
    u32 badges, type, stage;

    for (badges = 0; badges <= NUM_BADGES; badges++)
    {
        SetBadges(badges);
        EXPECT_EQ(GetMonotypeAuraStage(), stages[badges]);
    }
    SetBadges(0);

    BufferMonotypeAuraTitle(title, TYPE_FIRE, MONOTYPE_AURA_MASTER);
    EXPECT_EQ(StringCompare(title, COMPOUND_STRING("Fire Master")), 0);
    for (type = TYPE_NORMAL; type < TYPE_STELLAR; type++)
    {
        if (!IsValidMonotype(type))
            continue;
        for (stage = MONOTYPE_AURA_ROOKIE; stage <= MONOTYPE_AURA_MASTER; stage++)
        {
            BufferMonotypeAuraTitle(title, type, stage);
            EXPECT_LE(StringLength(title), 15);
            EXPECT_LE(GetStringWidth(FONT_SMALL, title, 0), 96); // right of the word BADGES and its count
        }
    }
}

// The player's Pokemon as it stands in battle, its sprite included.
static void PutAuraMon(enum BattlerId battler, enum Species species)
{
    enum BattlerPosition position = GetBattlerPosition(battler);
    struct Sprite *sprite;

    CreatePartyMon(0, species);
    BattleLoadMonSpriteGfx(&gParties[B_TRAINER_PLAYER][0], battler);
    SetMultiuseSpriteTemplateToPokemon(species, position);
    gBattlerSpriteIds[battler] = CreateSprite(&gMultiuseSpriteTemplate, position == B_POSITION_PLAYER_RIGHT ? 90 : 72, 90, 30);
    sprite = &gSprites[gBattlerSpriteIds[battler]];
    sprite->oam.paletteNum = battler;
    sprite->callback = SpriteCallbackDummy;
    sprite->data[0] = battler;
    sprite->invisible = FALSE;
}

static void RunAura(u32 frames)
{
    while (frames-- != 0)
        MonotypeAuraUpdate();
}

static u32 CountSprites(void)
{
    u32 i, count = 0;

    for (i = 0; i < MAX_SPRITES; i++)
        count += gSprites[i].inUse;
    return count;
}

// A number for what is drawn in the aura's tiles; 0: nothing.
static u32 AuraTilesSum(u32 tag)
{
    u32 i, sum = 0, start = GetSpriteTileStartByTag(tag);
    const u32 *tiles = (const u32 *)(OBJ_VRAM0 + start * TILE_SIZE_4BPP);

    if (start == TAG_NONE)
        return 0;
    for (i = 0; i < 96 * TILE_SIZE_4BPP / 4; i++)
        sum = sum * 31 + tiles[i];
    return sum;
}

// How many pixels of the aura's tiles are drawn, those behind the Pokemon too.
static u32 CountAuraPixels(void)
{
    u32 i, count = 0, start = GetSpriteTileStartByTag(MONOTYPE_AURA_TAG);
    const u32 *tiles = (const u32 *)(OBJ_VRAM0 + start * TILE_SIZE_4BPP);

    for (i = 0; start != TAG_NONE && i < 96 * TILE_SIZE_4BPP * 2; i++)
        count += (tiles[i / 8] >> (i % 8 * 4)) % 16 != 0;
    return count;
}

// The same for a type's aura behind a Pokemon, once it stands whole.
static u32 AuraPixels(u32 type, enum Species species)
{
    u32 count;

    VarSet(VAR_MONOTYPE, type);
    ResetSpriteData();
    PutAuraMon(B_BATTLER_0, species);
    RunAura(80);
    count = CountAuraPixels();
    MonotypeAuraLetGo();
    return count;
}

static bool32 HasAura(void)
{
    return GetSpriteTileStartByTag(MONOTYPE_AURA_TAG) != TAG_NONE || GetSpriteTileStartByTag(MONOTYPE_AURA_TAG + 1) != TAG_NONE
        || IndexOfSpritePaletteTag(MONOTYPE_AURA_TAG) != 0xFF;
}

static void StartAuraTest(void)
{
    u32 i;

    ResetSpriteData();
    FreeAllSpritePalettes();
    ResetPaletteFade();
    gReservedSpritePaletteCount = MAX_BATTLERS_COUNT;
    AllocateBattleSpritesData();
    AllocateMonSpritesGfx();
    gBattleStruct = AllocZeroed(sizeof(*gBattleStruct));
    gMain.inBattle = TRUE; // IsContest() says yes outside a battle
    gAnimScriptActive = FALSE;
    gBattleTypeFlags = 0;
    gBattlersCount = 2;
    for (i = 0; i < MAX_BATTLERS_COUNT; i++)
    {
        gBattlerPositions[i] = i;
        gBattlerPartyIndexes[i] = i / 2;
        gBattlerSpriteIds[i] = MAX_SPRITES;
    }
}

static void EndAuraTest(void)
{
    VarSet(VAR_MONOTYPE, TYPE_NONE);
    SetBadges(0);
    gBattleTypeFlags = 0;
    gMain.inBattle = FALSE;
    gBattlersCount = 0;
    TRY_FREE_AND_SET_NULL(gBattleStruct);
    FreeMonSpritesGfx();
    FreeBattleSpritesData();
    ResetSpriteData();
    FreeAllSpritePalettes();
    gReservedSpritePaletteCount = 0;
}

TEST("Monotype: from Badge 6 on each type has an effect of its own behind the player's Pokemon, and gives everything back")
{
    u32 sums[NUMBER_OF_MON_TYPES] = {0};
    u32 type, other;
    struct Sprite *mon;

    StartAuraTest();
    for (type = TYPE_NORMAL; type < TYPE_STELLAR; type++)
    {
        if (!IsValidMonotype(type))
            continue;
        VarSet(VAR_MONOTYPE, type);
        SetBadges(6);
        ResetSpriteData();
        PutAuraMon(B_BATTLER_0, SPECIES_CHARIZARD);
        RunAura(80);
        sums[type] = AuraTilesSum(MONOTYPE_AURA_TAG);
        EXPECT_NE(sums[type], 0);
        for (other = TYPE_NORMAL; other < type; other++)
            EXPECT_NE(sums[type], sums[other]);
        EXPECT_EQ(CountSprites(), 2);
        MonotypeAuraLetGo();
        EXPECT_EQ(CountSprites(), 1);
        EXPECT(!HasAura());
    }
    EXPECT_EQ(GetMonotypeAuraEffect(TYPE_FIRE), MONOTYPE_AURA_FLAMES);
    EXPECT_EQ(GetMonotypeAuraEffect(TYPE_GHOST), MONOTYPE_AURA_VEIL);
    EXPECT_EQ(GetMonotypeAuraEffect(TYPE_ELECTRIC), MONOTYPE_AURA_SPARKS);
    EXPECT_EQ(GetMonotypeAuraEffect(TYPE_DARK), MONOTYPE_AURA_SMOKE);
    EXPECT_EQ(GetMonotypeAuraEffect(TYPE_DRAGON), MONOTYPE_AURA_BITS);

    // Not before the sixth Badge.
    SetBadges(5);
    PutAuraMon(B_BATTLER_0, SPECIES_CHARIZARD);
    RunAura(80);
    EXPECT(!HasAura());

    // It is hidden with its Pokemon, and gone while an animation runs.
    SetBadges(8);
    ResetSpriteData();
    PutAuraMon(B_BATTLER_0, SPECIES_CHARIZARD);
    mon = &gSprites[gBattlerSpriteIds[B_BATTLER_0]];
    RunAura(80);
    for (other = 0; other < MAX_SPRITES && (!gSprites[other].inUse || &gSprites[other] == mon); other++)
        ;
    ASSUME(other < MAX_SPRITES);
    EXPECT(!gSprites[other].invisible);
    EXPECT_EQ(gSprites[other].x, mon->x);
    mon->y2 = 2;
    RunAura(1);
    EXPECT_EQ(gSprites[other].y2, 2);
    mon->invisible = TRUE;
    RunAura(1);
    EXPECT(gSprites[other].invisible);
    mon->invisible = FALSE;
    gBattleSpritesDataPtr->battlerData[B_BATTLER_0].behindSubstitute = TRUE;
    RunAura(20);
    EXPECT(gSprites[other].invisible);
    gBattleSpritesDataPtr->battlerData[B_BATTLER_0].behindSubstitute = FALSE;
    MonotypeAuraLetGo();
    gAnimScriptActive = TRUE;
    RunAura(80);
    EXPECT(!HasAura());
    gAnimScriptActive = FALSE;
    RunAura(80);
    EXPECT(HasAura());

    // The last free palette is not the aura's to keep.
    for (type = 0; LoadSpritePaletteWithTag(gPlttBufferUnfaded, 0x7000 + type) != 0xFF; type++)
        ;
    RunAura(1);
    EXPECT(!HasAura());

    // The battle's end takes the rest.
    ResetSpriteData();
    FreeAllSpritePalettes();
    PutAuraMon(B_BATTLER_0, SPECIES_CHARIZARD);
    RunAura(80);
    EXPECT(HasAura());
    EndAuraTest();
    EXPECT(!HasAura());
}

TEST("Monotype: both own Pokemon have an aura in a double battle, no foe, no partner and no one without a rim has")
{
    StartAuraTest();
    VarSet(VAR_MONOTYPE, TYPE_WATER);
    SetBadges(8);
    gBattleTypeFlags = BATTLE_TYPE_DOUBLE;
    gBattlersCount = MAX_BATTLERS_COUNT;
    PutAuraMon(B_BATTLER_0, SPECIES_GYARADOS);
    PutAuraMon(B_BATTLER_2, SPECIES_GYARADOS);
    RunAura(80);
    EXPECT_NE(AuraTilesSum(MONOTYPE_AURA_TAG), 0);
    EXPECT_NE(AuraTilesSum(MONOTYPE_AURA_TAG + 1), 0);
    EXPECT_EQ(CountSprites(), 4);

    MonotypeAuraEnd();
    ResetSpriteData();
    gBattlerSpriteIds[B_BATTLER_0] = gBattlerSpriteIds[B_BATTLER_2] = MAX_SPRITES;
    PutAuraMon(B_BATTLER_1, SPECIES_GYARADOS);
    RunAura(80);
    EXPECT(!HasAura());

    gBattlerSpriteIds[B_BATTLER_1] = MAX_SPRITES;
    gBattleTypeFlags = BATTLE_TYPE_DOUBLE | BATTLE_TYPE_TRAINER | BATTLE_TYPE_MULTI; // the right one is a partner's
    PutAuraMon(B_BATTLER_2, SPECIES_GYARADOS);
    RunAura(80);
    EXPECT(!HasAura());

    gBattleTypeFlags = 0;
    VarSet(VAR_MONOTYPE, TYPE_NONE); // as with MONOTYPE_TEAM_RIM off: no rim
    PutAuraMon(B_BATTLER_0, SPECIES_GYARADOS);
    RunAura(80);
    EXPECT(!HasAura());
    EndAuraTest();
}

// ANI-031, the owner's pick: beside the others, Dark's six little clouds and Rock's seven stones read as specks. Behind
// a Charizard they drew 372 and 236 pixels; the smoke band draws about 1460, the two rows of stones 395.
TEST("Monotype: Dark's aura is a bank of smoke and Rock's has a second row of stones")
{
    u32 dark, rock;

    StartAuraTest();
    SetBadges(6);
    dark = AuraPixels(TYPE_DARK, SPECIES_CHARIZARD);
    rock = AuraPixels(TYPE_ROCK, SPECIES_CHARIZARD);
    EndAuraTest();
    EXPECT_GE(dark, 900);
    EXPECT_GE(rock, 320);
}

// ANI-033, the owner's pick: lightning strikes an Electric Pokemon. A bolt and its burst draw far more than the static
// that is left between two of them; the crackling outline there was before drew about the same at every moment.
TEST("Monotype: Electric's aura is struck by bolts, with only static between them")
{
    u32 frame, drawn, least = 0xFFFFFFFF, most = 0;

    StartAuraTest();
    SetBadges(6);
    VarSet(VAR_MONOTYPE, TYPE_ELECTRIC);
    ResetSpriteData();
    PutAuraMon(B_BATTLER_0, SPECIES_PIKACHU);
    RunAura(80);
    for (frame = 0; frame < 240; frame += 6) // six bolts
    {
        drawn = CountAuraPixels();
        least = min(least, drawn);
        most = max(most, drawn);
        RunAura(6);
    }
    MonotypeAuraLetGo();
    EndAuraTest();
    EXPECT_NE(least, 0);
    EXPECT_GE(most, least * 2);
}

// ANI-032: the pieces that only drifted change shape as they go. How many different pictures one turn of every movement
// (240 frames) draws; without the movements: Flying 3, Poison 3, Rock 3, Water 2. Dark's two clouds already differed
// one from the other, so curling adds no picture: only the eye sees it.
TEST("Monotype: the aura's drifting pieces change shape as they go: ripples, venom, tumbling stones, wobbling drops")
{
    static const u8 types[] = {TYPE_FLYING, TYPE_POISON, TYPE_ROCK, TYPE_WATER};
    u32 i, id, drawn[ARRAY_COUNT(types)] = {0};

    StartAuraTest();
    SetBadges(6);
    for (i = 0; i < ARRAY_COUNT(types); i++)
    {
        VarSet(VAR_MONOTYPE, types[i]);
        ResetSpriteData();
        PutAuraMon(B_BATTLER_0, SPECIES_CHARIZARD);
        gMonotypeAuraPictures = 0;
        RunAura(80 + 240);
        for (id = 0; id < 64; id++)
            drawn[i] += (gMonotypeAuraPictures >> id) & 1;
        MonotypeAuraLetGo();
    }
    EndAuraTest();
    EXPECT_EQ(drawn[0], 5); // a small streak, and two that ripple
    EXPECT_EQ(drawn[1], 4); // a stinger up, one up-left, one sideways, and the drop
    EXPECT_EQ(drawn[2], 6); // three stones, each both ways up
    EXPECT_EQ(drawn[3], 4); // two drops, each squashed too
}

TEST("Monotype: the aura finds its room when the free sprite tiles are in pieces, and still leaves some")
{
    // As in a tag battle: 290 free, in holes of 148 and 142, so nowhere the canvas' 96 and the 64 spare in a row.
    struct SpriteSheet first = {(const void *)ROM_START, 148 * TILE_SIZE_4BPP, 0x7100};
    struct SpriteSheet second = {(const void *)ROM_START, 142 * TILE_SIZE_4BPP, 0x7101};

    StartAuraTest();
    VarSet(VAR_MONOTYPE, TYPE_FIRE);
    SetBadges(6);
    PutAuraMon(B_BATTLER_0, SPECIES_CHARIZARD);
    LoadSpriteSheet(&first);
    AllocSpriteTiles(8);
    LoadSpriteSheet(&second);
    while (AllocSpriteTiles(1) >= 0)
        ;
    FreeSpriteTilesByTag(first.tag);
    FreeSpriteTilesByTag(second.tag);
    RunAura(80);
    EXPECT(HasAura());

    // With no room left for the others, it gives way.
    MonotypeAuraLetGo();
    LoadSpriteSheet(&first);
    AllocSpriteTiles(90);
    FreeSpriteTilesByTag(first.tag);
    RunAura(80);
    EXPECT(!HasAura());
    EndAuraTest();
}

TEST("Monotype: from Badge 3 on the rim flashes at the send-out and then glows, and leaves the palette to others")
{
    u32 index, i, changes = 0, white = 0;
    u16 color, *shown, last;
    struct Sprite *mon;

    StartAuraTest();
    VarSet(VAR_MONOTYPE, TYPE_FIGHTING);
    SetBadges(2);
    PutAuraMon(B_BATTLER_0, SPECIES_MACHAMP);
    color = GetMonotypeRimColor(B_BATTLER_0);
    for (index = 1; index < 16 && gPlttBufferUnfaded[OBJ_PLTT_ID(B_BATTLER_0) + index] != color; index++)
        ;
    ASSUME(index < 16);
    shown = &gPlttBufferFaded[OBJ_PLTT_ID(B_BATTLER_0) + index];
    RunAura(60);
    EXPECT_EQ(*shown, color);

    SetBadges(3);
    ResetSpriteData();
    PutAuraMon(B_BATTLER_0, SPECIES_MACHAMP);
    mon = &gSprites[gBattlerSpriteIds[B_BATTLER_0]];
    mon->callback = SpriteCB_PlayerMonFromBall;
    RunAura(5);
    EXPECT_EQ(*shown, color); // not yet
    mon->callback = SpriteCallbackDummy;
    RunAura(5);
    EXPECT_EQ(*shown, RGB(31, 31, 27));
    RunAura(130);
    for (i = 0, last = *shown; i < 120; i++, last = *shown)
    {
        RunAura(1);
        changes += *shown != last;
        white += *shown == RGB(31, 31, 27);
        EXPECT_EQ(*shown, gPlttBufferUnfaded[OBJ_PLTT_ID(B_BATTLER_0) + index]);
    }
    EXPECT_GT(changes, 10);
    EXPECT_EQ(white, 0);
    EXPECT(!HasAura());

    // A tint of the whole Pokemon stays as it is, and the glow goes on once it is over.
    BlendPalette(OBJ_PLTT_ID(B_BATTLER_0), 16, 16, RGB_RED);
    RunAura(40);
    EXPECT_EQ(*shown, RGB_RED);
    BlendPalette(OBJ_PLTT_ID(B_BATTLER_0), 16, 0, RGB_RED);
    last = *shown;
    RunAura(40);
    EXPECT_NE(*shown, last);

    // Out of sight it does not change.
    mon->invisible = TRUE;
    last = *shown;
    RunAura(40);
    EXPECT_EQ(*shown, last);
    EndAuraTest();
}

TEST("Monotype: the Hyper Training list marks a perfect or trained stat MAX and shows the other IVs")
{
    struct Pokemon *mon = &gParties[B_TRAINER_PLAYER][0];
    u32 perfect = 31, low = 4;
    bool32 trained = TRUE;
    u8 line[32];

    CreatePartyMon(0, SPECIES_MACHOP);
    for (u32 stat = 0; stat < NUM_STATS; stat++)
        SetMonData(mon, MON_DATA_HP_IV + stat, &low);
    SetMonData(mon, MON_DATA_ATK_IV, &perfect);
    SetMonData(mon, MON_DATA_HYPER_TRAINED_SPATK, &trained);

    BufferMonotypeHyperTrainLine(mon, STAT_ATK, line);
    EXPECT_EQ(StringCompare(line, COMPOUND_STRING("ATTACK{CLEAR_TO 56}MAX")), 0);
    BufferMonotypeHyperTrainLine(mon, STAT_SPATK, line);
    EXPECT_EQ(StringCompare(line, COMPOUND_STRING("SP. ATK{CLEAR_TO 56}MAX")), 0);
    BufferMonotypeHyperTrainLine(mon, STAT_HP, line);
    EXPECT_EQ(StringCompare(line, COMPOUND_STRING("HP{CLEAR_TO 56}4/31")), 0);
}

TEST("Monotype: a National Dex number stands for your type's form where there is one")
{
    VarSet(VAR_MONOTYPE, TYPE_FIGHTING);
    EXPECT_EQ(GetMonotypeDexSpecies(NATIONAL_DEX_ZAPDOS), SPECIES_ZAPDOS_GALAR);
    VarSet(VAR_MONOTYPE, TYPE_ELECTRIC);
    EXPECT_EQ(GetMonotypeDexSpecies(NATIONAL_DEX_ZAPDOS), SPECIES_ZAPDOS);
    EXPECT_EQ(GetMonotypeDexSpecies(NATIONAL_DEX_ORICORIO), SPECIES_ORICORIO_POM_POM);
    VarSet(VAR_MONOTYPE, TYPE_WATER); // no Water form: the base one
    EXPECT_EQ(GetMonotypeDexSpecies(NATIONAL_DEX_ZAPDOS), SPECIES_ZAPDOS);
    VarSet(VAR_MONOTYPE, TYPE_DRAGON); // never a Mega Evolution
    EXPECT_EQ(GetMonotypeDexSpecies(NATIONAL_DEX_CHARIZARD), SPECIES_CHARIZARD);
}

TEST("Monotype: a trainer's team is rolled the same wherever the team lies in the ROM (BUG-018)")
{
    // Two trainers alike in everything but the address of their team, as one trainer is in two builds.
    static const struct TrainerMon sHere[] = {{.species = SPECIES_WOBBUFFET, .lvl = 10}};
    static const struct TrainerMon sThere[] = {{.species = SPECIES_WOBBUFFET, .lvl = 10}};
    struct Trainer here, there, other;
    rng_value_t a, b, c;

    memcpy(&here, GetTrainerStructFromId(TRAINER_ROXANNE_1), sizeof(here));
    memcpy(&there, &here, sizeof(there));
    memcpy(&other, &here, sizeof(other));
    here.party = sHere;
    there.party = sThere;
    other.party = sHere;
    other.trainerPic++; // another trainer is still rolled another way
    EXPECT(&sHere[0] != &sThere[0]);
    a = GeneratePartySeed(&here);
    b = GeneratePartySeed(&there);
    c = GeneratePartySeed(&other);
    EXPECT(memcmp(&a, &b, sizeof(a)) == 0);
    EXPECT(memcmp(&a, &c, sizeof(a)) != 0);
}

// The sign of a critical hit (monotype/feel.c): the burst and its sound, at the blink. These are battles, whose
// PARAMETRIZE is another one than the tests above use: so their header comes here, and they stay at the end.
#include "test/battle.h"

SINGLE_BATTLE_TEST("Monotype: the critical hit's sign shows on the player's own, once a move")
{
    enum Move playerMove, foeMove;
    bool32 playerCrit, foeCrit;
    u32 signs, jolts;

    PARAMETRIZE { playerMove = MOVE_SCRATCH; foeMove = MOVE_CELEBRATE; playerCrit = TRUE; foeCrit = FALSE; signs = 1; jolts = 0; }
    PARAMETRIZE { playerMove = MOVE_SCRATCH; foeMove = MOVE_CELEBRATE; playerCrit = FALSE; foeCrit = FALSE; signs = 0; jolts = 0; }
    PARAMETRIZE { playerMove = MOVE_CELEBRATE; foeMove = MOVE_SCRATCH; playerCrit = FALSE; foeCrit = TRUE; signs = 0; jolts = 0; } // the foe's own
    PARAMETRIZE { playerMove = MOVE_ROCK_BLAST; foeMove = MOVE_CELEBRATE; playerCrit = TRUE; foeCrit = FALSE; signs = 1; jolts = 1; } // every strike is critical
    PARAMETRIZE { playerMove = MOVE_THUNDERBOLT; foeMove = MOVE_CELEBRATE; playerCrit = TRUE; foeCrit = FALSE; signs = 1; jolts = 1; } // and super effective
    FORCE_MOVE_ANIM(TRUE);
    GIVEN {
        PLAYER(SPECIES_GYARADOS);
        OPPONENT(SPECIES_GYARADOS) { HP(9999); MaxHP(9999); }
    } WHEN {
        TURN { MOVE(player, playerMove, criticalHit: playerCrit); MOVE(opponent, foeMove, criticalHit: foeCrit); }
    } SCENE {
    } THEN {
        FORCE_MOVE_ANIM(FALSE);
        EXPECT_EQ(gMonotypeFeel.crits, signs);
        EXPECT_EQ(gMonotypeFeel.critBursts, signs);
        EXPECT_EQ(gMonotypeFeel.jolts, jolts);
        EXPECT_EQ(GetSpriteTileStartByTag(MONOTYPE_CRIT_BURST_TAG), 0xFFFF); // nothing of it stays
        EXPECT_EQ(IndexOfSpritePaletteTag(MONOTYPE_CRIT_BURST_TAG), 0xFF);
    }
}

DOUBLE_BATTLE_TEST("Monotype: the critical hit's sign stands on each foe a spread move hits critically")
{
    FORCE_MOVE_ANIM(TRUE);
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET);
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(playerLeft, MOVE_ROCK_SLIDE, criticalHit: TRUE); }
    } SCENE {
    } THEN {
        FORCE_MOVE_ANIM(FALSE);
        EXPECT_EQ(gMonotypeFeel.crits, 1); // one sound
        EXPECT_EQ(gMonotypeFeel.critBursts, 2);
        EXPECT_EQ(GetSpriteTileStartByTag(MONOTYPE_CRIT_BURST_TAG), 0xFFFF);
        EXPECT_EQ(IndexOfSpritePaletteTag(MONOTYPE_CRIT_BURST_TAG), 0xFF);
    }
}

AI_SINGLE_BATTLE_TEST("Monotype: the critical hit's sign is off with BATTLE SCENE off")
{
    GIVEN {
        gBattleTestRunnerState->data.recordedBattle.battleScene = TRUE; // TRUE is "off"
        AI_FLAGS(AI_FLAG_CHECK_BAD_MOVE);
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WOBBUFFET) { Moves(MOVE_CELEBRATE); }
    } WHEN {
        TURN { MOVE(player, MOVE_SCRATCH, criticalHit: TRUE); }
    } SCENE {
        MESSAGE("A critical hit!");
    } THEN {
        EXPECT_EQ(gMonotypeFeel.crits, 0);
        EXPECT_EQ(gMonotypeFeel.critBursts, 0);
    }
}

// Each pair is one turn without the sign and one with it. Arm Thrust is the hard case: several strikes, each
// waiting for the sounds before it, under the short sound of a hit that is not very effective.
SINGLE_BATTLE_TEST("Monotype: the critical hit's sign adds no frame to the turn", u32 frames)
{
    enum Move move;
    bool32 fast, sign;

    PARAMETRIZE { move = MOVE_SCRATCH; fast = FALSE; sign = FALSE; }
    PARAMETRIZE { move = MOVE_SCRATCH; fast = FALSE; sign = TRUE; }
    PARAMETRIZE { move = MOVE_SCRATCH; fast = TRUE; sign = FALSE; }
    PARAMETRIZE { move = MOVE_SCRATCH; fast = TRUE; sign = TRUE; }
    PARAMETRIZE { move = MOVE_ARM_THRUST; fast = FALSE; sign = FALSE; }
    PARAMETRIZE { move = MOVE_ARM_THRUST; fast = FALSE; sign = TRUE; }
    PARAMETRIZE { move = MOVE_ARM_THRUST; fast = TRUE; sign = FALSE; }
    PARAMETRIZE { move = MOVE_ARM_THRUST; fast = TRUE; sign = TRUE; }
    FORCE_MOVE_ANIM(TRUE);
    GIVEN {
        gSaveBlock2Ptr->optionsFastBattles = fast;
        gMonotypeNoCritSign = !sign;
        gMonotypeCritFrame = 0;
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_GYARADOS) { HP(9999); MaxHP(9999); }
    } WHEN {
        TURN { MOVE(player, move, criticalHit: TRUE); }
    } SCENE {
    } THEN {
        FORCE_MOVE_ANIM(FALSE);
        gSaveBlock2Ptr->optionsFastBattles = FALSE;
        gMonotypeNoCritSign = FALSE;
        EXPECT_EQ(gMonotypeFeel.crits, sign ? 1 : 0);
        EXPECT_NE(gMonotypeCritFrame, 0);
        results[i].frames = gMain.vblankCounter1 - gMonotypeCritFrame;
    } FINALLY {
        for (u32 j = 0; j < 8; j += 2)
            EXPECT_EQ(results[j + 1].frames, results[j].frames);
    }
}
