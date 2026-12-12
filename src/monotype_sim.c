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
#include "monotype_sim.h"
#include "overworld.h"
#include "pokemon.h"
#include "random.h"
#include "regions.h"
#include "shop_criteria.h"
#include "wild_encounter.h"
#include "constants/battle_ai.h"
#include "constants/battle_partner.h"
#include "constants/opponents.h"

#define POOL_SIZE 160
#define MAX_CANDIDATE_MOVES 200
#define LEGENDARY_BADGES 7  // caught at the Sky Pillar before Juan
#define LEGENDARY_LEVEL 50
#define SURF_BADGES 5

EWRAM_DATA struct MonotypeSim gMonotypeSim = {0};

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
static u32 GetPool(u32 type, u32 badges, u32 starter, u16 *pool)
{
    u32 count = 0;

    AddUnique(pool, &count, POOL_SIZE, gMonotypeStarters[type][starter]); // always slot 0
    AddUnique(pool, &count, POOL_SIZE, gMonotypeEarlyWildMons[type][0]);
    AddUnique(pool, &count, POOL_SIZE, gMonotypeEarlyWildMons[type][1]);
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
        for (u32 i = 0; i < 3; i++)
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
    if (badges >= LEGENDARY_BADGES)
        AddUnique(pool, &count, POOL_SIZE, gMonotypeLegendaries[type]);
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
            else if (evo->method == EVO_ITEM)
                reached = GetEvoItemShopBadges(evo->param) <= badges;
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

// Fills the player's party with a random team this type could have by now: the starter's line first, then
// species from the pool, all at `level` (evolved forms at least at the level they evolve). Returns its size.
// The same arguments always build the same team.
u32 MonotypeSim_BuildParty(u32 type, u32 badges, u32 level, u32 partySize, u32 style, bool32 items, u32 seed)
{
    rng_value_t rng = LocalRandomSeed(seed);
    u16 pool[POOL_SIZE], team[PARTY_SIZE];
    u32 poolCount = GetPool(type, badges, LocalRandom(&rng) % 3, pool);
    u16 temp;
    u32 count = 0;

    ZeroPlayerPartyMons();
    for (u32 i = 0; i < poolCount && count < min(partySize, PARTY_SIZE); i++)
    {
        u32 j = i == 0 ? 0 : i + LocalRandom(&rng) % (poolCount - i); // shuffle as we go; the starter stays first
        u32 monLevel = level, before = count;
        enum Species species;

        SWAP(pool[i], pool[j], temp);
        if (pool[i] == gMonotypeLegendaries[type])
            monLevel = max(level, LEGENDARY_LEVEL);
        if (GetMonotypeWildMinLevel(pool[i]) > monLevel)
            continue; // an evolved form found in the wild above this level
        species = Evolve(pool[i], monLevel, type, badges, &rng);
        AddUnique(team, &count, PARTY_SIZE, species);
        if (count == before)
            continue; // two pool entries evolved into the same species
        CreateMonWithIVs(&gParties[B_TRAINER_PLAYER][before], species, monLevel, LocalRandom32(&rng), OTID_STRUCT_PLAYER_ID, 15);
        GiveMoves(&gParties[B_TRAINER_PLAYER][before], species, monLevel, badges, style, &rng);
        if (items)
            GiveItem(&gParties[B_TRAINER_PLAYER][before], before, type, badges);
    }
    CalculatePlayerPartyCount();
    return count;
}

static u32 PartyHpPercent(struct Pokemon *party)
{
    u32 hp = 0, maxHp = 0;

    for (u32 i = 0; i < PARTY_SIZE; i++)
    {
        if (GetMonData(&party[i], MON_DATA_SPECIES) != SPECIES_NONE)
        {
            hp += GetMonData(&party[i], MON_DATA_HP);
            maxHp += GetMonData(&party[i], MON_DATA_MAX_HP);
        }
    }
    return maxHp != 0 ? hp * 100 / maxHp : 0;
}

// The battle clears the opponent's party before it hands back control. It calls this on several frames,
// so only the first one, with the party still there, counts.
void MonotypeSim_RecordFoeHp(void)
{
    if (gMonotypeSim.state == MONOTYPE_SIM_RUNNING && GetMonData(&gParties[B_TRAINER_OPPONENT_A][0], MON_DATA_SPECIES) != SPECIES_NONE)
        gMonotypeSim.foeHp = PartyHpPercent(gParties[B_TRAINER_OPPONENT_A]);
}

static void CB2_EndSimBattle(void)
{
    gMonotypeSim.outcome = gBattleOutcome;
    gMonotypeSim.turns = min(gBattleResults.battleTurnCounter, 255);
    gMonotypeSim.playerHp = PartyHpPercent(gParties[B_TRAINER_PLAYER]);
    FlagClear(B_FLAG_AI_VS_AI_BATTLE);
    gMonotypeSim.state = MONOTYPE_SIM_DONE;
    SetMainCallback2(CB2_ReturnToField); // never a whiteout: the next request starts from the same spot
    gFieldCallback = FieldCB_ReturnToFieldNoScriptCheckMusic;
}

// Called each frame the player could move. Starts the requested battle; TRUE if it did.
bool32 MonotypeSim_TryStart(void)
{
    struct MonotypeSim *sim = &gMonotypeSim;
    const struct Trainer *trainer = GetTrainerStructFromId(sim->trainerId);
    u32 level = 1;

    if (sim->state != MONOTYPE_SIM_REQUEST)
        return FALSE;
    VarSet(VAR_MONOTYPE, sim->type); // tailored boss teams follow it
    for (u32 i = 0; i < NUM_BADGES; i++)
    {
        if (i < sim->badges)
            FlagSet(FLAG_BADGE01_GET + i);
        else
            FlagClear(FLAG_BADGE01_GET + i);
    }
    for (u32 i = 0; i < trainer->partySize; i++)
        level = max(level, trainer->party[i].lvl);
    level = min(max((s32)level + sim->levelOffset, 2), MAX_LEVEL);
    MonotypeSim_BuildParty(sim->type, sim->badges, level, sim->partySize, sim->style, sim->items, sim->seed);
    memset(sim->party, 0, sizeof(sim->party));
    for (u32 i = 0; i < gPartiesCount[B_TRAINER_PLAYER]; i++)
    {
        sim->party[i].species = GetMonData(&gParties[B_TRAINER_PLAYER][i], MON_DATA_SPECIES);
        sim->party[i].level = GetMonData(&gParties[B_TRAINER_PLAYER][i], MON_DATA_LEVEL);
        sim->party[i].item = GetMonData(&gParties[B_TRAINER_PLAYER][i], MON_DATA_HELD_ITEM);
        for (u32 j = 0; j < MAX_MON_MOVES; j++)
            sim->party[i].moves[j] = GetMonData(&gParties[B_TRAINER_PLAYER][i], MON_DATA_MOVE1 + j);
    }

    gSaveBlock2Ptr->optionsTextSpeed = OPTIONS_TEXT_SPEED_INSTANT; // nobody is watching: fewer frames per battle
    gSaveBlock2Ptr->optionsBattleSceneOff = TRUE;
    FlagSet(B_FLAG_AI_VS_AI_BATTLE);
    gPartnerTrainerId = TRAINER_PARTNER(PARTNER_STEVEN); // AI-vs-AI shows the player's side as a trainer: it needs a name, class and picture
    SeedRng(sim->battleSeed);
    SeedRng2(sim->battleSeed);
    gBattleTypeFlags = BATTLE_TYPE_TRAINER;
    if (GetTrainerBattleType(sim->trainerId) == TRAINER_BATTLE_TYPE_DOUBLES)
        gBattleTypeFlags |= BATTLE_TYPE_DOUBLE;
    TRAINER_BATTLE_PARAM.opponentA = sim->trainerId;
    TRAINER_BATTLE_PARAM.opponentB = 0xFFFF;
    CreateNPCTrainerPartyFromTrainer(gParties[B_TRAINER_OPPONENT_A], trainer);
    CalculateEnemyPartyCount();
    gBattleEnvironment = BattleSetup_GetEnvironmentId();
    BattleSetup_StartTrainerBattle_Debug();
    gMain.savedCallback = CB2_EndSimBattle;
    sim->state = MONOTYPE_SIM_RUNNING;
    return TRUE;
}
