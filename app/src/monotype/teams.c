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
#include "party_menu.h"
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
#define EVOLUTION_STEPS 3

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
// them like any catch, GIFTS_TAKEN right behind the lead, where the team always has room for them. GIFTS_EGG: only
// Mr. Stone's Egg (MonotypeBuildShapedTeam has places of their own for the guardians).
enum { GIFTS_NONE, GIFTS_EGG, GIFTS_POOL, GIFTS_TAKEN };

static u32 GetPool(u32 type, u32 badges, enum Species lead, bool32 legendary, u32 gifts, u16 *pool)
{
    u32 count = 0;
    bool32 starters = lead == gMonotypeStarters[type][0] || lead == gMonotypeStarters[type][1] || lead == gMonotypeStarters[type][2];

    AddUnique(pool, &count, POOL_SIZE, lead); // slot 0 leads the team
    for (u32 stage = 0; stage < MONOTYPE_TRIALS && gifts >= GIFTS_POOL; stage++)
    {
        if (badges >= GetMonotypeTrialBadges(stage) && GetMonotypeTrialInfo(type, stage, 1) != SPECIES_NONE)
            AddUnique(pool, &count, POOL_SIZE, GetMonotypeTrialInfo(type, stage, 1));
    }
    for (u32 i = 0; i < MONOTYPE_EARLY_PICKS; i++)
    {
        if (gMonotypeEarlyWildMons[type][i] != SPECIES_NONE)
            AddUnique(pool, &count, POOL_SIZE, gMonotypeEarlyWildMons[type][i]);
    }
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
    // With all eight Badges the six spots are open, and three of them stand before the League.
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

// How a simulated player's Pokémon grew: the forms it had, and the level at which it became each. `itemUsed`: its
// player gave it the evolution item it needs; `otherMet`: it met a condition that is not a level (friendship, a move).
struct Growth
{
    u16 forms[EVOLUTION_STEPS + 1];
    u8 levels[EVOLUTION_STEPS + 1];
    u8 count;
    bool8 itemUsed;
    bool8 otherMet;
};

// The form a player would have at this level: level evolutions, and item evolutions once shops sell the item.
// Never evolves out of the type. A branch (Eevee) picks one at random.
// shortcut: evolutions with a condition but no level (friendship, a known move) are assumed done by Lv 20,
// and evolution items no shop sells count as owned; refine if a type's win rates hang on one of them.
// `growth`: for the simulated player, whose Pokémon evolve that way only as often as real players' did, at any level.
static enum Species Evolve(enum Species species, u32 level, u32 type, u32 badges, rng_value_t *rng, struct Growth *growth)
{
    for (u32 stage = 0; stage < EVOLUTION_STEPS; stage++)
    {
        const struct Evolution *evolutions = GetSpeciesEvolutions(species);
        u16 targets[16];
        u32 count = 0, evolvedAt = 0;

        for (u32 i = 0; evolutions != NULL && evolutions[i].method != EVOLUTIONS_END; i++)
        {
            const struct Evolution *evo = &evolutions[i];
            bool32 reached;

            if (evo->method == EVO_LEVEL || evo->method == EVO_LEVEL_BATTLE_ONLY)
                reached = growth != NULL && evo->param == 0 ? growth->otherMet : (evo->param != 0 ? evo->param : 20) <= level;
            else if (evo->method == EVO_ITEM) // not before Lv 10: there is no shop to buy the item in before Rustboro
                reached = (growth != NULL ? growth->itemUsed : level >= 10) && GetEvoItemShopBadges(evo->param) <= badges;
            else
                reached = FALSE;
            if (reached && HasType(evo->targetSpecies, type) && !IsRegionLocked(evo))
            {
                AddUnique(targets, &count, ARRAY_COUNT(targets), evo->targetSpecies);
                evolvedAt = evo->method == EVO_ITEM ? level : evo->param != 0 ? evo->param : min(level, 20);
            }
        }
        if (count == 0)
            break;
        species = targets[LocalRandom(rng) % count];
        if (growth != NULL)
        {
            growth->forms[growth->count] = species;
            growth->levels[growth->count] = max(evolvedAt, growth->levels[growth->count - 1]);
            growth->count++;
        }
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

// The mentor's advised TM, as a player who took it would teach it: in a free slot, else in place of the weakest move
// by ScoreMove (a status move counts as nothing), so the best attacks stay. It goes to the first slot: the Gym TM
// that a player gets after a loss takes the last one (MonotypeSim_TeachGymTm).
static void TeachAdvisedTm(struct Pokemon *mon, enum Species species, enum Move move)
{
    u32 slot = 0, weakest = UINT32_MAX;
    enum Move first;

    for (u32 i = 0; i < MAX_MON_MOVES; i++)
    {
        enum Move known = GetMonData(mon, MON_DATA_MOVE1 + i);
        u32 score = known == MOVE_NONE ? 0 : ScoreMove(known, species);

        if (known == move || known == MOVE_NONE)
        {
            slot = i;
            break;
        }
        if (score <= weakest)
            slot = i, weakest = score;
    }
    first = GetMonData(mon, MON_DATA_MOVE1);
    SetMonMoveSlot(mon, first, slot);
    SetMonMoveSlot(mon, move, 0);
}

// Is `into` what `from` can evolve into, in one or more steps (or `from` itself)?
static bool32 CanGrowInto(enum Species from, enum Species into, u32 depth)
{
    const struct Evolution *evolutions = GetSpeciesEvolutions(from);

    if (from == into)
        return TRUE;
    for (u32 i = 0; depth < 3 && evolutions != NULL && evolutions[i].method != EVOLUTIONS_END; i++)
    {
        if (CanGrowInto(evolutions[i].targetSpecies, into, depth + 1))
            return TRUE;
    }
    return FALSE;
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
    const struct MonotypeGymAdvice *advice; // not NULL: the mentor's Pokémon for the next Gym are on the team, with their TMs
};

// Adds Pokémon the type could have caught with `poolBadges` badges, at `poolLevel`, until the party holds
// `partySize`. Each is built as it would be now (team->level and team->badges), and what it evolves into hangs
// only on the seed and the species: a rival's early catches are the same Pokémon, grown up, in every later fight.
static u32 AddMons(const struct Team *team, u32 count, u32 poolBadges, u32 poolLevel, u32 partySize)
{
    rng_value_t rng = LocalRandomSeed(team->seed + poolBadges);
    u16 pool[POOL_SIZE], temp;
    u32 poolCount = GetPool(team->type, poolBadges, team->lead, team->legendary, team->gifts, pool);
    u32 taken = 0; // the advised Pokémon and the guardians right behind the lead keep their places
    u32 advised = 0;
    enum Species guardians[MONOTYPE_TRIALS] = {SPECIES_NONE, SPECIES_NONE, SPECIES_NONE};

    for (u32 stage = 0; stage < MONOTYPE_TRIALS && team->gifts != GIFTS_NONE; stage++)
    {
        if (poolBadges >= GetMonotypeTrialBadges(stage))
            guardians[stage] = GetMonotypeTrialInfo(team->type, stage, 1);
    }
    // The advised Pokémon move in right behind the lead (a starter among them is the lead already).
    for (u32 i = 0; team->advice != NULL && i < MONOTYPE_ADVICE_PICKS && team->advice[i].species != SPECIES_NONE; i++)
    {
        u32 at = 1;

        if (team->advice[i].species == team->lead)
            continue;
        AddUnique(pool, &poolCount, POOL_SIZE, team->advice[i].species);
        while (at < poolCount && pool[at] != team->advice[i].species)
            at++;
        if (at == poolCount)
            continue; // no room in the pool (it is far from full)
        for (; at > 1 + advised; at--)
            SWAP(pool[at], pool[at - 1], temp); // the others keep their order
        advised++;
    }
    while (team->gifts == GIFTS_TAKEN && taken < MONOTYPE_TRIALS && 1 + advised + taken < poolCount
        && (pool[1 + advised + taken] == guardians[0] || pool[1 + advised + taken] == guardians[1] || pool[1 + advised + taken] == guardians[2]))
        taken++;
    taken += advised;
    // The League: whoever gets that far has trial guardians and legendaries, and brings some.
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
        if (GetMonotypeWildMinLevel(pool[i]) > poolLevel && pool[i] != guardians[0] && pool[i] != guardians[1] && pool[i] != guardians[2]
            && !(i != 0 && i <= advised))
            continue; // an evolved form found in the wild above this level (a guardian or an advised one is caught as it is)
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
        species = Evolve(pool[i], monLevel, team->type, team->badges, &monRng, NULL);
        for (u32 k = 0; k < count; k++)
        {
            if (GetMonData(&team->party[k], MON_DATA_SPECIES) == species)
                onTeam = TRUE; // two pool entries evolved into the same species
        }
        // no double of an advised one: the grass also has its evolved forms, and a lower level leaves it unevolved
        for (u32 k = 0; i > advised && team->advice != NULL && k < MONOTYPE_ADVICE_PICKS && team->advice[k].species != SPECIES_NONE; k++)
        {
            if (CanGrowInto(team->advice[k].species, species, 0) || CanGrowInto(species, team->advice[k].species, 0))
                onTeam = TRUE;
        }
        if (onTeam)
            continue;
        CreateMonWithIVs(&team->party[count], species, monLevel, LocalRandom32(&monRng), OTID_STRUCT_PLAYER_ID, 15);
        GiveMonInitialMoveset(&team->party[count]); // CreateMon gives no moves, and GiveMoves may keep these
        GiveMoves(&team->party[count], species, monLevel, team->badges, team->style, &monRng);
        for (u32 k = 0; team->advice != NULL && k < MONOTYPE_ADVICE_PICKS && team->advice[k].species != SPECIES_NONE; k++)
        {
            if (team->advice[k].species == pool[i]) // the pre-evolution could learn it, so the form it is now keeps it
                TeachAdvisedTm(&team->party[count], species, GetItemTMHMMoveId(team->advice[k].tm));
        }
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
    return MonotypeBuildPlayerTeam(party, type, badges, level, partySize, style, items, seed, FALSE, 0, NULL);
}

// The same, for the simulator. Half the teams (by the seed) took the trial guardians, the rest may have caught one.
// `carry`: the shape the agent playthroughs showed, one Pokémon 5 levels over `level` and the rest at two thirds of it.
// `sure`: this many trial guardians and legendaries are on the team whatever the seed (see AddMons).
// `advice`: what the mentor advises for the next Gym (NULL: not taken). Those Pokémon are on the team, in the form
// this level gives, with their TMs; an advised starter is the one the player picked. The rest is sampled as always.
u32 MonotypeBuildPlayerTeam(struct Pokemon *party, u32 type, u32 badges, u32 level, u32 partySize, u32 style, bool32 items, u32 seed, bool32 carry, u32 sure,
                            const struct MonotypeGymAdvice *advice)
{
    struct Team team = {.party = party, .seed = seed, .type = type, .badges = badges, .level = level, .style = style,
                        .items = items, .legendary = TRUE, .lead = PickStarter(type, seed), .sure = sure, .advice = advice,
                        .gifts = (seed >> 8) & 1 ? GIFTS_TAKEN : GIFTS_POOL};

    for (u32 i = 0; advice != NULL && i < MONOTYPE_ADVICE_PICKS && advice[i].species != SPECIES_NONE; i++)
    {
        if (advice[i].map == 0) // a starter: the mentor's advice is followed, so that one was picked
            team.lead = advice[i].species;
    }
    if (carry)
    {
        team.aceLevels = min(5, MAX_LEVEL - level);
        team.restLevel = max(2, level * 2 / 3);
    }
    ZeroPartyMons(party);
    return AddMons(&team, 0, badges, level, partySize);
}

// --- The simulated player as real players were (BAL-024). The places of its team (who, how strong, holding what, how
// many TMs) come from one real game's (agents/sim/real_teams.py); which Pokémon of the type fill them hangs on the seed. ---

// Never kept for their power: they work only now and then, or cost the Pokémon the fight. The list, and the two
// numbers below, are the players' tool's (RISKY and move_value in agents/mcp/play/pokemon.py, learn in battles.py):
// it picked their moves, and this rule gives 83 to 98 of 100 moves that the real Pokémon had learned by level.
static const u16 sRiskyMoves[] =
{
    MOVE_EXPLOSION, MOVE_SELF_DESTRUCT, MOVE_MISTY_EXPLOSION, MOVE_MEMENTO, MOVE_FINAL_GAMBIT, MOVE_FOCUS_PUNCH,
    MOVE_DREAM_EATER, MOVE_LAST_RESORT, MOVE_BELCH, MOVE_SNORE, MOVE_FAKE_OUT, MOVE_FIRST_IMPRESSION, MOVE_COUNTER,
    MOVE_MIRROR_COAT, MOVE_METAL_BURST, MOVE_BIDE, MOVE_SPIT_UP, MOVE_NATURAL_GIFT,
};
#define MOVE_WORTH(points) ((points) * 200) // power x accuracy (of 100) x 2, x 3 for the Pokémon's own type
#define STATUS_MOVE_WORTH MOVE_WORTH(12)
#define BETTER_BY MOVE_WORTH(5)

static u32 MoveWorth(enum Move move, enum Species species)
{
    u32 power = GetMovePower(move) > 1 ? GetMovePower(move) : 50; // 1: decided in the battle
    u32 accuracy = GetMoveAccuracy(move) != 0 ? GetMoveAccuracy(move) : 100;

    if (GetMoveCategory(move) == DAMAGE_CATEGORY_STATUS)
        return STATUS_MOVE_WORTH;
    for (u32 i = 0; i < ARRAY_COUNT(sRiskyMoves); i++)
    {
        if (sRiskyMoves[i] == move)
            power = 5;
    }
    return power * accuracy * (HasType(species, GetMoveType(move)) ? 3 : 2);
}

// The slot a new move would take: a free one, else the weakest move's if the new one is clearly better. MAX_MON_MOVES: none.
static u32 GetSlotForMove(const u16 *moves, enum Move move, enum Species species)
{
    u32 slot = 0, weakest = UINT32_MAX;

    for (u32 i = 0; i < MAX_MON_MOVES; i++)
    {
        if (moves[i] == move)
            return MAX_MON_MOVES;
        if (moves[i] == MOVE_NONE)
            return i;
        if (MoveWorth(moves[i], species) < weakest)
            slot = i, weakest = MoveWorth(moves[i], species);
    }
    return MoveWorth(move, species) > weakest + BETTER_BY ? slot : MAX_MON_MOVES;
}

static void OfferMove(u16 *moves, enum Move move, enum Species species)
{
    u32 slot = GetSlotForMove(moves, move, species);

    if (slot != MAX_MON_MOVES)
        moves[slot] = move;
}

// The moves a Pokémon has kept while it grew up, each offered at its level, then `tms` attacks from the TMs on sale
// that this player would have taught it. `badges`: whose TMs are on sale.
static void LearnMoves(struct Pokemon *mon, const struct Growth *growth, u32 level, u32 badges, u32 tms, rng_value_t *rng)
{
    u16 moves[MAX_MON_MOVES] = {MOVE_NONE, MOVE_NONE, MOVE_NONE, MOVE_NONE};
    enum Species species = growth->forms[growth->count - 1];

    for (u32 form = 0; form < growth->count; form++)
    {
        const struct LevelUpMove *learnset = GetSpeciesLevelUpLearnset(growth->forms[form]);
        u32 until = form + 1 < growth->count ? growth->levels[form + 1] : level + 1; // it evolves before it learns that level's

        for (u32 i = 0; learnset[i].move != LEVEL_UP_MOVE_END; i++)
        {
            // level 0: the move it learns by evolving
            if (learnset[i].level == 0 ? form != 0 : learnset[i].level >= growth->levels[form] && learnset[i].level < until)
                OfferMove(moves, learnset[i].move, growth->forms[form]);
        }
    }
    for (u32 n = 0; n < tms; n++)
    {
        enum Move move = MOVE_NONE;
        u32 count = 0;

        for (u32 i = 1; i <= gTMsForSaleByBadges[badges]; i++)
        {
            enum Move tm = GetTMHMMoveId(i);

            if (GetMoveCategory(tm) != DAMAGE_CATEGORY_STATUS && CanLearnTeachableMove(species, tm)
                && GetSlotForMove(moves, tm, species) != MAX_MON_MOVES && LocalRandom(rng) % ++count == 0)
                move = tm; // each as likely as the others
        }
        if (move != MOVE_NONE)
            OfferMove(moves, move, species);
    }
    for (u32 i = 0; i < MAX_MON_MOVES; i++)
        SetMonMoveSlot(mon, moves[i], i);
}

static void BuildPlayerMon(struct Pokemon *mon, enum Species caught, u32 level, const struct MonotypeSim *sim,
                           const struct MonotypeSimSlot *slot, const struct MonotypeGymAdvice *advised)
{
    // The same species is the same Pokémon whatever place it has.
    rng_value_t rng = LocalRandomSeed(sim->seed + caught * 256);
    struct Growth growth = {.forms = {caught}, .levels = {1}, .count = 1, .itemUsed = LocalRandom(&rng) % 100 < sim->itemPercent,
                            .otherMet = LocalRandom(&rng) % 100 < sim->otherPercent};
    enum Species species = Evolve(caught, level, sim->type, sim->badges, &rng, &growth);
    u32 item = slot->item == MONOTYPE_SIM_TYPE_ITEM ? sTypeItems[sim->type]
             : slot->item == MONOTYPE_SIM_MEGA_STONE ? GetMonotypeTrialInfo(sim->type, 1, 2) : slot->item;
    // A guardian joins with perfect IVs, a legendary with three of six; a catch's are average.
    u32 ivs = slot->kind >= MONOTYPE_SIM_SLOT_GUARDIAN ? MAX_PER_STAT_IVS : slot->kind == MONOTYPE_SIM_SLOT_LEGENDARY ? 23 : 15;

    CreateMonWithIVs(mon, species, level, LocalRandom32(&rng), OTID_STRUCT_PLAYER_ID, ivs);
    LearnMoves(mon, &growth, level, min(max(sim->badges + sim->levers.tmBadges, 0), NUM_BADGES), min(max(slot->tms + sim->levers.tmMoves, 0), MAX_MON_MOVES), &rng);
    if (advised != NULL) // the pre-evolution could learn it, so the form it is now keeps it
        TeachAdvisedTm(mon, species, GetItemTMHMMoveId(advised->tm));
    SetMonData(mon, MON_DATA_HELD_ITEM, &item);
    MonotypeSim_FinishMon(mon, slot);
}

static enum Species PickLegendary(u32 type, const u16 *team, u32 count, rng_value_t *rng)
{
    u16 left[MONOTYPE_SPOTS + 1];
    u32 found = 0;

    for (u32 i = 0; i <= MONOTYPE_SPOTS; i++)
    {
        enum Species species = i == MONOTYPE_SPOTS ? gMonotypeLegendaries[type] : GetMonotypeSpotLegendary(type, i);
        bool32 taken = FALSE;

        for (u32 k = 0; k < count; k++)
            taken |= team[k] == species;
        if (!taken)
            left[found++] = species;
    }
    return left[LocalRandom(rng) % found];
}

// Is this one of the mentor's Pokémon for the next Gym, or of their line?
static bool32 IsAdvised(const struct MonotypeGymAdvice *advice, enum Species species)
{
    for (u32 i = 0; advice != NULL && i < MONOTYPE_ADVICE_PICKS && advice[i].species != SPECIES_NONE; i++)
    {
        if (CanGrowInto(advice[i].species, species, 0) || CanGrowInto(species, advice[i].species, 0))
            return TRUE;
    }
    return FALSE;
}

// How much of the mentor's advice this team holds: Pokémon of the lines he named, and moves of the TMs he named.
void MonotypeCountAdvice(struct Pokemon *party, const struct MonotypeGymAdvice *advice, u8 *mons, u8 *tms)
{
    *mons = *tms = 0;
    for (u32 i = 0; i < PARTY_SIZE && advice != NULL; i++)
    {
        enum Species species = GetMonData(&party[i], MON_DATA_SPECIES);

        if (species == SPECIES_NONE)
            continue;
        *mons += IsAdvised(advice, species);
        for (u32 j = 0; j < MAX_MON_MOVES; j++)
        {
            enum Move move = GetMonData(&party[i], MON_DATA_MOVE1 + j);

            for (u32 k = 0; k < MONOTYPE_ADVICE_PICKS && advice[k].species != SPECIES_NONE; k++)
            {
                if (move == GetItemTMHMMoveId(advice[k].tm))
                {
                    (*tms)++;
                    break; // two Pokémon can be advised the same TM
                }
            }
        }
    }
}

// Each advised TM goes to one of the player's own Pokémon: the strongest that can learn it and has none of them yet
// (one that knows the move already keeps it). Nobody, if nobody can.
static void TeachAdviceToOwn(struct Pokemon *party, u32 count, const struct MonotypeGymAdvice *advice, u32 most)
{
    u32 taught = 0;

    for (u32 i = 0; advice != NULL && i < min(most, MONOTYPE_ADVICE_PICKS) && advice[i].species != SPECIES_NONE; i++)
    {
        enum Move move = GetItemTMHMMoveId(advice[i].tm);
        u32 best = PARTY_SIZE;

        for (u32 k = 0; k < count; k++)
        {
            if ((taught & (1 << k)) || GetMonData(&party[k], MON_DATA_HP) == 0
             || !CanLearnTeachableMove(GetMonData(&party[k], MON_DATA_SPECIES), move))
                continue;
            if (best == PARTY_SIZE || GetMonData(&party[k], MON_DATA_LEVEL) > GetMonData(&party[best], MON_DATA_LEVEL))
                best = k;
        }
        if (best == PARTY_SIZE)
            continue;
        taught |= 1 << best;
        if (!MonKnowsMove(&party[best], move))
            TeachAdvisedTm(&party[best], GetMonData(&party[best], MON_DATA_SPECIES), move);
    }
}

// Moves the places of a team so that the median level of those that can fight is `target`: returns the level the slots'
// own distances count from. The spread stays as it was, but for one level: where the two in the middle of an even team
// are an odd number of levels apart no whole level is their median, and the lower of them comes one level up.
static s32 PlaceSlots(struct MonotypeSimSlot *slots, u32 size, s32 target)
{
    s32 levels[PARTY_SIZE], twice;
    u32 count = 0;

    for (u32 i = 0; i < size; i++)
    {
        if (slots[i].hp != 0)
            levels[count++] = slots[i].level;
    }
    if (count == 0)
        return target;
    twice = MonotypeSim_TwiceMedian(levels, count);
    for (u32 i = 0; i < size && twice % 2 != 0; i++)
    {
        if (slots[i].hp != 0 && slots[i].level == levels[(count - 1) / 2])
            slots[i].level++, twice++;
    }
    return target - twice / 2;
}

// The switch `catchBadges`: `pool` (shuffled, the starter in front) becomes what the type can have with other Badges. It
// keeps its order, so that a place changes hands only for a Pokémon that is new or gone: with more Badges each newcomer
// comes in at any place, by dice of its own (as likely everywhere as in a shuffle of them all). Returns its size.
static u32 ChangePool(const struct MonotypeSim *sim, enum Species starter, u16 *pool, u32 poolCount)
{
    rng_value_t rng = LocalRandomSeed(sim->seed + 0x10000 + sim->badges);
    s32 badges = min(max(sim->badges + sim->levers.catchBadges, 0), NUM_BADGES);
    u16 other[POOL_SIZE];
    u32 otherCount = GetPool(sim->type, badges, starter, FALSE, GIFTS_EGG, other), count = 1;

    for (u32 i = 1; i < poolCount; i++)
    {
        u32 k = 1;

        while (k < otherCount && other[k] != pool[i])
            k++;
        if (k == otherCount)
            continue; // not to be had yet
        other[k] = SPECIES_NONE;
        pool[count++] = pool[i];
    }
    for (u32 k = 1; k < otherCount; k++)
    {
        u32 at;

        if (other[k] == SPECIES_NONE)
            continue;
        at = 1 + LocalRandom(&rng) % count;
        for (u32 i = count++; i > at; i--)
            pool[i] = pool[i - 1];
        pool[at] = other[k];
    }
    return count;
}

// Fills a party with a team this player could have: a Pokémon for each of sim->slots, at `level` and the slot's own
// distance from it. Returns its size. The same request always builds the same team.
// `advice`: what the mentor advises for the next Gym (NULL: he has said nothing). By sim->mentor:
//   MONOTYPE_SIM_ADVISED    all his Pokémon are on the team, in the form this level gives, with their TMs, and an advised
//                           starter is the one picked. They take other catches' places; a team too small for them grows.
//   MONOTYPE_SIM_AS_PLAYED  as many of them as the real team had (the slots' `advised`), without the TMs.
//   MONOTYPE_SIM_ADVICE_*   a part of the advice: see monotype_sim.h.
//   none of these           none of them, unless the type has nothing else to catch.
// sim->controlled: `level` is the median level the team is to have, instead of the one the slots count from.
// sim->levers: what if the mentor named fewer Pokémon or no TM, or other Pokémon and TMs could be had (all 0: as it is).
u32 MonotypeBuildShapedTeam(struct Pokemon *party, const struct MonotypeSim *sim, u32 level, const struct MonotypeGymAdvice *advice)
{
    rng_value_t rng = LocalRandomSeed(sim->seed + sim->badges);
    enum Species starter, advisedStarter = SPECIES_NONE;
    struct MonotypeSimSlot slots[PARTY_SIZE];
    const struct MonotypeGymAdvice *taught[PARTY_SIZE] = {NULL};
    u16 pool[POOL_SIZE], team[PARTY_SIZE] = {SPECIES_NONE}, own[PARTY_SIZE] = {SPECIES_NONE}, temp; // team: as they were caught
    u32 poolCount, size = 0, count = 0, next = 1, pass = 0, pick = LocalRandom(&rng) % 3;
    u32 only = MONOTYPE_ADVICE_PICKS, advised = 0; // only: the one advised Pokémon of MONOTYPE_SIM_ADVICE_ONE
    bool32 one = sim->mentor & MONOTYPE_SIM_ADVICE_ONE, played = sim->mentor & MONOTYPE_SIM_AS_PLAYED;
    bool32 full = sim->mentor & (MONOTYPE_SIM_ADVISED | MONOTYPE_SIM_ADVICE_MONS), wanted = full;
    u32 most = sim->levers.advisedMost != 0 ? sim->levers.advisedMost : MONOTYPE_ADVICE_PICKS;
    s32 from = level;

    for (u32 i = 0; i < PARTY_SIZE; i++)
    {
        if (sim->slots[i].kind != MONOTYPE_SIM_SLOT_NONE)
            slots[size++] = sim->slots[i];
    }
    for (u32 i = 0; advice != NULL && i < MONOTYPE_ADVICE_PICKS && advice[i].species != SPECIES_NONE; i++)
    {
        if (advice[i].map == 0 && (i < most || one)) // (`one` is one of them all, whatever the switch: he names that one)
            advisedStarter = advice[i].species;
        advised++;
    }
    if (one && advised != 0)
    {
        only = (sim->seed >> 8) % advised; // (not a draw of rng: the rest of the team is the same as without advice)
        wanted = advice[only].map == 0;
        full = TRUE;
    }
    // The advised ones the real team had: its starter if the mentor names one of this type's, else another catch.
    for (u32 i = 0; played && i < size; i++)
    {
        if (slots[i].kind != MONOTYPE_SIM_SLOT_STARTER || !slots[i].advised)
            continue;
        wanted = advisedStarter != SPECIES_NONE;
        for (u32 k = 0; k < size && !wanted; k++)
        {
            if (slots[k].kind == MONOTYPE_SIM_SLOT_CATCH && !slots[k].advised)
            {
                slots[k].advised = TRUE;
                break;
            }
        }
    }
    starter = gMonotypeStarters[sim->type][pick];
    if (wanted && advisedStarter != SPECIES_NONE)
        starter = advisedStarter;
    for (u32 i = 1; !wanted && i < 3 && IsAdvised(advice, starter); i++)
        starter = gMonotypeStarters[sim->type][(pick + i) % 3];

    for (u32 i = 0; (full || played) && advice != NULL && size != 0 && i < MONOTYPE_ADVICE_PICKS && advice[i].species != SPECIES_NONE; i++)
    {
        u32 at = PARTY_SIZE;

        if (only != MONOTYPE_ADVICE_PICKS ? i != only : i >= most)
            continue;
        for (u32 k = 0; k < size; k++) // the starter's own place, else the first catch's
        {
            u32 kind = advice[i].species == starter ? MONOTYPE_SIM_SLOT_STARTER : MONOTYPE_SIM_SLOT_CATCH;

            if (at == PARTY_SIZE && team[k] == SPECIES_NONE && slots[k].kind == kind && (full || slots[k].advised))
                at = k;
        }
        for (u32 k = 0; full && k < size && at == PARTY_SIZE; k++)
        {
            if (team[k] == SPECIES_NONE && slots[k].kind != MONOTYPE_SIM_SLOT_STARTER)
                at = k;
        }
        if (full && at == PARTY_SIZE && size < PARTY_SIZE)
        {
            slots[size] = slots[size - 1];
            slots[size].kind = MONOTYPE_SIM_SLOT_CATCH;
            at = size++;
        }
        if (at != PARTY_SIZE)
        {
            taught[at] = sim->mentor & (MONOTYPE_SIM_ADVISED | MONOTYPE_SIM_ADVICE_ONE) && !sim->levers.noAdvisedTm ? &advice[i] : NULL;
            team[at] = advice[i].species;
        }
    }

    poolCount = GetPool(sim->type, sim->badges, starter, FALSE, GIFTS_EGG, pool);
    for (u32 i = 1; i < poolCount; i++) // the starter stays in front
    {
        u32 j = i + LocalRandom(&rng) % (poolCount - i);

        SWAP(pool[i], pool[j], temp);
    }
    if (sim->levers.catchBadges != 0)
        poolCount = ChangePool(sim, starter, pool, poolCount);
    if (sim->controlled)
        from = PlaceSlots(slots, size, level);
    ZeroPartyMons(party);
    for (u32 i = 0; i < size; i++)
    {
        s32 lowest = sim->controlled && slots[i].kind == MONOTYPE_SIM_SLOT_STARTER ? MONOTYPE_SIM_STARTER_LEVEL : 2;
        u32 monLevel = min(max(from + slots[i].level, lowest), MAX_LEVEL);

        if (team[i] == SPECIES_NONE)
        {
            if (slots[i].kind == MONOTYPE_SIM_SLOT_STARTER)
                team[i] = starter;
            else if (slots[i].kind == MONOTYPE_SIM_SLOT_LEGENDARY)
                team[i] = PickLegendary(sim->type, team, size, &rng);
            else if (slots[i].kind >= MONOTYPE_SIM_SLOT_GUARDIAN)
                team[i] = GetMonotypeTrialInfo(sim->type, slots[i].kind - MONOTYPE_SIM_SLOT_GUARDIAN, 1);
        }
        // A controlled team draws for an advised Pokémon's place too, so that the other places hold who they hold without him.
        for (u32 tried = 0; (team[i] == SPECIES_NONE || (sim->controlled && slots[i].kind == MONOTYPE_SIM_SLOT_CATCH)) && own[i] == SPECIES_NONE
             && poolCount > 1 && tried < 3 * poolCount; tried++)
        {
            bool32 skip;

            if (next == poolCount) // nothing else left: the mentor's after all, then a second one of a kind, as real players had
            {
                next = 1;
                pass++;
            }
            skip = pass == 0 && IsAdvised(advice, pool[next]);
            // Two of one line are one Pokémon at two ages: the grass has its evolved forms too.
            for (u32 k = 0; k < size && pass < 2; k++)
                skip |= team[k] != SPECIES_NONE && (CanGrowInto(team[k], pool[next], 0) || CanGrowInto(pool[next], team[k], 0));
            for (u32 k = 0; k < i && pass < 2; k++)
                skip |= own[k] != SPECIES_NONE && (CanGrowInto(own[k], pool[next], 0) || CanGrowInto(pool[next], own[k], 0));
            if (!skip && GetMonotypeWildMinLevel(pool[next]) <= monLevel)
                own[i] = pool[next];
            next++;
        }
        if (team[i] == SPECIES_NONE)
            team[i] = own[i];
        if (team[i] != SPECIES_NONE)
            BuildPlayerMon(&party[count++], team[i], monLevel, sim, &slots[i], taught[i]);
    }
    if ((sim->mentor & MONOTYPE_SIM_ADVICE_TMS) && !sim->levers.noAdvisedTm)
        TeachAdviceToOwn(party, count, advice, most);
    return count;
}

#include "data/rivals.h"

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
        if (GetMoveCategory(move) != DAMAGE_CATEGORY_STATUS && GetTypeModifier(MonotypeShownMoveType(mon, move), type) > UQ_4_12(1.0))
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

// Takes the lowest Pokémon out of a finished team of two or more (of two alike the later one), never the ace, which is
// the last of the highest, and never the one that holds the Mega Stone (the owner, Dec 29: the rival comes to his
// last fight with one fewer and keeps his Mega). Returns the new size.
u32 MonotypeDropLowestMon(struct Pokemon *party, u32 count)
{
    u32 ace = 0, lowest = PARTY_SIZE;

    for (u32 i = 1; i < count; i++)
    {
        if (GetMonData(&party[i], MON_DATA_LEVEL) >= GetMonData(&party[ace], MON_DATA_LEVEL))
            ace = i;
    }
    for (u32 i = 0; i < count; i++)
    {
        if (i != ace && GetItemHoldEffect(GetMonData(&party[i], MON_DATA_HELD_ITEM)) != HOLD_EFFECT_MEGA_STONE
         && (lowest == PARTY_SIZE || GetMonData(&party[i], MON_DATA_LEVEL) <= GetMonData(&party[lowest], MON_DATA_LEVEL)))
            lowest = i;
    }
    if (lowest == PARTY_SIZE) // nobody may go
        return count;
    for (count--; lowest < count; lowest++)
        party[lowest] = party[lowest + 1];
    ZeroMonData(&party[count]);
    return count;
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
    const struct MonotypeSimLevers *levers = MonotypeSim_GetLevers(); // the simulator's what-ifs: none in the game

    if (levers->bossNoRelief)
        shift = max(shift, 0);
    struct Team team = {.party = party, .seed = seed, .type = wally ? type : sRivalTypes[type], .badges = fight->badges,
                        .level = max(fight->level + shift, 2),
                        // The fights before the second badge are lessons: no TM moves and no held items.
                        .style = fight->badges >= 2 ? MONOTYPE_SIM_STYLE_MIXED : MONOTYPE_SIM_STYLE_LEVEL_UP,
                        .items = fight->badges >= 2,
                        .lead = wally ? GetMonotypeWallyMon() : PickStarter(sRivalTypes[type], seed), .aceLevels = fight->badges == 0 ? 0 : 2};

    s32 spread = fight->spread + levers->bossSpread;

    if (spread != 0)
        team.restLevel = max(min(team.level + spread, team.level + team.aceLevels), 2);
    ZeroPartyMons(party);
    for (const struct TeamStage *stage = wally ? sWallyStages : sRivalStages; stage <= fight; stage++)
        count = AddMons(&team, count, stage->badges, stage->level, stage->size);
    ace = party[0]; // comes out last
    party[0] = party[count - 1];
    party[count - 1] = ace;
    if (fight->mega)
        GiveMegaStone(party, count);
    if (fight->badges == 0 && !levers->bossNoRelief)
        DropSuperEffectiveMoves(&party[0], type);
    for (u32 i = 0; i < count; i++) // as for every trainer's Pokémon: without these the AI would Dynamax or Terastallize
    {
        u32 data = BLOCK_AI_DYNAMAX;
        SetMonData(&party[i], MON_DATA_DYNAMAX_LEVEL, &data);
        data = TYPE_MYSTERY;
        SetMonData(&party[i], MON_DATA_TERA_TYPE, &data);
    }
    for (u32 n = 0; n < fight->fewer && count > 1; n++) // last: the earlier fights' picks are all made as before
        count = MonotypeDropLowestMon(party, count);
    return count;
}
