#include "global.h"
#include "battle.h"
#include "battle_setup.h"
#include "battle_util.h"
#include "data.h"
#include "event_data.h"
#include "field_screen_effect.h"
#include "item.h"
#include "main.h"
#include "monotype.h"
#include "monotype_sim.h" // the moveset styles; a running sim seeds the rival
#include "new_game.h"
#include "overworld.h"
#include "pokemon.h"
#include "random.h"
#include "regions.h"
#include "shop_criteria.h"
#include "wild_encounter.h"
#include "constants/battle_ai.h"
#include "constants/battle_partner.h"
#include "constants/opponents.h"
#include "constants/monotype_quests.h"

// Teams a run of some type could have by a given badge: the simulator's player side, and (P5) the rival's and
// Wally's teams, which are built from the same tables a player of that type catches from.

#define POOL_SIZE 160
#define MAX_CANDIDATE_MOVES 200
#define LEGENDARY_BADGES 7  // caught at the Sky Pillar before Juan
#define LEGENDARY_LEVEL 50
#define SURF_BADGES 5


static bool32 HasType(enum Species species, u32 type)
{
    return GetSpeciesType(species, 0) == type || GetSpeciesType(species, 1) == type;
}

static void AddUnique(u16 *list, u32 *count, u32 max, u32 value)
{
    for (u32 i = 0; i < *count; i++)
    {
        if (list[i] == value)
            return;
    }
    if (*count < max)
        list[(*count)++] = value;
}

static void AddWildMons(u16 *pool, u32 *count, const struct WildPokemonInfo *info, u32 slots, u32 type)
{
    for (u32 i = 0; info != NULL && i < slots; i++)
    {
        if (HasType(info->wildPokemon[i].species, type))
            AddUnique(pool, count, POOL_SIZE, info->wildPokemon[i].species);
    }
}

// Every species a run of this type can have caught with this many badges, as it is caught.
// shortcut: fishing, Rock Smash, gift and fossil Pokémon are left out; add them if a type looks short of options.
// `gifts`: the guardians of the trials passed by then (badges 3, 5, 7), which the player may catch: GIFTS_POOL adds
// them like any catch, GIFTS_TAKEN right behind the lead, where the team always has room for them.
enum { GIFTS_NONE, GIFTS_POOL, GIFTS_TAKEN };

static u32 GetPool(u32 type, u32 badges, enum Species lead, bool32 legendary, u32 gifts, u16 *pool)
{
    u32 count = 0;
    bool32 starters = lead == gMonotypeStarters[type][0] || lead == gMonotypeStarters[type][1] || lead == gMonotypeStarters[type][2];

    AddUnique(pool, &count, POOL_SIZE, lead); // slot 0 leads the team
    for (u32 stage = 0; stage < MONOTYPE_TRIALS && gifts != GIFTS_NONE; stage++)
    {
        if (badges >= GetMonotypeTrialBadges(stage) && GetMonotypeTrialInfo(type, stage, 1) != SPECIES_NONE)
            AddUnique(pool, &count, POOL_SIZE, GetMonotypeTrialInfo(type, stage, 1));
    }
    AddUnique(pool, &count, POOL_SIZE, gMonotypeEarlyWildMons[type][0]);
    AddUnique(pool, &count, POOL_SIZE, gMonotypeEarlyWildMons[type][1]);
    if (gifts != GIFTS_NONE && badges >= 2) // Mr. Stone's Egg, a catch like any other
        AddUnique(pool, &count, POOL_SIZE, gMonotypeEggMons[type]);
    for (u32 segment = 0; segment < badges; segment++)
    {
        for (u32 i = 0; i < MONOTYPE_SEGMENT_PICKS; i++)
        {
            if (gMonotypeSegmentMons[type][segment][i].species != SPECIES_NONE)
                AddUnique(pool, &count, POOL_SIZE, gMonotypeSegmentMons[type][segment][i].species);
        }
    }
    if (badges >= 5) // MONOTYPE_RARE_SEGMENT: the other starters and the rares
    {
        for (u32 i = 0; i < 3 && starters; i++) // Wally shows the type's other species
            AddUnique(pool, &count, POOL_SIZE, gMonotypeStarters[type][i]);
        for (u32 i = 0; i < MONOTYPE_RARE_PICKS && gMonotypeRareMons[type][i] != SPECIES_NONE; i++)
            AddUnique(pool, &count, POOL_SIZE, gMonotypeRareMons[type][i]);
    }
    for (u32 i = 0; gWildMonHeaders[i].mapGroup != MAP_GROUP(MAP_UNDEFINED); i++)
    {
        const struct WildEncounterTypes *wild = &gWildMonHeaders[i].encounterTypes[0];
        s32 segment = GetMonotypeMapSegment(gWildMonHeaders[i].mapGroup, gWildMonHeaders[i].mapNum);

        if (segment < 0 || segment > badges)
            continue;
        AddWildMons(pool, &count, wild->landMonsInfo, NUM_LAND_MONS_ENCOUNTER_SLOTS, type);
        if (badges >= SURF_BADGES)
            AddWildMons(pool, &count, wild->waterMonsInfo, NUM_WATER_MONS_ENCOUNTER_SLOTS, type);
    }
    if (legendary && badges >= LEGENDARY_BADGES)
        AddUnique(pool, &count, POOL_SIZE, gMonotypeLegendaries[type]);
    // With all eight Badges the six spots are open, and three of them stand before the League (Decided Dec 18).
    // shortcut: all six from Badge 8 on, also against Maxie and Archie, who are met with two at most.
    for (u32 spot = 0; spot < MONOTYPE_SPOTS && legendary && badges >= NUM_BADGES; spot++)
        AddUnique(pool, &count, POOL_SIZE, GetMonotypeSpotLegendary(type, spot));
    return count;
}

static bool32 IsRegionLocked(const struct Evolution *evolution)
{
    for (u32 i = 0; evolution->params != NULL && evolution->params[i].condition != CONDITIONS_END; i++)
    {
        if (evolution->params[i].condition == IF_REGION && evolution->params[i].arg1 != GetCurrentRegion())
            return TRUE;
    }
    return FALSE;
}

// The form a player would have at this level: level evolutions, and item evolutions once shops sell the item.
// Never evolves out of the type. A branch (Eevee) picks one at random.
// shortcut: evolutions with a condition but no level (friendship, a known move) are assumed done by Lv 20,
// and evolution items no shop sells count as owned; refine if a type's win rates hang on one of them.
static enum Species Evolve(enum Species species, u32 level, u32 type, u32 badges, rng_value_t *rng)
{
    for (u32 stage = 0; stage < 3; stage++)
    {
        const struct Evolution *evolutions = GetSpeciesEvolutions(species);
        u16 targets[16];
        u32 count = 0;

        for (u32 i = 0; evolutions != NULL && evolutions[i].method != EVOLUTIONS_END; i++)
        {
            const struct Evolution *evo = &evolutions[i];
            bool32 reached;

            if (evo->method == EVO_LEVEL || evo->method == EVO_LEVEL_BATTLE_ONLY)
                reached = (evo->param != 0 ? evo->param : 20) <= level;
            else if (evo->method == EVO_ITEM) // not before Lv 10: there is no shop to buy the item in before Rustboro
                reached = level >= 10 && GetEvoItemShopBadges(evo->param) <= badges;
            else
                reached = FALSE;
            if (reached && HasType(evo->targetSpecies, type) && !IsRegionLocked(evo))
                AddUnique(targets, &count, ARRAY_COUNT(targets), evo->targetSpecies);
        }
        if (count == 0)
            break;
        species = targets[LocalRandom(rng) % count];
    }
    return species;
}

// Multi-hit moves count as 3 hits (S6).
static u32 EffectivePower(enum Move move)
{
    if (IsMultiHitMove(move))
        return GetMovePower(move) * 3;
    return GetMovePower(move) * max(1, GetMoveStrikeCount(move));
}

// How good an attack is for this species: power x accuracy x STAB x the stat it uses. 0 for status moves
// and attacks that only work in special situations.
static u32 ScoreMove(enum Move move, enum Species species)
{
    u32 power = EffectivePower(move);
    u32 accuracy = GetMoveAccuracy(move) != 0 ? GetMoveAccuracy(move) : 100;
    u32 stat = GetMoveCategory(move) == DAMAGE_CATEGORY_PHYSICAL ? GetSpeciesBaseAttack(species) : GetSpeciesBaseSpAttack(species);

    if (GetMoveCategory(move) == DAMAGE_CATEGORY_STATUS || power < 10)
        return 0;
    switch (GetMoveEffect(move))
    {
    case EFFECT_DREAM_EATER:
    case EFFECT_FOCUS_PUNCH:
    case EFFECT_FIRST_TURN_ONLY:
    case EFFECT_LAST_RESORT:
    case EFFECT_BELCH:
    case EFFECT_SNORE:
    case EFFECT_SYNCHRONOISE:
    case EFFECT_STEEL_ROLLER:
    case EFFECT_FLING:
    case EFFECT_NATURAL_GIFT:
    case EFFECT_FUTURE_SIGHT:
        return 0;
    case EFFECT_TWO_TURNS_ATTACK:
    case EFFECT_SOLAR_BEAM:
    case EFFECT_SEMI_INVULNERABLE:
        power /= 2;
        break;
    default:
        break;
    }
    if (move == MOVE_EXPLOSION || move == MOVE_SELF_DESTRUCT || move == MOVE_MISTY_EXPLOSION)
        return 0;
    if (MoveHasAdditionalEffectSelf(move, MOVE_EFFECT_RECHARGE))
        power /= 2;
    return power * accuracy * (HasType(species, GetMoveType(move)) ? 3 : 2) * stat;
}

// Level-up moves so far, TMs sold with this many badges, and egg moves once the relearner teaches them (badge 3).
// shortcut: no moves kept from earlier stages or from tutors.
static u32 GetCandidateMoves(enum Species species, u32 level, u32 badges, u16 *moves)
{
    const struct LevelUpMove *learnset = GetSpeciesLevelUpLearnset(species);
    const u16 *eggMoves = GetSpeciesEggMoves(species);
    u32 count = 0;

    for (u32 i = 0; learnset[i].move != LEVEL_UP_MOVE_END; i++)
    {
        if (learnset[i].level <= level)
            AddUnique(moves, &count, MAX_CANDIDATE_MOVES, learnset[i].move);
    }
    for (u32 i = 1; i <= gTMsForSaleByBadges[badges]; i++)
    {
        if (CanLearnTeachableMove(species, GetTMHMMoveId(i)))
            AddUnique(moves, &count, MAX_CANDIDATE_MOVES, GetTMHMMoveId(i));
    }
    for (u32 i = 0; badges >= 3 && eggMoves[i] != MOVE_UNAVAILABLE; i++)
        AddUnique(moves, &count, MAX_CANDIDATE_MOVES, eggMoves[i]);
    return count;
}

// Moves the best-scoring candidate to the front of the unpicked part of the list. With newType, it must be of a
// type no picked attack has. FALSE if nothing useful is left.
static bool32 PickBestMove(u16 *moves, u32 count, u32 picked, enum Species species, bool32 newType)
{
    u32 best = 0, bestScore = 0;
    u16 temp;

    for (u32 i = picked; i < count; i++)
    {
        u32 score = ScoreMove(moves[i], species);
        bool32 typeTaken = FALSE;

        for (u32 j = 0; newType && j < picked; j++)
        {
            if (GetMoveType(moves[j]) == GetMoveType(moves[i]))
                typeTaken = TRUE;
        }
        if (score > bestScore && !typeTaken)
            best = i, bestScore = score;
    }
    if (bestScore == 0)
        return FALSE;
    SWAP(moves[picked], moves[best], temp);
    return TRUE;
}

static void GiveMoves(struct Pokemon *mon, enum Species species, u32 level, u32 badges, u32 style, rng_value_t *rng)
{
    u16 moves[MAX_CANDIDATE_MOVES];
    u32 count = GetCandidateMoves(species, level, badges, moves);
    u16 temp;
    u32 picked = 0;

    if (style == MONOTYPE_SIM_STYLE_LEVEL_UP)
        return;
    if (style == MONOTYPE_SIM_STYLE_MIXED)
    {
        u16 status[MAX_CANDIDATE_MOVES];
        u32 statusCount = 0;

        for (u32 i = 0; i < count; i++)
        {
            if (GetMoveCategory(moves[i]) == DAMAGE_CATEGORY_STATUS)
                status[statusCount++] = i;
        }
        if (statusCount != 0)
        {
            u32 i = status[LocalRandom(rng) % statusCount];
            SWAP(moves[0], moves[i], temp);
            picked = 1;
        }
    }
    if (style == MONOTYPE_SIM_STYLE_RANDOM && PickBestMove(moves, count, 0, species, FALSE))
    {
        for (picked = 1; picked < min(count, MAX_MON_MOVES); picked++)
        {
            u32 i = picked + LocalRandom(rng) % (count - picked);
            SWAP(moves[picked], moves[i], temp);
        }
    }
    while (picked < MAX_MON_MOVES && style != MONOTYPE_SIM_STYLE_STAB && PickBestMove(moves, count, picked, species, TRUE))
        picked++;
    while (picked < MAX_MON_MOVES && PickBestMove(moves, count, picked, species, FALSE))
        picked++;
    if (picked == 0) // no attack at all (level-up moves only give status): keep the default moveset
        return;
    for (u32 i = 0; i < MAX_MON_MOVES; i++)
        SetMonMoveSlot(mon, i < picked ? moves[i] : MOVE_NONE, i);
}

static const u16 sTypeItems[NUMBER_OF_MON_TYPES] =
{
    [TYPE_NORMAL] = ITEM_SILK_SCARF,
    [TYPE_FIGHTING] = ITEM_BLACK_BELT,
    [TYPE_FLYING] = ITEM_SHARP_BEAK,
    [TYPE_POISON] = ITEM_POISON_BARB,
    [TYPE_GROUND] = ITEM_SOFT_SAND,
    [TYPE_ROCK] = ITEM_HARD_STONE,
    [TYPE_BUG] = ITEM_SILVER_POWDER,
    [TYPE_GHOST] = ITEM_SPELL_TAG,
    [TYPE_STEEL] = ITEM_METAL_COAT,
    [TYPE_FIRE] = ITEM_CHARCOAL,
    [TYPE_WATER] = ITEM_MYSTIC_WATER,
    [TYPE_GRASS] = ITEM_MIRACLE_SEED,
    [TYPE_ELECTRIC] = ITEM_MAGNET,
    [TYPE_PSYCHIC] = ITEM_TWISTED_SPOON,
    [TYPE_ICE] = ITEM_NEVER_MELT_ICE,
    [TYPE_DRAGON] = ITEM_DRAGON_FANG,
    [TYPE_DARK] = ITEM_BLACK_GLASSES,
    [TYPE_FAIRY] = ITEM_FAIRY_FEATHER,
};

// What a player who uses held items would have: the type's boosting item on the lead (a planned mentor gift),
// Leftovers on one Pokémon late on (badge 6), and a healing berry on the rest (Oran, then Sitrus from badge 3).
// shortcut: no Mega Stones or choice items, since the game doesn't hand them out yet; add them with S10's rewards.
static void GiveItem(struct Pokemon *mon, u32 slot, u32 type, u32 badges)
{
    u16 item = badges >= 3 ? ITEM_SITRUS_BERRY : ITEM_ORAN_BERRY;

    if (slot == 0)
        item = sTypeItems[type];
    else if (slot == 1 && badges >= 6)
        item = ITEM_LEFTOVERS;
    SetMonData(mon, MON_DATA_HELD_ITEM, &item);
}

static enum Species PickStarter(u32 type, u32 seed)
{
    rng_value_t rng = LocalRandomSeed(seed);
    return gMonotypeStarters[type][LocalRandom(&rng) % 3];
}

struct Team
{
    struct Pokemon *party;
    u32 seed;
    u8 type;
    u8 badges;
    u8 level;
    u8 style;
    bool8 items;
    bool8 legendary;
    u8 gifts;     // GIFTS_*: the simulated player's trial guardians
    u8 restLevel; // not 0: everyone but the lead is at this level (a player who carries the game with one Pokémon)
    u16 lead;     // one of the type's three starters, or for Wally the Pokémon he caught in Petalburg
    u8 aceLevels; // how far above the rest the lead is (bosses)
    u8 sure;      // this many of the type's trial guardians and legendaries are surely on the team (the sim's League)
};

// Adds Pokémon the type could have caught with `poolBadges` badges, at `poolLevel`, until the party holds
// `partySize`. Each is built as it would be now (team->level and team->badges), and what it evolves into hangs
// only on the seed and the species: a rival's early catches are the same Pokémon, grown up, in every later fight.
static u32 AddMons(const struct Team *team, u32 count, u32 poolBadges, u32 poolLevel, u32 partySize)
{
    rng_value_t rng = LocalRandomSeed(team->seed + poolBadges);
    u16 pool[POOL_SIZE], temp;
    u32 poolCount = GetPool(team->type, poolBadges, team->lead, team->legendary, team->gifts, pool);
    u32 taken = 0; // the guardians right behind the lead keep their places
    enum Species guardians[MONOTYPE_TRIALS] = {SPECIES_NONE, SPECIES_NONE, SPECIES_NONE};

    for (u32 stage = 0; stage < MONOTYPE_TRIALS && team->gifts != GIFTS_NONE; stage++)
    {
        if (poolBadges >= GetMonotypeTrialBadges(stage))
            guardians[stage] = GetMonotypeTrialInfo(team->type, stage, 1);
    }
    while (team->gifts == GIFTS_TAKEN && taken < MONOTYPE_TRIALS && 1 + taken < poolCount
        && (pool[1 + taken] == guardians[0] || pool[1 + taken] == guardians[1] || pool[1 + taken] == guardians[2]))
        taken++;
    // The League (user, Dec 19): whoever gets that far has trial guardians and legendaries, and brings some.
    // They move to the front of the pool and the seed picks `sure` of them, right behind the lead.
    if (team->sure != 0)
    {
        u32 found = 0;

        for (u32 i = 1; i < poolCount; i++)
        {
            bool32 special = pool[i] == gMonotypeLegendaries[team->type] || pool[i] == guardians[0] || pool[i] == guardians[1] || pool[i] == guardians[2];

            for (u32 spot = 0; spot < MONOTYPE_SPOTS; spot++)
                special |= pool[i] == GetMonotypeSpotLegendary(team->type, spot);
            if (special)
            {
                SWAP(pool[1 + found], pool[i], temp);
                found++;
            }
        }
        for (taken = 0; taken < min(team->sure, found); taken++)
        {
            u32 j = taken + LocalRandom(&rng) % (found - taken);

            SWAP(pool[1 + taken], pool[1 + j], temp);
        }
    }

    for (u32 i = 0; i < poolCount && count < min(partySize, PARTY_SIZE); i++)
    {
        u32 j = i <= taken ? i : i + LocalRandom(&rng) % (poolCount - i); // shuffle as we go; the lead stays first
        u32 monLevel = count != 0 && team->restLevel != 0 ? team->restLevel : team->level + (count == 0 ? team->aceLevels : 0);
        rng_value_t monRng;
        enum Species species;
        bool32 onTeam = FALSE;

        SWAP(pool[i], pool[j], temp);
        if (GetMonotypeWildMinLevel(pool[i]) > poolLevel && pool[i] != guardians[0] && pool[i] != guardians[1] && pool[i] != guardians[2])
            continue; // an evolved form found in the wild above this level (a guardian is caught as it is)
        if (count != 0 && pool[i] == team->lead)
            continue; // already there, and maybe a stage ahead of a second one
        if (pool[i] == gMonotypeLegendaries[team->type])
            monLevel = max(monLevel, LEGENDARY_LEVEL);
        for (u32 stage = 0; stage < MONOTYPE_TRIALS; stage++)
        {
            if (count != 0 && pool[i] == guardians[stage] && pool[i] != SPECIES_NONE)
                monLevel = max(monLevel, GetMonotypeTrialInfo(team->type, stage, 3)); // caught at the trial's level
        }
        monRng = LocalRandomSeed(team->seed + pool[i] * 256);
        species = Evolve(pool[i], monLevel, team->type, team->badges, &monRng);
        for (u32 k = 0; k < count; k++)
        {
            if (GetMonData(&team->party[k], MON_DATA_SPECIES) == species)
                onTeam = TRUE; // two pool entries evolved into the same species
        }
        if (onTeam)
            continue;
        CreateMonWithIVs(&team->party[count], species, monLevel, LocalRandom32(&monRng), OTID_STRUCT_PLAYER_ID, 15);
        GiveMonInitialMoveset(&team->party[count]); // CreateMon gives no moves, and GiveMoves may keep these
        GiveMoves(&team->party[count], species, monLevel, team->badges, team->style, &monRng);
        if (team->items)
            GiveItem(&team->party[count], count, team->type, team->badges);
        if (team->items && count != 0 && pool[i] == guardians[1] && pool[i] != SPECIES_NONE)
        {
            u16 relic = GetMonotypeTrialInfo(team->type, 1, 2); // the second guardian's own Mega Stone, or the power item
            SetMonData(&team->party[count], MON_DATA_HELD_ITEM, &relic);
        }
        count++;
    }
    return count;
}

// Fills a party with a random team this type could have by now: the starter's line first, then species from
// the pool, all at `level` (evolved forms at least at the level they evolve). Returns its size.
// The same arguments always build the same team.
u32 MonotypeBuildTeam(struct Pokemon *party, u32 type, u32 badges, u32 level, u32 partySize, u32 style, bool32 items, u32 seed)
{
    return MonotypeBuildPlayerTeam(party, type, badges, level, partySize, style, items, seed, FALSE, 0);
}

// The same, for the simulator. Half the teams (by the seed) took the trial guardians, the rest may have caught one.
// `carry`: the shape the agent playthroughs showed, one Pokémon 5 levels over `level` and the rest at two thirds of it.
// `sure`: this many trial guardians and legendaries are on the team whatever the seed (see AddMons).
u32 MonotypeBuildPlayerTeam(struct Pokemon *party, u32 type, u32 badges, u32 level, u32 partySize, u32 style, bool32 items, u32 seed, bool32 carry, u32 sure)
{
    struct Team team = {.party = party, .seed = seed, .type = type, .badges = badges, .level = level, .style = style,
                        .items = items, .legendary = TRUE, .lead = PickStarter(type, seed), .sure = sure,
                        .gifts = (seed >> 8) & 1 ? GIFTS_TAKEN : GIFTS_POOL};

    if (carry)
    {
        team.aceLevels = min(5, MAX_LEVEL - level);
        team.restLevel = max(2, level * 2 / 3);
    }
    ZeroPartyMons(party);
    return AddMons(&team, 0, badges, level, partySize);
}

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
};

static const struct TeamStage sRivalStages[] =
{
    {0, 5, 1, 8},   // Route 103: you have a starter at Lv5-7. The one Pokémon there is at this level itself (no lead's two on top)
    {1, 14, 2, 15}, // Rustboro
    {2, 18, 3, 20}, // Route 110
    {5, 30, 4, 31}, // Route 119
    {6, 40, 5, 45},   // Lilycove: the lead is 42 (user, Dec 24: players arrive at 48)
    {8, 64, 6, 63, TRUE}, // Ever Grande, before the League, the lead 66 (user, Dec 24: real players won 92% at 62): after the legendary spots and the rematches (Dec 18)
};

static const struct TeamStage sWallyStages[] =
{
    {2, 19, 3, 22}, // Mauville, just before Wattson
    {8, 62, 6, 59, TRUE}, // Victory Road and his rematches there
};

// Levels the rival and Wally gain (or, below zero, give up) against each type of player, fight by fight. Like the
// gyms' swap pairs this is one rule for all 18 types: each cell is placed by that type's sim win rate, so a type
// its rival's type crushes meets a rival who is further behind. Written by agents/sim/rival_shift.py.
static const s8 sRivalLevelShifts[ARRAY_COUNT(sRivalStages)][NUMBER_OF_MON_TYPES] =
{
    // RIVAL SHIFTS BEGIN
    {[TYPE_FIGHTING] = -1, [TYPE_GHOST] = -1, [TYPE_DRAGON] = -1, [TYPE_DARK] = -1, [TYPE_STEEL] = -1, [TYPE_FIRE] = -2, [TYPE_GRASS] = -2, [TYPE_ELECTRIC] = -2, [TYPE_ICE] = -2, [TYPE_FAIRY] = -2, [TYPE_ROCK] = -2}, // the lower six lost 22 of 39 first tries at one level up or two (user, Dec 24)
    {[TYPE_NORMAL] = 1, [TYPE_FIGHTING] = 3, [TYPE_FLYING] = -3, [TYPE_POISON] = -1, [TYPE_ROCK] = 2, [TYPE_BUG] = 3, [TYPE_GHOST] = 2, [TYPE_STEEL] = 1, [TYPE_FIRE] = 1, [TYPE_GRASS] = -2, [TYPE_ELECTRIC] = 2, [TYPE_PSYCHIC] = -1, [TYPE_DARK] = 1, [TYPE_FAIRY] = 1},
    {[TYPE_NORMAL] = 1, [TYPE_FIGHTING] = -1, [TYPE_FLYING] = -4, [TYPE_POISON] = -3, [TYPE_GROUND] = -3, [TYPE_ROCK] = -1, [TYPE_STEEL] = -3, [TYPE_FIRE] = -1, [TYPE_WATER] = -3, [TYPE_GRASS] = -2, [TYPE_ELECTRIC] = 2, [TYPE_PSYCHIC] = -1, [TYPE_ICE] = -1, [TYPE_DRAGON] = -3, [TYPE_DARK] = 1, [TYPE_FAIRY] = -1},
    {[TYPE_NORMAL] = 1, [TYPE_FIGHTING] = -4, [TYPE_FLYING] = -3, [TYPE_POISON] = -2, [TYPE_GROUND] = -1, [TYPE_ROCK] = 2, [TYPE_BUG] = 3, [TYPE_GHOST] = -2, [TYPE_STEEL] = 2, [TYPE_FIRE] = 1, [TYPE_WATER] = -1, [TYPE_GRASS] = -4, [TYPE_PSYCHIC] = -1, [TYPE_ICE] = 2, [TYPE_DARK] = -3, [TYPE_FAIRY] = 3, [TYPE_DRAGON] = -2},
    {[TYPE_GROUND] = 1, [TYPE_ROCK] = 1, [TYPE_BUG] = 1, [TYPE_STEEL] = 1, [TYPE_FIRE] = 1, [TYPE_WATER] = 1, [TYPE_GRASS] = -1, [TYPE_PSYCHIC] = 1, [TYPE_ICE] = 1, [TYPE_FAIRY] = 1},
    {[TYPE_NORMAL] = -3, [TYPE_FIGHTING] = -4, [TYPE_FLYING] = -4, [TYPE_ROCK] = -3, [TYPE_STEEL] = -2, [TYPE_FIRE] = -1, [TYPE_WATER] = -1, [TYPE_GRASS] = -2, [TYPE_ELECTRIC] = -2, [TYPE_PSYCHIC] = -3, [TYPE_ICE] = -3, [TYPE_DARK] = -2, [TYPE_FAIRY] = -1, [TYPE_BUG] = -2},
    // RIVAL SHIFTS END
};
static const s8 sWallyLevelShifts[ARRAY_COUNT(sWallyStages)][NUMBER_OF_MON_TYPES] =
{
    // WALLY SHIFTS BEGIN
    {[TYPE_FIGHTING] = 2, [TYPE_FLYING] = 2, [TYPE_POISON] = 2, [TYPE_GROUND] = -1, [TYPE_BUG] = 2, [TYPE_GHOST] = 2, [TYPE_FIRE] = 1, [TYPE_WATER] = 1, [TYPE_GRASS] = 2, [TYPE_PSYCHIC] = -1, [TYPE_ICE] = 2, [TYPE_DRAGON] = 2, [TYPE_DARK] = 1, [TYPE_FAIRY] = 3},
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

static s32 FindStage(const struct Trainer *trainer, const u16 trainers[][6], u32 stages)
{
    for (u32 stage = 0; stage < stages; stage++)
    {
        for (u32 i = 0; i < 6; i++)
        {
            if (trainers[stage][i] != TRAINER_NONE && trainer == GetTrainerStructFromId(trainers[stage][i]))
                return stage;
        }
    }
    return -1;
}

// Which of the rival's fights this trainer is (0: Route 103 ... 5: Ever Grande), or -1.
s32 GetMonotypeRivalFight(u32 trainerId)
{
    return FindStage(GetTrainerStructFromId(trainerId), sRivalTrainers, ARRAY_COUNT(sRivalStages));
}

// The ace holds its Mega Stone if its species has a Mega; otherwise the last teammate that has one does.
static void GiveMegaStone(struct Pokemon *party, u32 count)
{
    for (s32 i = count - 1; i >= 0; i--)
    {
        const struct FormChange *changes = GetSpeciesFormChanges(GetMonData(&party[i], MON_DATA_SPECIES));

        for (u32 j = 0; changes != NULL && changes[j].method != FORM_CHANGE_TERMINATOR; j++)
        {
            if (changes[j].method == FORM_CHANGE_BATTLE_MEGA_EVOLUTION_ITEM)
            {
                u16 item = changes[j].param1;
                SetMonData(&party[i], MON_DATA_HELD_ITEM, &item);
                return;
            }
        }
    }
}

// Route 103 is a friendly first battle: the rival's starter holds back the attacks that are super effective
// against the player's type, even if that leaves it none (an Abra with Confusion beat Poison 3 times in 4).
static void DropSuperEffectiveMoves(struct Pokemon *mon, u32 type)
{
    u16 kept[MAX_MON_MOVES];
    u32 count = 0;

    for (u32 i = 0; i < MAX_MON_MOVES; i++)
    {
        u16 move = GetMonData(mon, MON_DATA_MOVE1 + i);

        if (move == MOVE_NONE)
            continue;
        if (GetMoveCategory(move) != DAMAGE_CATEGORY_STATUS && GetTypeModifier(GetMoveType(move), type) > UQ_4_12(1.0))
            continue;
        kept[count++] = move;
    }
    if (count == 0)
        return;
    for (u32 i = 0; i < MAX_MON_MOVES; i++)
        SetMonMoveSlot(mon, i < count ? kept[i] : MOVE_NONE, i);
}

// The type the rival trains against a player of `type`.
u32 GetMonotypeRivalType(u32 type)
{
    return sRivalTypes[type];
}

static const struct TeamStage *GetStage(const struct Trainer *trainer, bool32 *wally)
{
    s32 fight = FindStage(trainer, sRivalTrainers, ARRAY_COUNT(sRivalStages));

    *wally = fight < 0;
    if (fight >= 0)
        return &sRivalStages[fight];
    fight = FindStage(trainer, sWallyTrainers, ARRAY_COUNT(sWallyStages));
    return fight >= 0 ? &sWallyStages[fight] : NULL;
}

// The Gym Leaders' rematch teams list no moves in trainers.party: each Pokémon gets the generator's strongest
// attack of four different types, with every TM on sale.
// shortcut: no status moves or EVs and no sim run; write real sets if the rematches prove too easy.
void GiveMonotypeRematchMoves(struct Pokemon *party, const struct Trainer *trainer, u32 count)
{
    rng_value_t rng = LocalRandomSeed(0);

    for (u32 i = 0; i < count && IsMonotypeGymRematch(trainer); i++)
        GiveMoves(&party[i], GetMonData(&party[i], MON_DATA_SPECIES), GetMonData(&party[i], MON_DATA_LEVEL), NUM_BADGES, MONOTYPE_SIM_STYLE_COVERAGE, &rng);
}

// For the simulator: the level to sample players below, or 0 for a trainer with a team of their own.
u32 GetMonotypeGeneratedBossLevel(const struct Trainer *trainer)
{
    bool32 wally;
    const struct TeamStage *stage = GetStage(trainer, &wally);
    return stage != NULL ? stage->simLevel : 0;
}

// Builds the rival's or Wally's team for this fight and returns its size, or 0 for any other trainer.
// Every earlier fight's picks are made again first, so the team only ever grows.
u32 MonotypeBuildGeneratedBoss(struct Pokemon *party, const struct Trainer *trainer)
{
    u32 type = VarGet(VAR_MONOTYPE);
    bool32 wally;
    const struct TeamStage *fight = GetStage(trainer, &wally);
    struct Pokemon ace;
    u32 count = 0;

    if (fight == NULL || type >= NUMBER_OF_MON_TYPES || sRivalTypes[type] == TYPE_NONE)
        return 0; // another trainer, or no type picked

    // One team per save file. The simulator's seed stands in for the save, to meet many of them.
    u32 seed = gMonotypeSim.state == MONOTYPE_SIM_RUNNING ? ~gMonotypeSim.seed : GetTrainerId(gSaveBlock2Ptr->playerTrainerId);
    s32 shift = wally ? sWallyLevelShifts[fight - sWallyStages][type] : sRivalLevelShifts[fight - sRivalStages][type];
    struct Team team = {.party = party, .seed = seed, .type = wally ? type : sRivalTypes[type], .badges = fight->badges,
                        .level = max(fight->level + shift, 2),
                        // The fights before the second badge are lessons: no TM moves and no held items.
                        .style = fight->badges >= 2 ? MONOTYPE_SIM_STYLE_MIXED : MONOTYPE_SIM_STYLE_LEVEL_UP,
                        .items = fight->badges >= 2,
                        .lead = wally ? GetMonotypeWallyMon() : PickStarter(sRivalTypes[type], seed), .aceLevels = fight->badges == 0 ? 0 : 2};

    ZeroPartyMons(party);
    for (const struct TeamStage *stage = wally ? sWallyStages : sRivalStages; stage <= fight; stage++)
        count = AddMons(&team, count, stage->badges, stage->level, stage->size);
    ace = party[0]; // comes out last
    party[0] = party[count - 1];
    party[count - 1] = ace;
    if (fight->mega)
        GiveMegaStone(party, count);
    if (fight->badges == 0)
        DropSuperEffectiveMoves(&party[0], type);
    for (u32 i = 0; i < count; i++) // as for every trainer's Pokémon: without these the AI would Dynamax or Terastallize
    {
        u32 data = BLOCK_AI_DYNAMAX;
        SetMonData(&party[i], MON_DATA_DYNAMAX_LEVEL, &data);
        data = TYPE_MYSTERY;
        SetMonData(&party[i], MON_DATA_TERA_TYPE, &data);
    }
    return count;
}
