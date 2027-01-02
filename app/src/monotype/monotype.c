#include "global.h"
#include "string_util.h"
#include "overworld.h"
#include "constants/characters.h"
#include "battle.h"
#include "event_data.h"
#include "task.h"
#include "text.h"
#include "main.h"
#include "main_menu.h"
#include "data.h"
#include "monotype.h"
#include "monotype_sim.h" // the what-if switches of its bosses
#include "item.h"
#include "list_menu.h"
#include "malloc.h"
#include "script_menu.h"
#include "constants/battle_ai.h"
#include "constants/opponents.h"
#include "pokemon_storage_system.h"
#include "pokedex.h"
#include "random.h"
#include "script_pokemon_util.h"
#include "wild_encounter.h"
#include "constants/event_objects.h"
#include "constants/map_groups.h"
#include "constants/monotype_quests.h"

// Tables are indexed by the TYPE_* stored in VAR_MONOTYPE.
// TYPE_NONE (no pick, e.g. old saves) falls back to vanilla behaviour.
// The big tables are in data/; this file is the rules that read them.

#include "data/starters.h"

// For Mr. Stone's script: the species his Egg holds (a Zigzagoon if no type is chosen).
u16 GetMonotypeEggSpecies(void)
{
    u32 type = VarGet(VAR_MONOTYPE);

    return type < NUMBER_OF_MON_TYPES && gMonotypeEggMons[type] != SPECIES_NONE ? gMonotypeEggMons[type] : SPECIES_ZIGZAGOON;
}


#define MONOTYPE_WILD_CHANCE  40 // percent of encounters on S7 maps that are your type's (25 before)
#define MONOTYPE_BACK_CHANCE  10 // of those 40: picks from earlier stretches
#define MONOTYPE_RARE_CHANCE  10 // of those 40, after NORMAN (S7 segments 5-8), in grass and caves
#define MONOTYPE_RARE_SEGMENT 5 // WINONA's (a stretch keeps its number whatever Gym is added)

#include "data/places.h"

#if TESTING
EWRAM_DATA const struct MonotypeRoadGym *gMonotypeTestRoad = NULL;
EWRAM_DATA u32 gMonotypeTestRoadGyms = 0;
#endif

static const struct MonotypeRoadGym *GetRoad(void)
{
#if TESTING
    if (gMonotypeTestRoad != NULL)
        return gMonotypeTestRoad;
#endif
    return sRoad;
}

u32 GetMonotypeRoadGyms(void)
{
#if TESTING
    if (gMonotypeTestRoad != NULL)
        return gMonotypeTestRoadGyms;
#endif
    return ARRAY_COUNT(sRoad);
}

// Who leads the Gym at this place of the road (from 0), as enum MonotypeMemory.
u32 GetMonotypeRoadLeader(u32 gym)
{
    return GetRoad()[gym].leader;
}

// The place of this Leader's Gym on the road, from 0; the number of Gyms for someone who has none there.
u32 GetMonotypeRoadPlace(u32 leader)
{
    u32 place = 0;

    while (place < GetMonotypeRoadGyms() && GetRoad()[place].leader != leader)
        place++;
    return place;
}

// How many Badges a player has who won them in order and has just beaten this Leader.
u32 GetMonotypeBadgesWith(u32 leader)
{
    return GetMonotypeRoadPlace(leader) + 1;
}

// The stretch a player with this many Badges is in.
static u32 GetReachedStretch(u32 badges)
{
    return badges < GetMonotypeRoadGyms() ? GetRoad()[badges].stretch : MONOTYPE_LAST_STRETCH;
}

static const struct MonotypePlace *GetPlace(u32 mapGroup, u32 mapNum)
{
    for (u32 i = 0; i < ARRAY_COUNT(sPlaces); i++)
    {
        if (sPlaces[i].map == ((mapGroup << 8) | mapNum))
            return &sPlaces[i];
    }
    return NULL;
}

s32 GetMonotypeMapSegment(u32 mapGroup, u32 mapNum)
{
    const struct MonotypePlace *place = GetPlace(mapGroup, mapNum);

    return place == NULL ? -1 : place->stretch;
}

static s32 GetMapSegment(void)
{
    return GetMonotypeMapSegment(gSaveBlock1Ptr->location.mapGroup, gSaveBlock1Ptr->location.mapNum);
}

#include "data/wild_lists.h"

const u8 gText_MonotypeWrongType[] = _("It wouldn't match your type!{PAUSE_UNTIL_PRESS}");
const u8 gText_MonotypeEvoWarning[] = _("What?\n{STR_VAR_1} is evolving!\pIf it evolves, it will leave\nyour party. Hold B to stop it!");
const u8 gText_MonotypeEvoSentToPC[] = _("{STR_VAR_2} doesn't match your\ntype, so it went to the PC.\p");
const u8 gText_MonotypeEvoLastMon[] = _("{STR_VAR_2} doesn't match your\ntype, but it's your last one.\pIt will stay in your party.\p");
const u8 gText_MonotypeStoneWarning[] = _("If {STR_VAR_1} evolves, it will\nleave your party. Use it anyway?");

static u32 GetMonotype(void)
{
    u32 type = VarGet(VAR_MONOTYPE);
    return type < NUMBER_OF_MON_TYPES ? type : TYPE_NONE;
}

static bool32 SpeciesHasType(enum Species species, u32 type)
{
    return GetSpeciesType(species, 0) == type || GetSpeciesType(species, 1) == type;
}

// Birch's first battle. Normal moves can't hit Ghosts and Ghost moves can't hit
// Normals, so a Zigzagoon stalls Ghost starters (Gastly, Sinistea): use Wurmple,
// which is also on Route 101.
enum Species GetMonotypeFirstBattleMon(void)
{
    return GetMonotype() == TYPE_GHOST ? SPECIES_WURMPLE : SPECIES_ZIGZAGOON;
}

// Wally picks your type: the Pokémon he catches in Petalburg and then leads his team with (teams.c).
// Each is in that type's early grass, but Ice's Snover, wild from Dewford on (the owner, Dec 27: Wally keeps it).
// Ralts is Psychic/Fairy, so those two runs keep it.
static const u16 sWallyMons[NUMBER_OF_MON_TYPES] =
{
    [TYPE_NONE]     = SPECIES_RALTS,
    [TYPE_NORMAL]   = SPECIES_BUNEARY,
    [TYPE_FIGHTING] = SPECIES_MAKUHITA,
    [TYPE_FLYING]   = SPECIES_HOOTHOOT,
    [TYPE_POISON]   = SPECIES_EKANS,
    [TYPE_GROUND]   = SPECIES_SANDSHREW,
    [TYPE_ROCK]     = SPECIES_ROGGENROLA,
    [TYPE_BUG]      = SPECIES_SURSKIT,
    [TYPE_GHOST]    = SPECIES_SHUPPET,
    [TYPE_STEEL]    = SPECIES_PAWNIARD,
    [TYPE_FIRE]     = SPECIES_VULPIX,
    [TYPE_WATER]    = SPECIES_POLIWAG,
    [TYPE_GRASS]    = SPECIES_BUDEW,
    [TYPE_ELECTRIC] = SPECIES_ELECTRIKE,
    [TYPE_PSYCHIC]  = SPECIES_RALTS,
    [TYPE_ICE]      = SPECIES_SNOVER,
    [TYPE_DRAGON]   = SPECIES_GOOMY,
    [TYPE_DARK]     = SPECIES_PURRLOIN,
    [TYPE_FAIRY]    = SPECIES_RALTS,
};

enum Species GetMonotypeWallyMon(void)
{
    return sWallyMons[GetMonotype()];
}

// Before a type is picked, everything is allowed.
bool32 IsSpeciesAllowedInParty(enum Species species)
{
    u32 type = GetMonotype();
    return type == TYPE_NONE || SpeciesHasType(species, type);
}

// Eggs count by their species.
bool32 IsBoxMonAllowedInParty(struct BoxPokemon *boxMon)
{
    return IsSpeciesAllowedInParty(GetBoxMonData(boxMon, MON_DATA_SPECIES));
}

// Unlike IsSpeciesAllowedInParty, FALSE before a type is picked.
bool32 IsMonotypeSpecies(enum Species species)
{
    u32 type = GetMonotype();
    return type != TYPE_NONE && SpeciesHasType(species, type);
}

// No Mega, Gigantamax or other form that only a battle gives.
static bool32 IsKeptForm(enum Species species)
{
    const struct SpeciesInfo *info = &gSpeciesInfo[species];

    if (info->isMegaEvolution || info->isPrimalReversion || info->isUltraBurst || info->isGigantamax
     || info->isTotem || info->isTeraForm)
        return FALSE;
    switch (species) // these have no flag of their own
    {
    case SPECIES_CASTFORM_SUNNY:
    case SPECIES_CASTFORM_RAINY:
    case SPECIES_CASTFORM_SNOWY:
    case SPECIES_DARMANITAN_ZEN:
    case SPECIES_DARMANITAN_GALAR_ZEN:
    case SPECIES_MELOETTA_PIROUETTE:
        return FALSE;
    default:
        return TRUE;
    }
}

// For what only keeps a National Dex number (the credits' parade): the base form if it is of your type, else
// the form that is (Galarian Zapdos for Fighting, Pom-Pom Oricorio for Electric), else the base form.
enum Species GetMonotypeDexSpecies(enum NationalDexOrder dexNum)
{
    enum Species species = NationalPokedexNumToSpecies(dexNum);
    const u16 *forms = GetSpeciesFormTable(species);

    if (IsMonotypeSpecies(species))
        return species;
    for (u32 i = 0; forms != NULL && forms[i] != FORM_SPECIES_END; i++)
    {
        if (IsMonotypeSpecies(forms[i]) && IsKeptForm(forms[i]))
            return forms[i];
    }
    return species;
}

// In battle, form and type changes never affect the party rule.
static bool32 DropsMonotype(enum Species species, enum Species targetSpecies)
{
    return !gMain.inBattle && IsSpeciesAllowedInParty(species) && !IsSpeciesAllowedInParty(targetSpecies);
}

static bool32 IsPlayerPartyBoxMon(struct BoxPokemon *boxMon)
{
    for (u32 i = 0; i < PARTY_SIZE; i++)
    {
        if (boxMon == &gParties[B_TRAINER_PLAYER][i].box)
            return TRUE;
    }
    return FALSE;
}

// A party Pokémon can't change into a form that drops your type (a Rotom appliance on a Ghost run, etc.).
bool32 IsPartyFormChangeBlocked(struct BoxPokemon *boxMon, enum Species targetSpecies)
{
    return IsPlayerPartyBoxMon(boxMon) && DropsMonotype(GetBoxMonData(boxMon, MON_DATA_SPECIES), targetSpecies);
}

// A party Pokémon can't hold an item that would change it into such a form (a plate on a Normal run's Arceus).
bool32 IsHeldItemBlockedByMonotype(struct Pokemon *mon, enum Item item)
{
    struct Pokemon withItem = *mon;

    SetMonData(&withItem, MON_DATA_HELD_ITEM, &item);
    return DropsMonotype(GetMonData(mon, MON_DATA_SPECIES), GetFormChangeTargetSpecies(&withItem, FORM_CHANGE_ITEM_HOLD));
}

enum MonotypeEvoResult GetMonotypeEvolutionResult(u32 partyId, enum Species postEvoSpecies)
{
    if (IsSpeciesAllowedInParty(postEvoSpecies))
        return MONOTYPE_EVO_STAYS;

    for (u32 i = 0; i < PARTY_SIZE; i++)
    {
        struct Pokemon *mon = &gParties[B_TRAINER_PLAYER][i];

        if (i != partyId
         && GetMonData(mon, MON_DATA_SPECIES) != SPECIES_NONE
         && !GetMonData(mon, MON_DATA_IS_EGG)
         && GetMonData(mon, MON_DATA_HP) != 0)
            return CheckFreePokemonStorageSpace() ? MONOTYPE_EVO_TO_PC : MONOTYPE_EVO_STAYS;
    }
    return MONOTYPE_EVO_STAYS_LAST;
}

// Removes a party slot's bit and shifts the higher slots down, like CompactPartySlots does to the party.
static u8 RemovePartySlotBit(u8 bits, u32 partyId)
{
    return (bits & ((1u << partyId) - 1)) | ((bits >> (partyId + 1)) << partyId);
}

// The Pokémon stays in the party if the PC is full.
void SendPartyMonToPC(u32 partyId)
{
    struct Pokemon *mon = &gParties[B_TRAINER_PLAYER][partyId];

    if (CopyMonToPC(mon) == MON_CANT_GIVE)
        return;
    ZeroMonData(mon);
    CompactPartySlots();
    CalculatePlayerPartyCount();
    // The evolution loops track party slots in these bitmasks, so they shift with the party.
    gTriedEvolving = RemovePartySlotBit(gTriedEvolving, partyId);
    gLeveledUpInBattle = RemovePartySlotBit(gLeveledUpInBattle, partyId);
}

// Special, run after an in-game trade: sends a received off-type mon to the PC.
void SendTradedMonToPCIfNotMonotype(void)
{
    if (gSpecialVar_0x8004 >= PARTY_SIZE) // traded from the PC, so it's already there
        return;
    if (IsBoxMonAllowedInParty(&gParties[B_TRAINER_PLAYER][gSpecialVar_0x8004].box) || CalculatePlayerPartyCount() == 1)
        return;
    SendPartyMonToPC(gSpecialVar_0x8004);
}

enum Species GetMonotypeStarter(u32 starterId)
{
    return gMonotypeStarters[GetMonotype()][starterId];
}

// S7 level rule: evolved forms are raised to the level their family reaches them at.
u32 GetMonotypeWildMinLevel(enum Species species)
{
    u32 level = 1;
    enum Species preEvo;

    for (; (preEvo = GetSpeciesPreEvolution(species)) != SPECIES_NONE; species = preEvo)
    {
        const struct Evolution *evolutions = GetSpeciesEvolutions(preEvo);
        for (u32 i = 0; evolutions[i].method != EVOLUTIONS_END; i++)
        {
            if (evolutions[i].targetSpecies == species && evolutions[i].method == EVO_LEVEL)
                level = max(level, evolutions[i].param);
        }
    }
    return level;
}

// Only evolutions at a set level count, so a wild Karrablast doesn't become Escavalier because you carry a Shelmet.
static enum Species GetWildLevelEvolution(struct Pokemon *mon, enum Species species, u32 type)
{
    const struct Evolution *evolutions = GetSpeciesEvolutions(species);
    u32 level = GetMonData(mon, MON_DATA_LEVEL);
    bool32 canStopEvo;

    for (u32 i = 0; evolutions != NULL && evolutions[i].method != EVOLUTIONS_END; i++)
    {
        if (evolutions[i].method == EVO_LEVEL && evolutions[i].param != 0 && evolutions[i].param <= level
         && SpeciesHasType(evolutions[i].targetSpecies, type)
         && DoesMonMeetAdditionalConditions(mon, evolutions[i].params, NULL, PARTY_SLOT_NONE, &canStopEvo, CHECK_EVO))
            return evolutions[i].targetSpecies;
    }
    return SPECIES_NONE;
}

// By Badges, the rule's own numbers for the fight ahead (a Gym, after Badge 8 the League): set near the aces, not always the aces.
// Roxanne's and Brawly's own went down two (11 and 16) and stay 13 and 18 here, so that a team arrives as strong as before.
static const u8 sNextAces[] = {13, 18, 25, 33, 34, 42, 50, 57, 63};
STATIC_ASSERT(ARRAY_COUNT(sNextAces) == NUM_BADGES + 1, EveryBadgeCountHasANextAce);

// Wild levels follow the team: a wild Pokémon is never more than 2 levels a Badge under the party's
// strongest (2 before the first Badge too; the owner, Jan 2, 2027), up to 2 under the next number in sNextAces
// (after the last Badge the League's), or 8 under it for the Leaders after Norman, raised later (Winona, Tate and Liza, Juan;
// Juan's number is already 2 under his ace, so 10 in all). A catch joins not too far behind the team, and after a
// loss there is somewhere to train. It only raises. (Agents' logs: Roxanne was met with a Lv16 starter and Lv10
// catches, and lost 46 times in 62.)
static u32 GetTeamWildLevel(u32 level)
{
    u32 best = 0, badges = CountBadges(), gap = 2 * max(badges, 1u);
    bool32 raisedLater = badges >= GetMonotypeBadgesWith(MONOTYPE_MEMORY_NORMAN) && badges < GetMonotypeRoadGyms();

    if (GetMonotype() == TYPE_NONE)
        return level;
    for (u32 i = 0; i < PARTY_SIZE; i++)
    {
        u32 species = GetMonData(&gParties[B_TRAINER_PLAYER][i], MON_DATA_SPECIES_OR_EGG);

        if (species != SPECIES_NONE && species != SPECIES_EGG)
            best = max(best, GetMonData(&gParties[B_TRAINER_PLAYER][i], MON_DATA_LEVEL));
    }
    if (best <= gap)
        return level;
    return max(level, min(best - gap, sNextAces[badges] - (raisedLater ? 8u : 2u)));
}

// The level a wild Pokémon appears at: the team's rule, but not raised past the level before its own
// evolution: no Lv30 Zigzagoon. The type's picks evolve instead (CreateMonotypePoolMon).
u32 GetMonotypeWildLevel(enum Species species, u32 level)
{
    u32 raised = GetTeamWildLevel(level);
    const struct Evolution *evolutions = GetSpeciesEvolutions(species);

    for (u32 i = 0; evolutions != NULL && evolutions[i].method != EVOLUTIONS_END; i++)
    {
        if (evolutions[i].method == EVO_LEVEL && evolutions[i].param != 0)
            raised = min(raised, max(level, (u32)evolutions[i].param - 1));
    }
    return raised;
}

// S7 level rule: the pick at this level (raised for evolved forms), evolved as far as level-up allows: a
// Lv 25 Pidgey is a Pidgeotto. It is left in the enemy party's first slot; returns what it became.
enum Species CreateMonotypePoolMon(enum Species species, u32 level)
{
    struct Pokemon *mon = &gParties[B_TRAINER_OPPONENT_A][0];
    enum Species target;
    bool32 evolved = FALSE;

    CreateWildMon(species, max(level, GetMonotypeWildMinLevel(species)));
    while ((target = GetWildLevelEvolution(mon, species, GetMonotype())) != SPECIES_NONE)
    {
        species = target;
        SetMonData(mon, MON_DATA_SPECIES, &species);
        evolved = TRUE;
    }
    if (evolved) // same personality (nature, gender), with the evolved species' stats and moves
    {
        CreateMonWithIVs(mon, species, GetMonData(mon, MON_DATA_LEVEL), GetMonData(mon, MON_DATA_PERSONALITY), OTID_STRUCT_PLAYER_ID, USE_RANDOM_IVS);
        GiveMonInitialMoveset(mon);
    }
    return species;
}

// What a pick has become in the wild at the team's level now, for whoever names it (the mentor). Overwrites the foe's
// party, as CreateMonotypePoolMon does.
enum Species GetMonotypeWildForm(enum Species species)
{
    return CreateMonotypePoolMon(species, GetTeamWildLevel(2));
}

// A wild pick: the level rule, except that P1's early mons keep their slot's level and form.
void CreateMonotypeWildMon(enum Species species, u32 level)
{
    u32 raised = GetTeamWildLevel(level);

    if (GetMapSegment() == 0 && raised == level)
        CreateWildMon(species, level);
    else
        CreateMonotypePoolMon(species, raised); // raised to the team: evolved as far as that level allows
}

// New Game+: the types finished on this save, a bit per type: those carried over from earlier
// runs and, once the player is the Champion, the one played now. The trainer card shows them.
u32 GetMonotypeFinishedTypes(void)
{
    u32 done = VarGet(VAR_MONOTYPE_DONE_LO) | (VarGet(VAR_MONOTYPE_DONE_HI) << 16);

    if (FlagGet(FLAG_SYS_GAME_CLEAR) && GetMonotype() != TYPE_NONE)
        done |= 1 << GetMonotype();
    return done;
}

// Special: TRUE on a replay (a type was finished before this run began): scenes with no type in them are cut short.
bool8 IsMonotypeReplay(void)
{
    return VarGet(VAR_MONOTYPE_DONE_LO) != 0 || VarGet(VAR_MONOTYPE_DONE_HI) != 0;
}

// Special: Prof. Birch restarts the study. His speech runs again (type, look, name), then a new game begins
// that keeps the Pokédex, the finished types, the play time and the trainer ID (NewGameInitData).
void StartMonotypeNewGamePlus(void)
{
    SetMainCallback2(CB2_MonotypeNewGamePlus);
}

// Emerald's four in-game trades stay inside the player's type: each asks for a common Pokémon
// from the start of the game and gives one from further on: Rustboro one from the second stretch, Fortree and
// Pacifidlog one from the last two stretches, the Battle Frontier the type's Egg species. It comes at the level
// of the Pokémon given for it. One rule for every type.
bool32 GetMonotypeTrade(u32 trade, u16 *give, u16 *want)
{
    static const u8 sGive[] = {1, 6, 7}; // rows of gMonotypeSegmentMons
    u32 type = GetMonotype();

    if (type == TYPE_NONE || trade > ARRAY_COUNT(sGive))
        return FALSE;
    if (trade < 2)
        *want = gMonotypeEarlyWildMons[type][trade];
    else
        *want = gMonotypeSegmentMons[type][0][trade - 2].species;
    if (*want == SPECIES_NONE)
        *want = gMonotypeSegmentMons[type][0][0].species; // a first stretch with one pick
    *give = trade == ARRAY_COUNT(sGive) ? gMonotypeEggMons[type] : gMonotypeSegmentMons[type][sGive[trade]][0].species;
    return *want != SPECIES_NONE && *give != SPECIES_NONE && *want != *give;
}

// Before gym 1 your type's early mons (land only), then each stretch's picks for this habitat.
static u32 GetSegmentPicks(u32 type, s32 segment, bool32 water, u16 *dst)
{
    u32 count = 0;

    if (segment == 0)
    {
        for (u32 i = 0; i < MONOTYPE_EARLY_PICKS && !water; i++)
        {
            if (gMonotypeEarlyWildMons[type][i] != SPECIES_NONE)
                dst[count++] = gMonotypeEarlyWildMons[type][i];
        }
        return count;
    }
    for (u32 i = 0; i < MONOTYPE_SEGMENT_PICKS; i++)
    {
        const struct MonotypeWildPick *pick = &gMonotypeSegmentMons[type][segment - 1][i];
        if (pick->species != SPECIES_NONE && pick->waterOnly == water)
            dst[count++] = pick->species;
    }
    return count;
}

// How many of a stretch's picks one place shows: at least two (one if there are only two, so that no two places are
// alike), and enough for the stretch's first places to show them all.
static u32 GetPlaceShare(u32 count, u32 places)
{
    u32 share = (count + places - 1) / places;

    return count <= 2 ? max(share, min(count, 1)) : max(share, 2);
}

// Every place has its own mix: some of its stretch's own picks and (back) a few from the stretches before, which
// take turns from place to place. Fixed per map, so DexNav and the mentor's hints hold.
static u32 GetPlacePicks(u32 type, const struct MonotypePlace *place, bool32 water, bool32 back, u16 *dst)
{
    u16 all[MONOTYPE_EARLY_PICKS + NUM_BADGES * MONOTYPE_SEGMENT_PICKS];
    u32 count = 0, share, start, at = water ? place->water : place->land, places = sStretchPlaces[place->stretch][water];

    if (!back)
    {
        count = GetSegmentPicks(type, place->stretch, water, all);
        share = GetPlaceShare(count, places);
        start = at * share;
    }
    else
    {
        bool32 alone = !water && GetSegmentPicks(type, place->stretch, water, all) == 1;

        for (u32 segment = 0; segment < place->stretch; segment++)
            count += GetSegmentPicks(type, segment, water, all + count);
        share = min(count, water ? MONOTYPE_BACK_PICKS_WATER : MONOTYPE_BACK_PICKS);
        if (alone && share == count && share > 1)
            share--; // the stretch has one pick for all its places (Dragon's first): leave one out, or they would be alike
        start = at * share + place->stretch;
    }
    if (share != 0 && count % share == 0)
        start += at * share / count; // or the places after the first lap would repeat it
    for (u32 i = 0; i < share; i++)
        dst[i] = all[(start + i) % count];
    return share;
}

// The starters you didn't pick, then the type's other rares.
static u32 GetRareMons(u32 type, u16 *dst)
{
    u32 count = 0;

    for (u32 i = 0; i < 3; i++)
    {
        if (i != VarGet(VAR_STARTER_MON))
            dst[count++] = gMonotypeStarters[type][i];
    }
    for (u32 i = 0; i < MONOTYPE_RARE_PICKS && gMonotypeRareMons[type][i] != SPECIES_NONE; i++)
        dst[count++] = gMonotypeRareMons[type][i];
    return count;
}

// The rares take turns too: three at each place.
static u32 GetPlaceRares(u32 type, const struct MonotypePlace *place, u16 *dst)
{
    u16 all[2 + MONOTYPE_RARE_PICKS];
    u32 count = GetRareMons(type, all), share = min(count, MONOTYPE_PLACE_RARES);

    for (u32 i = 0; i < share; i++)
        dst[i] = all[((place->land + place->stretch) * share + i) % count];
    return share;
}

// Every species your type adds to a map's encounters in one habitat. dst holds MONOTYPE_MAX_MAP_PICKS.
static u32 GetMapPicks(u32 mapGroup, u32 mapNum, bool32 water, u16 *dst)
{
    u32 type = GetMonotype(), count;
    const struct MonotypePlace *place = GetPlace(mapGroup, mapNum);

    if (type == TYPE_NONE || place == NULL)
        return 0;
    count = GetPlacePicks(type, place, water, FALSE, dst);
    count += GetPlacePicks(type, place, water, TRUE, dst + count);
    if (place->stretch >= MONOTYPE_RARE_SEGMENT && !water)
        count += GetPlaceRares(type, place, dst + count);
    return count;
}

static bool32 MapHasPick(u32 mapGroup, u32 mapNum, bool32 water, enum Species species)
{
    u16 picks[MONOTYPE_MAX_MAP_PICKS];
    u32 count = GetMapPicks(mapGroup, mapNum, water, picks);

    for (u32 i = 0; i < count; i++)
    {
        if (picks[i] == species)
            return TRUE;
    }
    return FALSE;
}

// Whether R on the Pokédex list opens the DexNav: it has been given and wild Pokémon live on this map.
bool32 MonotypeDexNavOpensHere(void)
{
    return FlagGet(DN_FLAG_DEXNAV_GET) && !MapHasNoEncounterData();
}

// The current map's picks (for DexNav).
u32 GetMonotypeMapPicks(bool32 water, u16 *dst)
{
    return GetMapPicks(gSaveBlock1Ptr->location.mapGroup, gSaveBlock1Ptr->location.mapNum, water, dst);
}

bool32 IsMonotypeMapPick(enum Species species, bool32 water)
{
    return MapHasPick(gSaveBlock1Ptr->location.mapGroup, gSaveBlock1Ptr->location.mapNum, water, species);
}

// Whether your type's picks put the species on this map, in a habitat that the map's table has (for the
// Pokédex's AREA page, which marks them besides the table's own Pokémon).
bool32 IsMonotypePickOfMap(u32 mapGroup, u32 mapNum, const struct WildEncounterTypes *table, enum Species species)
{
    return (table->landMonsInfo != NULL && MapHasPick(mapGroup, mapNum, FALSE, species))
        || ((table->waterMonsInfo != NULL || table->fishingMonsInfo != NULL) && MapHasPick(mapGroup, mapNum, TRUE, species));
}

// S7: on each gym stretch's maps, 40% of grass, cave, surf and fishing encounters are your type's picks for that
// place, by habitat: 10 points are picks from earlier stretches and, from gym 5 on in grass and caves, 10 are rares.
// Before gym 1 the early routes mix in your type's early mons on land. FALSE means a normal encounter.
bool32 TryCreateMonotypeWildMon(u32 area, u32 level)
{
    u16 picks[MONOTYPE_MAX_MAP_PICKS];
    u32 type = GetMonotype(), roll, count;
    const struct MonotypePlace *place = GetPlace(gSaveBlock1Ptr->location.mapGroup, gSaveBlock1Ptr->location.mapNum);
    bool32 water = area != WILD_AREA_LAND, back;

    if (type == TYPE_NONE || place == NULL || (area != WILD_AREA_LAND && area != WILD_AREA_WATER && area != WILD_AREA_FISHING))
        return FALSE;
    roll = Random() % 100;
    if (roll >= MONOTYPE_WILD_CHANCE)
        return FALSE;
    if (place->stretch >= MONOTYPE_RARE_SEGMENT && roll < MONOTYPE_RARE_CHANCE && !water)
    {
        count = GetPlaceRares(type, place, picks);
    }
    else
    {
        back = roll >= MONOTYPE_WILD_CHANCE - MONOTYPE_BACK_CHANCE;
        count = GetPlacePicks(type, place, water, back, picks);
        if (count == 0) // nothing of the one kind in this habitat: the other
            count = GetPlacePicks(type, place, water, !back, picks);
    }
    if (count == 0)
        return FALSE;
    CreateMonotypeWildMon(picks[Random() % count], level);
    return TRUE;
}

#include "data/bosses.h"

// How many levels this trainer's Pokémon gain (or, below zero, give up) against the player's type.
s32 GetMonotypeBossLevelShift(const struct Trainer *trainer)
{
    u32 type = GetMonotype();
    bool32 eases = !MonotypeSim_GetLevers()->bossNoRelief; // (the simulator's switch: a boss that eases for nobody)
    s32 shift = 0;

    for (u32 i = 0; i < ARRAY_COUNT(sLeagueTrainers) && type < NUMBER_OF_MON_TYPES; i++)
    {
        if (trainer == GetTrainerStructFromId(sLeagueTrainers[i]))
        {
            shift = sLeagueLevelShifts[i][type];
            return eases ? shift : max(shift, 0);
        }
    }
    for (u32 i = 0; i < ARRAY_COUNT(sMonotypeBosses) && type < NUMBER_OF_MON_TYPES; i++)
    {
        if (trainer == GetTrainerStructFromId(sMonotypeBosses[i].trainerId))
        {
            shift = ((sMonotypeBosses[i].levelUpTypes >> type) & 1) + (i < NUM_BADGES ? sGymLevelShifts[i][type] : 0);
            return eases ? shift : max(shift, 0);
        }
    }
    return 0;
}

bool32 IsMonotypeGymRematch(const struct Trainer *trainer)
{
    for (u32 i = 0; i < ARRAY_COUNT(sMonotypeBosses); i++)
    {
        if (sMonotypeBosses[i].rematchId != TRAINER_NONE && trainer == GetTrainerStructFromId(sMonotypeBosses[i].rematchId))
            return TRUE;
    }
    return FALSE;
}

// Another way to play. Only what a boss of this game has today or can see for itself: nothing here reads the player's
// moves, items or party before they were shown (AI_FLAG_OMNISCIENT and the like do).
u64 MonotypeApplyBossAi(u64 flags, u32 ai)
{
    static const struct { u64 keeps, adds; } sBossAis[MONOTYPE_SIM_AIS] =
    {
        [MONOTYPE_SIM_AI_AS_IS] = {~(u64)0, 0},
        // as most trainers on the routes: no move that does nothing, else any of its moves. Who comes out last stays.
        [MONOTYPE_SIM_AI_PLAIN] = {AI_FLAG_ACE_POKEMON | AI_FLAG_DOUBLE_ACE_POKEMON, AI_FLAG_CHECK_BAD_MOVE},
        // as Wallace: the best move, and it switches out of a bad matchup; and it notices when you switch into an
        // immunity, and reckons with the ability your Pokémon's species most likely has.
        [MONOTYPE_SIM_AI_SHARP] = {~(u64)0, AI_FLAG_BASIC_TRAINER | AI_FLAG_SMART_SWITCHING | AI_FLAG_PP_STALL_PREVENTION | AI_FLAG_WEIGH_ABILITY_PREDICTION},
    };

    ai = min(ai, MONOTYPE_SIM_AIS - 1);
    return (flags & sBossAis[ai].keeps) | sBossAis[ai].adds;
}

// The AI flags of this trainer, given the ones trainers.party lists.
u64 GetMonotypeBossAiFlags(u32 trainerId, u64 flags)
{
    for (u32 i = 0; i < ARRAY_COUNT(sMonotypeBossAis); i++)
    {
        if (sMonotypeBossAis[i].trainerId == trainerId)
            return MonotypeApplyBossAi(flags, sMonotypeBossAis[i].ai);
    }
    return flags;
}

// How many pairs the boss of row `row` lists behind its own team; in a first fight's list the spares of sMonotypeSwaps
// stand after them. A rematch lists no spares.
u32 CountMonotypeBossPairs(u32 row, const struct Trainer *trainer)
{
    u32 spares = 0;

    for (u32 j = 0; j < ARRAY_COUNT(sMonotypeSwaps); j++)
    {
        if (sMonotypeSwaps[j].trainerId == sMonotypeBosses[row].trainerId && !IsMonotypeGymRematch(trainer) && trainer->poolSize > trainer->partySize)
            spares = max(spares, sMonotypeSwaps[j].spare + 1);
    }
    return trainer->poolSize > trainer->partySize + spares ? (trainer->poolSize - trainer->partySize - spares) / 2 : 0;
}

// Which of a boss's listed Pokémon (row `row` of sMonotypeBosses) it sends against `type`.
// `rematch`: `trainer` is the row's rematch team, not its first fight.
void PickMonotypeBossParty(u32 row, const struct Trainer *trainer, bool32 rematch, u32 type, u32 *monIndices, u32 monsCount)
{
    const struct MonotypeSimLevers *levers = MonotypeSim_GetLevers(); // what if it had another pair, or no swaps? (none in the game)
    bool32 ownPair = sMonotypeBosses[row].rematchPairsOnly && !rematch;

    for (u32 slot = 0; slot < monsCount; slot++)
        monIndices[slot] = slot;
    for (u32 pair = 0; pair < ARRAY_COUNT(sMonotypeBosses[row].pairTypes); pair++)
    {
        u32 first = trainer->partySize + 2 * pair;

        if ((levers->bossPair != 0 ? levers->bossPair == pair + 2 : !ownPair && (sMonotypeBosses[row].pairTypes[pair] & (1 << type)) != 0) && first + 1 < trainer->poolSize && monsCount >= 2)
        {
            monIndices[0] = first;
            monIndices[1] = first + 1;
            break;
        }
    }
    // The spares are the first fight's alone. In a rematch's list those places hold pairs, so a swap would send a
    // Pokémon of a pair twice (BUG-027).
    for (u32 j = 0; j < ARRAY_COUNT(sMonotypeSwaps) && !rematch && !levers->bossNoRelief; j++)
    {
        if (sMonotypeSwaps[j].trainerId == sMonotypeBosses[row].trainerId && (sMonotypeSwaps[j].types & (1 << type))
         && sMonotypeSwaps[j].slot < monsCount && trainer->poolSize > trainer->partySize + sMonotypeSwaps[j].spare) // (the test build lists no spares)
            monIndices[sMonotypeSwaps[j].slot] = trainer->poolSize - 1 - sMonotypeSwaps[j].spare;
    }
}

// The row of sMonotypeBosses this trainer is in, or -1.
static s32 GetBossRow(const struct Trainer *trainer)
{
    for (u32 i = 0; i < ARRAY_COUNT(sMonotypeBosses); i++)
    {
        if (trainer == GetTrainerStructFromId(sMonotypeBosses[i].trainerId)
         || (sMonotypeBosses[i].rematchId != TRAINER_NONE && trainer == GetTrainerStructFromId(sMonotypeBosses[i].rematchId)))
            return i;
    }
    return -1;
}

// Has this trainer a pair for the switch `bossPair` (1: its own first two, which everyone has)?
bool32 HasMonotypeBossPair(const struct Trainer *trainer, u32 bossPair)
{
    s32 row = GetBossRow(trainer);

    return bossPair <= 1 || (row >= 0 && bossPair <= 1 + CountMonotypeBossPairs(row, trainer));
}

// For a tailored boss, fills in which of its listed Pokémon it sends against your type and returns TRUE.
// These bosses never use expansion's random trainer pools: the extra Pokémon in their lists are the pairs.
bool32 GetMonotypeBossParty(const struct Trainer *trainer, u32 *monIndices, u32 monsCount)
{
    s32 row = GetBossRow(trainer);

    if (row < 0)
        return FALSE;
    PickMonotypeBossParty(row, trainer, trainer == GetTrainerStructFromId(sMonotypeBosses[row].rematchId), GetMonotype(), monIndices, monsCount);
    return TRUE;
}

// The Gym (0 to 7) whose Leader's first fight this trainer is, or -1: not for a rematch or anyone else.
s32 GetMonotypeGym(u32 trainerId)
{
    for (u32 gym = 0; gym < NUM_BADGES; gym++)
    {
        if (sMonotypeBosses[gym].trainerId == trainerId)
            return gym;
    }
    return -1;
}

u32 GetMonotypeGymTrainerId(u32 gym)
{
    return sMonotypeBosses[gym].trainerId;
}

// The strongest Pokémon the Leader of `gym` sends against your type (`trainer` is their team): its level, and in
// `species` what it is.
u32 GetMonotypeGymAceLevel(u32 gym, const struct Trainer *trainer, enum Species *species)
{
    u32 type = GetMonotype(), level = 0, monIndices[PARTY_SIZE];
    u32 count = min(trainer->partySize, PARTY_SIZE);
    s32 shift = type < NUMBER_OF_MON_TYPES ? ((sMonotypeBosses[gym].levelUpTypes >> type) & 1) + sGymLevelShifts[gym][type] : 0;

    PickMonotypeBossParty(gym, trainer, FALSE, type, monIndices, count);
    for (u32 i = 0; i < count; i++)
    {
        if (trainer->party[monIndices[i]].lvl >= level)
        {
            level = trainer->party[monIndices[i]].lvl;
            *species = trainer->party[monIndices[i]].species;
        }
    }
    return level + shift;
}

static enum Species GetMonotypeLegendary(void)
{
    u32 type = GetMonotype();
    return type == TYPE_NONE ? SPECIES_RAYQUAZA : gMonotypeLegendaries[type];
}

// Special: shows the type's legendary in place of the Rayquaza sprite.
void SetMonotypeLegendaryGfx(void)
{
    enum Species species = GetMonotypeLegendary();

    VarSet(VAR_OBJ_GFX_ID_0, species + OBJ_EVENT_MON);
    // The one asleep on the Sky Pillar and the one over Sootopolis: Rayquaza keeps the sprite drawn for those scenes.
    VarSet(VAR_OBJ_GFX_ID_1, species == SPECIES_RAYQUAZA ? OBJ_EVENT_GFX_RAYQUAZA : species + OBJ_EVENT_MON);
}

// Special: the legendary's species, with its name in STR_VAR_1 in capitals, as the story's dialogue writes names.
u16 BufferMonotypeLegendary(void)
{
    u8 *name;

    StringCopy(gStringVar1, GetSpeciesName(GetMonotypeLegendary()));
    for (name = gStringVar1; *name != EOS; name++)
    {
        if (*name >= CHAR_a && *name <= CHAR_z)
            *name -= CHAR_a - CHAR_A;
    }
    return GetMonotypeLegendary();
}

// Special: sets up the Sky Pillar battle. Puts the species in VAR_0x8004 for the cry and messages.
void SetMonotypeLegendaryBattle(void)
{
    enum Species species = GetMonotypeLegendary();

    gSpecialVar_0x8004 = species;
    CreateScriptedWildMon(species, 50, ITEM_NONE);
}

#include "data/legendary_spots.h"

enum Species GetMonotypeSpotLegendary(u32 type, u32 spot)
{
    // no type chosen (or one without a row): Emerald's own
    return type < NUMBER_OF_MON_TYPES && sSpotLegendaries[type][spot] != SPECIES_NONE ? sSpotLegendaries[type][spot] : sSpotVanilla[spot];
}

// A spot is cleared once its legendary is caught or beaten (running away leaves it there).
bool32 IsMonotypeSpotCleared(u32 spot)
{
    return FlagGet(sSpotFlags[spot]);
}

u32 CountMonotypeSpots(void)
{
    u32 cleared = 0;

    for (u32 spot = 0; spot < MONOTYPE_SPOTS; spot++)
        cleared += IsMonotypeSpotCleared(spot);
    return cleared;
}

// Special: the spot in VAR_0x8004. Its legendary's sprite goes to VAR_OBJ_GFX_ID_0, for the map's object.
void SetMonotypeSpotGfx(void)
{
    VarSet(VAR_OBJ_GFX_ID_0, GetMonotypeSpotLegendary(GetMonotype(), gSpecialVar_0x8004) + OBJ_EVENT_MON);
}

// Legendary in the wide sense: what the six spots before the League hold.
static bool32 IsLegendarySpecies(enum Species species)
{
    const struct SpeciesInfo *info = &gSpeciesInfo[species];

    return info->isRestrictedLegendary || info->isSubLegendary || info->isMythical || info->isUltraBeast || info->isParadox;
}

// Special: the spot in VAR_0x8004. Sets up its battle and leaves the species there for the cry and the messages.
void SetMonotypeSpotBattle(void)
{
    enum Species species = GetMonotypeSpotLegendary(GetMonotype(), gSpecialVar_0x8004);
    u32 iv = MAX_PER_STAT_IVS;

    CreateScriptedWildMon(species, sSpotLevels[gSpecialVar_0x8004], species == SPECIES_KUBFU ? ITEM_SCROLL_OF_DARKNESS : ITEM_NONE);
    if (!IsLegendarySpecies(species))
    {
        for (u32 stat = 0; stat < NUM_STATS; stat++)
            SetMonData(&gParties[B_TRAINER_OPPONENT_A][0], MON_DATA_HP_IV + stat, &iv);
        CalculateMonStats(&gParties[B_TRAINER_OPPONENT_A][0]);
    }
    gSpecialVar_0x8004 = species;
}

// Special: TRUE once the League's two conditions are met; the counts go to STR_VAR_1 and STR_VAR_2 for the official.
bool8 CheckMonotypeLeagueGate(void)
{
    ConvertIntToDecimalStringN(gStringVar1, CountMonotypeSpots(), STR_CONV_MODE_LEFT_ALIGN, 1);
    ConvertIntToDecimalStringN(gStringVar2, CountMonotypeGymRematches(), STR_CONV_MODE_LEFT_ALIGN, 1);
    // A Champion from a save made before the gate existed is not sent back.
    return GetMonotype() == TYPE_NONE || FlagGet(FLAG_SYS_GAME_CLEAR)
        || (CountMonotypeSpots() >= MONOTYPE_LEAGUE_SPOTS && CountMonotypeGymRematches() >= MONOTYPE_LEAGUE_REMATCHES);
}

// For the playtest harness (tests/play/story_check.py), which writes variables and flags in a running game:
// where they sit in the save block, and how to find the player's position.
const u16 gMonotypeHarnessInfo[] =
{
    offsetof(struct SaveBlock1, vars), offsetof(struct SaveBlock1, flags), FLAG_BADGE01_GET,
    sizeof(struct ObjectEvent), offsetof(struct ObjectEvent, currentCoords),
    sizeof(struct BattlePokemon),
    offsetof(struct SaveBlock1, dexCaught),
    offsetof(struct PokemonStorage, boxes), sizeof(struct BoxPokemon),
    // From here on for agents/mcp/play/game.py, which reads the game for the playthrough agents.
    offsetof(struct SaveBlock1, money), offsetof(struct SaveBlock1, bag),
    BAG_ITEMS_COUNT, BAG_KEYITEMS_COUNT, BAG_POKEBALLS_COUNT, BAG_TMHM_COUNT, BAG_BERRIES_COUNT,
    offsetof(struct SaveBlock2, encryptionKey), offsetof(struct SaveBlock2, playTimeHours),
    offsetof(struct TextPrinter, state), offsetof(struct TextPrinter, nextPrinter),
    offsetof(struct ScriptContext, nativePtr),
    offsetof(TrainerBattleParameter, params.opponentA), TRAINER_FLAGS_START,
    sizeof(struct Task), sizeof(struct MoveInfo),
    offsetof(struct BattlePokemon, moves), offsetof(struct BattlePokemon, types), offsetof(struct BattlePokemon, pp),
    offsetof(struct BattlePokemon, hp), offsetof(struct BattlePokemon, level), offsetof(struct BattlePokemon, maxHP),
    offsetof(struct BattlePokemon, status1), offsetof(struct Main, state), FLAG_SYS_GAME_CLEAR, NUMBER_OF_MON_TYPES,
    offsetof(struct BattleScripting, drawlvlupboxState),
};

// --- The pool: what the totem den sends out ---

// Finals no run of this type can raise or meet in the wild (S7): in the pool at eight badges.
static const u16 sLateFinals[][2] =
{
    {TYPE_FIGHTING, SPECIES_HAKAMO_O}, {TYPE_FLYING, SPECIES_DRAGONITE}, {TYPE_FLYING, SPECIES_SALAMENCE},
    {TYPE_DARK, SPECIES_TYRANITAR}, {TYPE_STEEL, SPECIES_GOODRA_HISUI},
};

static u32 AddToPool(u16 *dst, u32 count, u32 species)
{
    for (u32 i = 0; i < count; i++)
    {
        if (dst[i] == species)
            return count;
    }
    dst[count] = species;
    return count + 1;
}

// The type's Pokémon for a player with this many badges: the early ones, the picks of every stretch reached,
// the rares once NORMAN is beaten and (lateFinals) the finals above with every badge. dst holds MONOTYPE_POOL_SIZE.
static u32 BuildPool(u32 type, u32 badges, bool32 lateFinals, u16 *dst)
{
    u16 picks[MONOTYPE_MAX_MAP_PICKS];
    u32 count = 0, n, reached = GetReachedStretch(badges);

    for (u32 segment = 0; segment <= reached; segment++)
    {
        for (u32 water = 0; water < 2; water++)
        {
            n = GetSegmentPicks(type, segment, water, picks);
            for (u32 i = 0; i < n; i++)
                count = AddToPool(dst, count, picks[i]);
        }
    }
    if (badges >= GetMonotypeBadgesWith(MONOTYPE_MEMORY_NORMAN))
    {
        n = GetRareMons(type, picks);
        for (u32 i = 0; i < n; i++)
            count = AddToPool(dst, count, picks[i]);
    }
    for (u32 i = 0; lateFinals && badges >= GetMonotypeRoadGyms() && i < ARRAY_COUNT(sLateFinals); i++)
    {
        if (sLateFinals[i][0] == type)
            count = AddToPool(dst, count, sLateFinals[i][1]);
    }
    return count;
}

u32 GetMonotypePool(u32 type, u32 badges, u16 *dst)
{
    return BuildPool(type, badges, TRUE, dst);
}

// A pick counts as caught once it or anything it evolves into is: late stretches spawn picks already evolved.
static bool32 IsLineCaught(enum Species species)
{
    const struct Evolution *evolutions = GetSpeciesEvolutions(species);

    if (GetSetPokedexFlag(SpeciesToNationalPokedexNum(species), FLAG_GET_CAUGHT))
        return TRUE;
    for (u32 i = 0; evolutions != NULL && evolutions[i].method != EVOLUTIONS_END; i++)
    {
        if (IsLineCaught(evolutions[i].targetSpecies))
            return TRUE;
    }
    return FALSE;
}

// For the Master Ball: how many kinds the type's picks are (with all three starters, without the late finals)
// and how many of them the player has caught.
u32 GetMonotypeTypeDex(u32 type, u32 *caught)
{
    u16 pool[MONOTYPE_POOL_SIZE];
    u32 count = BuildPool(type, GetMonotypeRoadGyms(), FALSE, pool);

    for (u32 i = 0; i < 3; i++)
        count = AddToPool(pool, count, gMonotypeStarters[type][i]);
    *caught = 0;
    for (u32 i = 0; i < count; i++)
        *caught += IsLineCaught(pool[i]);
    return count;
}

// --- The exchange center: an aide in every Pokémon Center swaps three off-type Pokémon from the PC for one
// of the player's type, which the player picks from a list: any line of the type but legendaries, at
// Lv5 or its evolution level. One exchange from the start and one more per Badge (data/scripts/monotype_systems.inc) ---

struct MonotypeExchangeLine
{
    u16 species;
    u8 badges;      // how many Badges it takes
    const u8 *name; // for forms; NULL: the species' name
};

#include "data/exchange.h"

#define EXCHANGE_MONS 3
#define EXCHANGE_LEVEL 5
static EWRAM_DATA u8 sExchangeMons[EXCHANGE_MONS][2] = {0}; // box and position of the ones picked so far
static EWRAM_DATA u8 sExchangeCount = 0;
static EWRAM_DATA u16 sExchangeWanted = 0; // the place in the type's list, from 1; 0: none

// The nth line (from 1) the aide has for a type, whatever the Badges; NULL past the last.
static const struct MonotypeExchangeLine *GetExchangeLine(u32 type, u32 n)
{
    if (n == 0 || n > sExchangeRanges[type][1])
        return NULL;
    return &sExchangeLines[sExchangeRanges[type][0] + n - 1];
}

enum Species GetMonotypeExchangeSpecies(u32 type, u32 n)
{
    const struct MonotypeExchangeLine *line = GetExchangeLine(type, n);

    return line == NULL ? SPECIES_NONE : line->species;
}

u32 GetMonotypeExchangeBadges(u32 type, u32 n)
{
    const struct MonotypeExchangeLine *line = GetExchangeLine(type, n);

    return line == NULL ? 0 : line->badges;
}

static const u8 *GetExchangeName(const struct MonotypeExchangeLine *line)
{
    return line->name != NULL ? line->name : GetSpeciesName(line->species);
}

// A Pokémon in the PC that the aide takes: not an Egg, not the player's type, not picked already.
bool32 IsMonotypeExchangeMon(struct BoxPokemon *boxMon)
{
    if (GetMonotype() == TYPE_NONE || GetBoxMonData(boxMon, MON_DATA_SPECIES) == SPECIES_NONE
     || GetBoxMonData(boxMon, MON_DATA_IS_EGG) || IsBoxMonAllowedInParty(boxMon))
        return FALSE;
    for (u32 i = 0; i < sExchangeCount; i++)
    {
        if (boxMon == GetBoxedMonPtr(sExchangeMons[i][0], sExchangeMons[i][1]))
            return FALSE;
    }
    return TRUE;
}

// Special: begins an exchange. VAR_RESULT: how many Pokémon in the PC the aide would take.
u16 StartMonotypeExchange(void)
{
    u32 count = 0;

    sExchangeCount = 0;
    sExchangeWanted = 0;
    for (u32 box = 0; box < TOTAL_BOXES_COUNT; box++)
    {
        for (u32 i = 0; i < IN_BOX_COUNT; i++)
            count += IsMonotypeExchangeMon(GetBoxedMonPtr(box, i));
    }
    return count;
}

// Special. VAR_RESULT: how many exchanges are left, one from the start and one per Badge. Also goes to STR_VAR_1.
u16 GetMonotypeExchangesLeft(void)
{
    u32 allowed = 1 + CountBadges(), used = VarGet(VAR_MONOTYPE_EXCHANGES);
    u32 left = allowed > used ? allowed - used : 0;

    ConvertIntToDecimalStringN(gStringVar1, left, STR_CONV_MODE_LEFT_ALIGN, 1);
    return left;
}

static bool32 EvolvesInto(enum Species species, enum Species target)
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

// Whether Petalburg's gift may be the nth line of the type's list: one from the start, and of no family the run is given
// anyway (starters, Mr. Stone's Egg, the guardians, the legendary, the six spots). The exchange itself has them all.
bool32 IsMonotypeGiftLine(u32 type, u32 n)
{
    const struct MonotypeExchangeLine *line = GetExchangeLine(type, n);
    u16 given[3 + 1 + 1 + MONOTYPE_TRIALS + MONOTYPE_SPOTS];
    u32 count = 0;

    if (line == NULL || line->badges != 0)
        return FALSE;
    for (u32 i = 0; i < 3; i++)
        given[count++] = gMonotypeStarters[type][i];
    given[count++] = gMonotypeEggMons[type];
    given[count++] = gMonotypeLegendaries[type];
    for (u32 i = 0; i < MONOTYPE_TRIALS; i++)
        given[count++] = GetMonotypeTrialInfo(type, i, 1);
    for (u32 i = 0; i < MONOTYPE_SPOTS; i++)
        given[count++] = GetMonotypeSpotLegendary(type, i);
    for (u32 i = 0; i < count; i++)
    {
        if (EvolvesInto(line->species, given[i]) || EvolvesInto(given[i], line->species))
            return FALSE;
    }
    return TRUE;
}

// gift: only what Petalburg's gift may be.
static void BuildExchangeList(bool32 gift)
{
    u32 type = GetMonotype(), badges = CountBadges(), total = sExchangeRanges[type][1], count = 0;
    u8 *order = Alloc(total);

    for (u32 n = 1; n <= total; n++)
    {
        const struct MonotypeExchangeLine *line = GetExchangeLine(type, n);
        u32 at;

        if (line->badges > badges || (gift && !IsMonotypeGiftLine(type, n)))
            continue;
        for (at = count++; at > 0 && StringCompare(GetExchangeName(GetExchangeLine(type, order[at - 1])), GetExchangeName(line)) > 0; at--)
            order[at] = order[at - 1];
        order[at] = n;
    }
    MultichoiceDynamic_InitStack(count);
    for (u32 i = 0; i < count; i++)
    {
        const u8 *name = GetExchangeName(GetExchangeLine(type, order[i]));
        u8 *copy = Alloc(StringLength(name) + 1); // the menu frees it
        struct ListMenuItem item = {.name = copy, .id = order[i]};

        StringCopy(copy, name);
        MultichoiceDynamic_PushElement(item);
    }
    Free(order);
}

// Special: puts what the aide has for the type at these Badges, by name, on the stack `dynmultistack` shows. The
// choice comes back as the place in the type's list (not the species: 127 is both Pinsir and the B button).
void BuildMonotypeExchangeList(void)
{
    BuildExchangeList(FALSE);
}

// Special: the same for Petalburg's gift.
void BuildMonotypeGiftList(void)
{
    BuildExchangeList(TRUE);
}

// Special, with the list's choice in VAR_RESULT: notes it. Its name goes to STR_VAR_1, its level to STR_VAR_2.
void SetMonotypeExchangeWanted(void)
{
    const struct MonotypeExchangeLine *line = GetExchangeLine(GetMonotype(), gSpecialVar_Result);

    sExchangeWanted = 0;
    if (line == NULL || line->badges > CountBadges())
        return;
    sExchangeWanted = gSpecialVar_Result;
    StringCopy(gStringVar1, GetExchangeName(line));
    ConvertIntToDecimalStringN(gStringVar2, max(EXCHANGE_LEVEL, GetMonotypeWildMinLevel(line->species)), STR_CONV_MODE_LEFT_ALIGN, 3);
}

// Special, after `chooseboxmon SELECT_PC_MON_EXCHANGE`: notes the pick. VAR_RESULT: how many are picked.
u16 RememberMonotypeExchangeMon(void)
{
    if (sExchangeCount < EXCHANGE_MONS)
    {
        sExchangeMons[sExchangeCount][0] = gSpecialVar_MonBoxId;
        sExchangeMons[sExchangeCount][1] = gSpecialVar_MonBoxPos;
        sExchangeCount++;
    }
    return sExchangeCount;
}

// Special. VAR_RESULT: whether one of the three is shiny or a legendary; its species' name goes to STR_VAR_3.
bool8 IsMonotypeExchangeMonSpecial(void)
{
    for (u32 i = 0; i < sExchangeCount; i++)
    {
        struct BoxPokemon *boxMon = GetBoxedMonPtr(sExchangeMons[i][0], sExchangeMons[i][1]);
        enum Species species = GetBoxMonData(boxMon, MON_DATA_SPECIES);

        if (GetBoxMonData(boxMon, MON_DATA_IS_SHINY) || IsLegendarySpecies(species))
        {
            StringCopy(gStringVar3, GetSpeciesName(species));
            return TRUE;
        }
    }
    return FALSE;
}

// Puts what the three hold in the bag; all of it or nothing. How many items, or -1 if the bag is too full.
static s32 TakeExchangeItems(void)
{
    enum Item items[EXCHANGE_MONS];
    s32 count = 0;

    for (u32 i = 0; i < EXCHANGE_MONS; i++)
    {
        enum Item item = GetBoxMonData(GetBoxedMonPtr(sExchangeMons[i][0], sExchangeMons[i][1]), MON_DATA_HELD_ITEM);

        if (item == ITEM_NONE)
            continue;
        if (!AddBagItem(item, 1))
        {
            while (count > 0)
                RemoveBagItem(items[--count], 1);
            return -1;
        }
        items[count++] = item;
    }
    return count;
}

// The Pokémon asked for arrives, in the party or the PC (MON_GIVEN_TO_PARTY and so on). Its name goes to STR_VAR_1.
static u32 GiveExchangeLine(const struct MonotypeExchangeLine *line)
{
    sExchangeWanted = 0;
    // Not CreateWildMon, which raises the level to the team's.
    CreateScriptedWildMon(line->species, max(EXCHANGE_LEVEL, GetMonotypeWildMinLevel(line->species)), ITEM_NONE);
    GetSetPokedexFlag(SpeciesToNationalPokedexNum(line->species), FLAG_SET_SEEN);
    GetSetPokedexFlag(SpeciesToNationalPokedexNum(line->species), FLAG_SET_CAUGHT);
    StringCopy(gStringVar1, GetExchangeName(line));
    return GiveCapturedMonToPlayer(&gParties[B_TRAINER_OPPONENT_A][0]);
}

// Special: the three picked leave for good, their items go to the bag, and the Pokémon asked for arrives.
// VAR_RESULT: MON_GIVEN_TO_PARTY, MON_GIVEN_TO_PC, or MON_CANT_GIVE if the bag has no room for the items (nothing
// has happened then). VAR_0x8004: how many items came back.
u16 DoMonotypeExchange(void)
{
    const struct MonotypeExchangeLine *line = GetExchangeLine(GetMonotype(), sExchangeWanted);
    s32 items;

    if (sExchangeCount != EXCHANGE_MONS || line == NULL || GetMonotypeExchangesLeft() == 0)
        return MON_CANT_GIVE;
    items = TakeExchangeItems();
    if (items < 0)
        return MON_CANT_GIVE;
    gSpecialVar_0x8004 = items;
    for (u32 i = 0; i < EXCHANGE_MONS; i++)
        ZeroBoxMonAt(sExchangeMons[i][0], sExchangeMons[i][1]);
    sExchangeCount = 0;
    VarSet(VAR_MONOTYPE_EXCHANGES, VarGet(VAR_MONOTYPE_EXCHANGES) + 1);
    return GiveExchangeLine(line);
}

// --- The Petalburg gift (the owner, Dec 26): the types that are thin before the first Gym get one Pokémon from the
// list for nothing from Petalburg's aide, once, before the first Badge. It is not one of the exchanges ---

static const u8 sGiftTypes[] = {TYPE_DRAGON, TYPE_FAIRY, TYPE_FIRE, TYPE_ICE, TYPE_STEEL};

// Whether the gift still waits for this player, wherever they are (the quest log's Next Step tells of it).
bool32 IsMonotypeGiftWaiting(void)
{
    if (FlagGet(FLAG_RECEIVED_PETALBURG_GIFT) || CountBadges() != 0)
        return FALSE;
    for (u32 i = 0; i < ARRAY_COUNT(sGiftTypes); i++)
    {
        if (sGiftTypes[i] == GetMonotype())
            return TRUE;
    }
    return FALSE;
}

// Special, on talking to an aide: TRUE if this is the one with the gift.
bool8 IsMonotypeGiftHere(void)
{
    return gSaveBlock1Ptr->location.mapGroup == MAP_GROUP(MAP_PETALBURG_CITY_POKEMON_CENTER_1F)
        && gSaveBlock1Ptr->location.mapNum == MAP_NUM(MAP_PETALBURG_CITY_POKEMON_CENTER_1F) && IsMonotypeGiftWaiting();
}

// Special, after SetMonotypeExchangeWanted: hands it over. VAR_RESULT as for DoMonotypeExchange; MON_CANT_GIVE if
// nothing was chosen or the PC is full too (nothing has happened then).
u16 DoMonotypeGift(void)
{
    const struct MonotypeExchangeLine *line = GetExchangeLine(GetMonotype(), sExchangeWanted);
    u32 result;

    if (line == NULL || !IsMonotypeGiftWaiting() || !IsMonotypeGiftLine(GetMonotype(), sExchangeWanted))
        return MON_CANT_GIVE;
    result = GiveExchangeLine(line);
    if (result != MON_CANT_GIVE)
        FlagSet(FLAG_RECEIVED_PETALBURG_GIFT);
    return result;
}

// The type a menu shows for one Pokemon's move. Raging Bull takes its user's form's type (Paldean Tauros); the base
// shows that only with P_SHOW_DYNAMIC_TYPES, which would change what Hidden Power, Weather Ball and others show too.
enum Type MonotypeShownMoveType(struct Pokemon *mon, enum Move move)
{
    if (GetMoveEffect(move) == EFFECT_RAGING_BULL)
        return CheckDynamicMoveType(mon, move, 0, MON_OUTSIDE_BATTLE);
    return GetMoveType(move);
}
