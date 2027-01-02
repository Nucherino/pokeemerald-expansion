#include "global.h"
#include "battle.h"
#include "battle_main.h"
#include "battle_setup.h"
#include "constants/opponents.h"
#include "event_data.h"
#include "malloc.h"
#include "monotype.h"
#include "move.h"
#include "pokemon.h"
#include "rtc.h"
#include "script_menu.h"
#include "script_pokemon_util.h"
#include "string_util.h"
#include "constants/event_objects.h"
#include "constants/flags.h"
#include "constants/items.h"
#include "constants/map_groups.h"

// The legendary questline: three trials at places that fit the player's type, opened by the badges of
// WATTSON, NORMAN and TATE AND LIZA (3, 5 and 7).
// At each a guardian Pokémon of the type waits, boosted like a totem (data/scripts/monotype_trials.inc). Beaten
// or caught, it joins the player and leaves a relic: the type's Plate, then its own Mega Stone with the Mega
// Ring, then the Poké Flute (it wakes what sleeps on the Sky Pillar). VAR_MONOTYPE_TRIALS counts the trials done; the Sky Pillar needs all three.

struct Trial
{
    u16 map;     // MAP_*: where the guardian waits
    u16 species; // the second guardian is a species with a Mega, and guards its own stone. None may be immune to
                 // attacks of the type by its typing or an ability (Houndoom's Flash Fire stalled a Fire run),
                 // nor of a family the run is given elsewhere: starters, Egg, legendaries
    u16 relic;
};

// Whose Gym each comes after: as many Badges as the road asks for up to there, whichever they are.
static const u8 sTrialLeaders[MONOTYPE_TRIALS] = {MONOTYPE_MEMORY_WATTSON, MONOTYPE_MEMORY_NORMAN, MONOTYPE_MEMORY_TATE_AND_LIZA};
// The least level of each guardian. It meets the player at the party's average level (it joins the party, so
// no high fixed level) and has perfect IVs.
static const u8 sTrialLevels[MONOTYPE_TRIALS] = {25, 36, 46};

#define TRIALS(map1, mon1, plate, map2, mon2, stone, map3, mon3) \
    {{MAP_##map1, SPECIES_##mon1, ITEM_##plate}, {MAP_##map2, SPECIES_##mon2, ITEM_##stone}, {MAP_##map3, SPECIES_##mon3, ITEM_POKE_FLUTE}}
static const struct Trial sTrials[NUMBER_OF_MON_TYPES][MONOTYPE_TRIALS] =
{
    [TYPE_NORMAL]   = TRIALS(ROUTE117, FURFROU, SILK_SCARF, ROUTE120, KANGASKHAN, KANGASKHANITE, MOSSDEEP_CITY, FARIGIRAF),
    [TYPE_FIGHTING] = TRIALS(GRANITE_CAVE_1F, HAWLUCHA, FIST_PLATE, ROUTE111, EMBOAR, EMBOARITE, MAGMA_HIDEOUT_1F, KOMMO_O),
    [TYPE_FLYING]   = TRIALS(MT_CHIMNEY, SKARMORY, SKY_PLATE, ROUTE119, PIDGEOT, PIDGEOTITE, PACIFIDLOG_TOWN, TOGEKISS),
    [TYPE_POISON]   = TRIALS(PETALBURG_WOODS, TOXICROAK, TOXIC_PLATE, ABANDONED_SHIP_DECK, GENGAR, GENGARITE, SEAFLOOR_CAVERN_ENTRANCE, DRAGALGE),
    [TYPE_GROUND]   = TRIALS(RUSTURF_TUNNEL, MUDSDALE, EARTH_PLATE, ROUTE111, STEELIX, STEELIXITE, MAGMA_HIDEOUT_1F, GARCHOMP),
    [TYPE_ROCK]     = TRIALS(GRANITE_CAVE_1F, STONJOURNER, STONE_PLATE, ROUTE111, AERODACTYL, AERODACTYLITE, SHOAL_CAVE_LOW_TIDE_ENTRANCE_ROOM, TYRANITAR),
    [TYPE_BUG]      = TRIALS(PETALBURG_WOODS, VESPIQUEN, INSECT_PLATE, ROUTE119, PINSIR, PINSIRITE, MOSSDEEP_CITY, ARMALDO),
    [TYPE_GHOST]    = TRIALS(GRANITE_CAVE_1F, MIMIKYU, SPOOKY_PLATE, MT_PYRE_SUMMIT, FROSLASS, FROSLASSITE, SHOAL_CAVE_LOW_TIDE_ENTRANCE_ROOM, DRAGAPULT),
    [TYPE_STEEL]    = TRIALS(RUSTURF_TUNNEL, KLEFKI, IRON_PLATE, NEW_MAUVILLE_INSIDE, AGGRON, AGGRONITE, MOSSDEEP_CITY, METAGROSS),
    [TYPE_FIRE]     = TRIALS(FIERY_PATH, TALONFLAME, FLAME_PLATE, SCORCHED_SLAB, SCOVILLAIN, SCOVILLAINITE, MAGMA_HIDEOUT_1F, SALAZZLE),
    [TYPE_WATER]    = TRIALS(METEOR_FALLS_1F_1R, AZUMARILL, SPLASH_PLATE, ABANDONED_SHIP_DECK, BARBARACLE, BARBARACITE, SEAFLOOR_CAVERN_ENTRANCE, GRENINJA),
    [TYPE_GRASS]    = TRIALS(PETALBURG_WOODS, BRELOOM, MEADOW_PLATE, ROUTE119, VENUSAUR, VENUSAURITE, ROUTE120, SERPERIOR),
    [TYPE_ELECTRIC] = TRIALS(ROUTE110, ROTOM, ZAP_PLATE, NEW_MAUVILLE_INSIDE, EELEKTROSS, EELEKTROSSITE, MOSSDEEP_CITY, MAGNEZONE),
    [TYPE_PSYCHIC]  = TRIALS(METEOR_FALLS_1F_1R, ESPEON, MIND_PLATE, MT_PYRE_SUMMIT, CHIMECHO, CHIMECHITE, MOSSDEEP_CITY, WYRDEER),
    [TYPE_ICE]      = TRIALS(METEOR_FALLS_1F_1R, GLACEON, ICICLE_PLATE, MT_PYRE_SUMMIT, ABOMASNOW, ABOMASITE, SHOAL_CAVE_LOW_TIDE_ENTRANCE_ROOM, AURORUS),
    [TYPE_DRAGON]   = TRIALS(METEOR_FALLS_1F_1R, DRAGALGE, DRACO_PLATE, MT_PYRE_SUMMIT, GARCHOMP, GARCHOMPITE, PACIFIDLOG_TOWN, DRAGAPULT),
    [TYPE_DARK]     = TRIALS(RUSTURF_TUNNEL, DRAPION, DREAD_PLATE, ABANDONED_SHIP_DECK, SHARPEDO, SHARPEDONITE, SEAFLOOR_CAVERN_ENTRANCE, GRENINJA),
    [TYPE_FAIRY]    = TRIALS(ROUTE117, RAPIDASH_GALAR, PIXIE_PLATE, ROUTE120, GARDEVOIR, GARDEVOIRITE, SHOAL_CAVE_LOW_TIDE_ENTRANCE_ROOM, PRIMARINA),
};

static const struct Trial *GetOpenTrial(void)
{
    u32 type = VarGet(VAR_MONOTYPE), stage = VarGet(VAR_MONOTYPE_TRIALS);

    if (type >= NUMBER_OF_MON_TYPES || stage >= MONOTYPE_TRIALS || sTrials[type][stage].species == SPECIES_NONE
     || CountBadges() < GetMonotypeTrialBadges(stage))
        return NULL;
    return &sTrials[type][stage];
}

// Special, on entering a trial map: TRUE if the player's next guardian waits here, with its sprite set.
bool8 SetUpMonotypeTrial(void)
{
    const struct Trial *trial = GetOpenTrial();

    if (trial == NULL || trial->map != ((gSaveBlock1Ptr->location.mapGroup << 8) | gSaveBlock1Ptr->location.mapNum))
        return FALSE;
    VarSet(VAR_OBJ_GFX_ID_5, trial->species + OBJ_EVENT_MON);
    return TRUE;
}

u32 GetMonotypePartyAverageLevel(void)
{
    u32 sum = 0, count = 0;

    for (u32 i = 0; i < PARTY_SIZE; i++)
    {
        struct Pokemon *mon = &gParties[B_TRAINER_PLAYER][i];

        if (GetMonData(mon, MON_DATA_SPECIES_OR_EGG) == SPECIES_NONE || GetMonData(mon, MON_DATA_IS_EGG))
            continue;
        sum += GetMonData(mon, MON_DATA_LEVEL);
        count++;
    }
    return count == 0 ? 0 : (sum + count / 2) / count;
}

static void SetPerfectIVs(struct Pokemon *mon)
{
    u32 iv = MAX_PER_STAT_IVS;

    for (u32 stat = 0; stat < NUM_STATS; stat++)
        SetMonData(mon, MON_DATA_HP_IV + stat, &iv);
    CalculateMonStats(mon);
}

// An attack of the player's type for each guardian whose level-up moves leave it without one at some level.
static const struct {
    u8 type;
    u16 species;
    u16 move;
} sGuardianAttacks[] =
{
    {TYPE_NORMAL, SPECIES_KANGASKHAN, MOVE_BODY_SLAM},
    {TYPE_NORMAL, SPECIES_FARIGIRAF, MOVE_HYPER_VOICE},
    {TYPE_FIGHTING, SPECIES_HAWLUCHA, MOVE_BRICK_BREAK},
    {TYPE_FIGHTING, SPECIES_EMBOAR, MOVE_BRICK_BREAK},
    {TYPE_FIGHTING, SPECIES_KOMMO_O, MOVE_DRAIN_PUNCH},
    {TYPE_FLYING, SPECIES_PIDGEOT, MOVE_AIR_SLASH},
    {TYPE_FLYING, SPECIES_TOGEKISS, MOVE_AIR_SLASH},
    {TYPE_POISON, SPECIES_GENGAR, MOVE_SLUDGE_BOMB},
    {TYPE_POISON, SPECIES_DRAGALGE, MOVE_SLUDGE_BOMB},
    {TYPE_GROUND, SPECIES_STEELIX, MOVE_EARTHQUAKE},
    {TYPE_ROCK, SPECIES_AERODACTYL, MOVE_ROCK_SLIDE},
    {TYPE_ROCK, SPECIES_TYRANITAR, MOVE_ROCK_SLIDE},
    {TYPE_BUG, SPECIES_VESPIQUEN, MOVE_BUG_BITE},
    {TYPE_BUG, SPECIES_PINSIR, MOVE_X_SCISSOR},
    {TYPE_BUG, SPECIES_ARMALDO, MOVE_X_SCISSOR},
    {TYPE_GHOST, SPECIES_MIMIKYU, MOVE_SHADOW_CLAW},
    {TYPE_GHOST, SPECIES_FROSLASS, MOVE_SHADOW_BALL},
    {TYPE_GHOST, SPECIES_DRAGAPULT, MOVE_PHANTOM_FORCE},
    {TYPE_STEEL, SPECIES_KLEFKI, MOVE_FLASH_CANNON},
    {TYPE_STEEL, SPECIES_AGGRON, MOVE_IRON_HEAD},
    {TYPE_FIRE, SPECIES_TALONFLAME, MOVE_FLAME_CHARGE},
    {TYPE_FIRE, SPECIES_SCOVILLAIN, MOVE_FLAMETHROWER},
    {TYPE_WATER, SPECIES_GRENINJA, MOVE_SURF},
    {TYPE_GRASS, SPECIES_BRELOOM, MOVE_SEED_BOMB},
    {TYPE_GRASS, SPECIES_VENUSAUR, MOVE_ENERGY_BALL},
    {TYPE_PSYCHIC, SPECIES_CHIMECHO, MOVE_PSYCHIC},
    {TYPE_DRAGON, SPECIES_DRAGALGE, MOVE_DRAGON_TAIL},
    {TYPE_DRAGON, SPECIES_GARCHOMP, MOVE_DRAGON_CLAW},
    {TYPE_DRAGON, SPECIES_DRAGAPULT, MOVE_DRAGON_CLAW},
    {TYPE_DARK, SPECIES_GRENINJA, MOVE_DARK_PULSE},
    {TYPE_FAIRY, SPECIES_RAPIDASH_GALAR, MOVE_PLAY_ROUGH},
    {TYPE_FAIRY, SPECIES_GARDEVOIR, MOVE_DAZZLING_GLEAM},
    {TYPE_FAIRY, SPECIES_PRIMARINA, MOVE_MOONBLAST},
};

// The guardian fights with, and joins with, an attack of the player's type: if it knows none, the one above replaces its weakest move.
void GiveMonotypeGuardianAttack(struct Pokemon *mon)
{
    u32 type = VarGet(VAR_MONOTYPE), species = GetMonData(mon, MON_DATA_SPECIES), weakest = 0, least = UINT32_MAX;

    for (u32 i = 0; i < MAX_MON_MOVES; i++)
    {
        enum Move move = GetMonData(mon, MON_DATA_MOVE1 + i);
        u32 power = move == MOVE_NONE || IsBattleMoveStatus(move) ? 0 : GetMovePower(move);

        if (move != MOVE_NONE && !IsBattleMoveStatus(move) && MonotypeShownMoveType(mon, move) == type)
            return;
        if (power < least)
        {
            weakest = i;
            least = power;
        }
    }
    for (u32 i = 0; i < ARRAY_COUNT(sGuardianAttacks); i++)
    {
        if (sGuardianAttacks[i].type == type && sGuardianAttacks[i].species == species)
            SetMonMoveSlot(mon, sGuardianAttacks[i].move, weakest);
    }
}

// Special, on talking to the guardian: readies the battle. VAR_0x8004: the species (and its name in STR_VAR_1),
// VAR_0x8005: the relic, VAR_0x8006: the trial (0-2), VAR_0x8007: the level.
void SetMonotypeTrialBattle(void)
{
    const struct Trial *trial = GetOpenTrial();

    gSpecialVar_0x8004 = trial->species;
    gSpecialVar_0x8005 = trial->relic;
    gSpecialVar_0x8006 = VarGet(VAR_MONOTYPE_TRIALS);
    gSpecialVar_0x8007 = max(GetMonotypePartyAverageLevel(), sTrialLevels[gSpecialVar_0x8006]);
    StringCopy(gStringVar1, GetSpeciesName(trial->species));
    CreateScriptedWildMon(trial->species, gSpecialVar_0x8007, ITEM_NONE);
    SetPerfectIVs(&gParties[B_TRAINER_OPPONENT_A][0]);
    GiveMonotypeGuardianAttack(&gParties[B_TRAINER_OPPONENT_A][0]);
}

// A guardian as it joins: perfect IVs and an attack of the type.
void CreateMonotypeGuardian(struct Pokemon *mon, u32 species, u32 level)
{
    CreateRandomMon(mon, species, level);
    SetPerfectIVs(mon);
    GiveMonotypeGuardianAttack(mon);
}

// Special: a beaten guardian joins the player (party, or the PC when full), as a caught one does.
void GiveMonotypeTrialMon(void)
{
    struct Pokemon mon;

    CreateMonotypeGuardian(&mon, gSpecialVar_0x8004, gSpecialVar_0x8007);
    gSpecialVar_Result = GiveScriptedMonToPlayer(&mon, PARTY_SIZE);
}

// The open trial's map and guardian, for the mentor's phone call. FALSE if none is open.
bool32 GetMonotypeOpenTrial(u32 *map, u32 *species)
{
    const struct Trial *trial = GetOpenTrial();

    if (trial == NULL)
        return FALSE;
    *map = trial->map;
    *species = trial->species;
    return TRUE;
}

// The badges a trial needs, for the quest log.
u32 GetMonotypeTrialBadges(u32 stage)
{
    return GetMonotypeBadgesWith(sTrialLeaders[stage]);
}

// For the tests.
u32 GetMonotypeTrialInfo(u32 type, u32 stage, u32 field)
{
    const struct Trial *trial = &sTrials[type][stage];
    return field == 0 ? trial->map : field == 1 ? trial->species : field == 2 ? trial->relic : sTrialLevels[stage];
}

// --- The totem den: from badge 3, once a day, a totem Pokémon of the player's type stands in the Totem Den,
// a clearing in the woods behind the gap in the trees on Route 118's west bank (map TotemDen; the sign by the gap is
// Route118_EventScript_DenSign). It is taken from the pool (GetMonotypePool) at the den's own level (below). The
// tiles around it are tall grass, so the battle is drawn in grass. Beaten or caught it leaves the day's
// item; FLAG_DAILY_TOTEM_DEN keeps it away until tomorrow. ---

// TRUE if this species is the target or evolves into it.
static bool32 LineReaches(u32 species, u32 target)
{
    const struct Evolution *evolutions = GetSpeciesEvolutions(species);

    if (species == target)
        return TRUE;
    for (u32 i = 0; evolutions != NULL && evolutions[i].method != EVOLUTIONS_END; i++)
    {
        if (LineReaches(evolutions[i].targetSpecies, target))
            return TRUE;
    }
    return FALSE;
}

#define DEN_BADGES 3
static const u8 sDenLevels[] = {0, 15, 19, 24, 29, 31, 33, 42, 46}; // by badges: the den's own, not the Gym aces
STATIC_ASSERT(ARRAY_COUNT(sDenLevels) == NUM_BADGES + 1, EveryBadgeCountHasADenLevel);
#define DEN_CHAMPION_LEVEL 66 // after the League: the den's own, under Wallace's ace

// For a player with these badges on this day: the pick the totem is (0), its level (1), the item it leaves (2),
// how far its aura goes (3: 0-2, as the trials'). The pick is SPECIES_NONE while the den is closed.
u32 GetMonotypeDenInfo(u32 badges, u32 day, u32 field)
{
    u16 pool[MONOTYPE_POOL_SIZE];
    u32 type = VarGet(VAR_MONOTYPE), count;

    switch (field)
    {
    case 0:
        if (type >= NUMBER_OF_MON_TYPES || badges < DEN_BADGES)
            return SPECIES_NONE;
        count = GetMonotypePool(type, badges, pool);
        for (u32 i = 0; i < count; i++) // a different one most days, and never a trial's guardian: those are met once
        {
            u32 species = pool[((day * 2654435761u >> 8) + i) % count];

            if (!LineReaches(species, sTrials[type][0].species) && !LineReaches(species, sTrials[type][1].species)
             && !LineReaches(species, sTrials[type][2].species))
                return species;
        }
        return SPECIES_NONE;
    case 1:
        return FlagGet(FLAG_SYS_GAME_CLEAR) ? DEN_CHAMPION_LEVEL : sDenLevels[min(badges, NUM_BADGES)];
    case 2:
        return day % 4 == 0 ? ITEM_LONELY_MINT + (day / 4) % (ITEM_SERIOUS_MINT - ITEM_LONELY_MINT + 1)
             : day % 4 == 1 ? ITEM_PP_UP : day % 4 == 2 ? ITEM_RARE_CANDY : ITEM_BOTTLE_CAP; // for the mentor's Hyper Training
    default:
        return badges >= 7 ? 2 : badges >= 5 ? 1 : 0;
    }
}

// Special, the mentor in the den: Hyper Trains stat VAR_RESULT (STAT_HP...; NUM_STATS for all six, the
// Gold Bottle Cap) of party slot VAR_0x8004. FALSE, with nothing changed, if there is nothing left to raise
// or the slot holds an Egg.
bool32 MonotypeHyperTrain(void)
{
    struct Pokemon *mon = &gParties[B_TRAINER_PLAYER][gSpecialVar_0x8004];
    u32 chosen = gSpecialVar_Result;
    bool32 data = TRUE, trained = FALSE;

    if (gSpecialVar_0x8004 >= PARTY_SIZE || chosen > NUM_STATS || GetMonData(mon, MON_DATA_SPECIES_OR_EGG) == SPECIES_NONE
     || GetMonData(mon, MON_DATA_IS_EGG))
        return FALSE;
    for (u32 stat = 0; stat < NUM_STATS; stat++)
    {
        if ((chosen == stat || chosen == NUM_STATS) && !GetMonData(mon, MON_DATA_HYPER_TRAINED_HP + stat)
         && GetMonData(mon, MON_DATA_HP_IV + stat) < MAX_PER_STAT_IVS)
        {
            SetMonData(mon, MON_DATA_HYPER_TRAINED_HP + stat, &data);
            trained = TRUE;
        }
    }
    CalculateMonStats(mon);
    return trained;
}

// One line of the mentor's list: the stat and where it stands, MAX where a Bottle Cap has nothing left to raise.
void BufferMonotypeHyperTrainLine(struct Pokemon *mon, u32 stat, u8 *dst)
{
    static const u8 *const names[NUM_STATS] =
    {
        [STAT_HP]    = COMPOUND_STRING("HP{CLEAR_TO 56}"),
        [STAT_ATK]   = COMPOUND_STRING("ATTACK{CLEAR_TO 56}"),
        [STAT_DEF]   = COMPOUND_STRING("DEFENSE{CLEAR_TO 56}"),
        [STAT_SPEED] = COMPOUND_STRING("SPEED{CLEAR_TO 56}"),
        [STAT_SPATK] = COMPOUND_STRING("SP. ATK{CLEAR_TO 56}"),
        [STAT_SPDEF] = COMPOUND_STRING("SP. DEF{CLEAR_TO 56}"),
    };
    u32 iv = GetMonData(mon, MON_DATA_HP_IV + stat);

    dst = StringCopy(dst, names[stat]);
    if (iv >= MAX_PER_STAT_IVS || GetMonData(mon, MON_DATA_HYPER_TRAINED_HP + stat))
    {
        StringCopy(dst, COMPOUND_STRING("MAX"));
    }
    else
    {
        dst = ConvertIntToDecimalStringN(dst, iv, STR_CONV_MODE_LEFT_ALIGN, 2);
        dst = StringCopy(dst, COMPOUND_STRING("/"));
        ConvertIntToDecimalStringN(dst, MAX_PER_STAT_IVS, STR_CONV_MODE_LEFT_ALIGN, 2);
    }
}

// Special: puts the six lines for party slot VAR_0x8004 on the stack `dynmultistack` shows; the choice comes back
// as the stat. FALSE, with no list, for an Egg.
bool32 BuildMonotypeHyperTrainList(void)
{
    static const u8 order[NUM_STATS] = {STAT_HP, STAT_ATK, STAT_DEF, STAT_SPATK, STAT_SPDEF, STAT_SPEED};
    struct Pokemon *mon = &gParties[B_TRAINER_PLAYER][gSpecialVar_0x8004];

    if (gSpecialVar_0x8004 >= PARTY_SIZE || GetMonData(mon, MON_DATA_IS_EGG))
        return FALSE;
    MultichoiceDynamic_InitStack(NUM_STATS);
    for (u32 i = 0; i < NUM_STATS; i++)
    {
        u8 *name = Alloc(32); // the menu frees it
        struct ListMenuItem item = {.name = name, .id = order[i]};

        BufferMonotypeHyperTrainLine(mon, order[i], name);
        MultichoiceDynamic_PushElement(item);
    }
    return TRUE;
}

static const u16 sGymRematches[] =
{
    TRAINER_ROXANNE_5, TRAINER_BRAWLY_5, TRAINER_WATTSON_5, TRAINER_FLANNERY_5,
    TRAINER_NORMAN_5, TRAINER_WINONA_5, TRAINER_TATE_AND_LIZA_5, TRAINER_JUAN_5,
};
STATIC_ASSERT(ARRAY_COUNT(sGymRematches) == NUM_BADGES, EveryGymHasARematch);

// How many Gym Leaders have lost a rematch (ever, not today), for the quest log.
u32 CountMonotypeGymRematches(void)
{
    u32 won = 0;

    for (u32 i = 0; i < NUM_BADGES; i++)
        won += HasTrainerBeenFought(sGymRematches[i]);
    return won;
}

bool32 IsMonotypeGymRematchWon(u32 gym)
{
    return HasTrainerBeenFought(sGymRematches[gym]);
}

// Special, after a rematch win: TRUE once, when the eighth Leader has fallen. They give a Gold Bottle Cap.
bool8 CheckMonotypeAllRematches(void)
{
    if (CountMonotypeGymRematches() < NUM_BADGES || FlagGet(FLAG_RECEIVED_GOLD_BOTTLE_CAP))
        return FALSE;
    FlagSet(FLAG_RECEIVED_GOLD_BOTTLE_CAP);
    return TRUE;
}

// For the quest log: 0 closed, 1 a totem waits, 2 today's is beaten or caught.
u32 GetMonotypeDenState(void)
{
    if (VarGet(VAR_MONOTYPE) >= NUMBER_OF_MON_TYPES || CountBadges() < DEN_BADGES)
        return 0;
    return FlagGet(FLAG_DAILY_TOTEM_DEN) ? 2 : 1;
}

// Readies today's totem in the enemy party. VAR_0x8004: what it is at its level (its name in STR_VAR_1),
// VAR_0x8005: the item it leaves, VAR_0x8006: its aura (0-2).
void SetMonotypeDenBattle(void)
{
    u32 badges = CountBadges();

    RtcCalcLocalTime();
    gSpecialVar_0x8004 = CreateMonotypePoolMon(GetMonotypeDenInfo(badges, gLocalTime.days, 0), GetMonotypeDenInfo(badges, gLocalTime.days, 1));
    gSpecialVar_0x8005 = GetMonotypeDenInfo(badges, gLocalTime.days, 2);
    gSpecialVar_0x8006 = GetMonotypeDenInfo(badges, gLocalTime.days, 3);
    StringCopy(gStringVar1, GetSpeciesName(gSpecialVar_0x8004));
}

// Special, on entering Route 118: TRUE if a totem waits today, with its sprite set.
bool8 SetUpMonotypeDen(void)
{
    if (GetMonotypeDenState() != 1)
        return FALSE;
    SetMonotypeDenBattle();
    VarSet(VAR_OBJ_GFX_ID_6, gSpecialVar_0x8004 + OBJ_EVENT_MON);
    return TRUE;
}
