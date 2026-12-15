#include "global.h"
#include "battle_main.h"
#include "event_data.h"
#include "monotype.h"
#include "pokemon.h"
#include "script_pokemon_util.h"
#include "string_util.h"
#include "constants/event_objects.h"
#include "constants/flags.h"
#include "constants/items.h"
#include "constants/map_groups.h"

// The legendary questline: three trials at places that fit the player's type, opened by badges 3, 5 and 7.
// At each a guardian Pokémon of the type waits, boosted like a totem (data/scripts/monotype_trials.inc). Beaten
// or caught, it joins the player and leaves a relic: the type's Plate, then its own Mega Stone with the Mega
// Ring, then the Poké Flute (it wakes what sleeps on the Sky Pillar). VAR_MONOTYPE_TRIALS counts the trials done; the Sky Pillar needs all three.

struct Trial
{
    u16 map;     // MAP_*: where the guardian waits
    u16 species; // the second guardian is a species with a Mega, and guards its own stone. None may be immune to
                 // attacks of the type by its typing or an ability (Houndoom's Flash Fire stalled a Fire run)
    u16 relic;
};

static const u8 sTrialBadges[MONOTYPE_TRIALS] = {3, 5, 7};
static const u8 sTrialLevels[MONOTYPE_TRIALS] = {25, 36, 46};

#define TRIALS(map1, mon1, plate, map2, mon2, stone, map3, mon3) \
    {{MAP_##map1, SPECIES_##mon1, ITEM_##plate}, {MAP_##map2, SPECIES_##mon2, ITEM_##stone}, {MAP_##map3, SPECIES_##mon3, ITEM_POKE_FLUTE}}
static const struct Trial sTrials[NUMBER_OF_MON_TYPES][MONOTYPE_TRIALS] =
{
    [TYPE_NORMAL]   = TRIALS(ROUTE117, FURFROU, SILK_SCARF, ROUTE120, KANGASKHAN, KANGASKHANITE, MOSSDEEP_CITY, SNORLAX),
    [TYPE_FIGHTING] = TRIALS(GRANITE_CAVE_1F, HAWLUCHA, FIST_PLATE, ROUTE111, LUCARIO, LUCARIONITE, MAGMA_HIDEOUT_1F, KOMMO_O),
    [TYPE_FLYING]   = TRIALS(MT_CHIMNEY, SKARMORY, SKY_PLATE, ROUTE119, PIDGEOT, PIDGEOTITE, PACIFIDLOG_TOWN, TOGEKISS),
    [TYPE_POISON]   = TRIALS(PETALBURG_WOODS, TOXICROAK, TOXIC_PLATE, ABANDONED_SHIP_DECK, GENGAR, GENGARITE, SEAFLOOR_CAVERN_ENTRANCE, DRAGALGE),
    [TYPE_GROUND]   = TRIALS(RUSTURF_TUNNEL, MUDSDALE, EARTH_PLATE, ROUTE111, STEELIX, STEELIXITE, MAGMA_HIDEOUT_1F, GARCHOMP),
    [TYPE_ROCK]     = TRIALS(GRANITE_CAVE_1F, LYCANROC, STONE_PLATE, ROUTE111, AERODACTYL, AERODACTYLITE, SHOAL_CAVE_LOW_TIDE_ENTRANCE_ROOM, TYRANITAR),
    [TYPE_BUG]      = TRIALS(PETALBURG_WOODS, SCYTHER, INSECT_PLATE, ROUTE119, HERACROSS, HERACRONITE, MOSSDEEP_CITY, VOLCARONA),
    [TYPE_GHOST]    = TRIALS(GRANITE_CAVE_1F, MIMIKYU, SPOOKY_PLATE, MT_PYRE_SUMMIT, GENGAR, GENGARITE, SHOAL_CAVE_LOW_TIDE_ENTRANCE_ROOM, DRAGAPULT),
    [TYPE_STEEL]    = TRIALS(RUSTURF_TUNNEL, KLEFKI, IRON_PLATE, NEW_MAUVILLE_INSIDE, AGGRON, AGGRONITE, MOSSDEEP_CITY, METAGROSS),
    [TYPE_FIRE]     = TRIALS(FIERY_PATH, TALONFLAME, FLAME_PLATE, SCORCHED_SLAB, CHARIZARD, CHARIZARDITE_Y, MAGMA_HIDEOUT_1F, VOLCARONA),
    [TYPE_WATER]    = TRIALS(METEOR_FALLS_1F_1R, AZUMARILL, SPLASH_PLATE, ABANDONED_SHIP_DECK, BLASTOISE, BLASTOISINITE, SEAFLOOR_CAVERN_ENTRANCE, GRENINJA),
    [TYPE_GRASS]    = TRIALS(PETALBURG_WOODS, BRELOOM, MEADOW_PLATE, ROUTE119, VENUSAUR, VENUSAURITE, ROUTE120, SERPERIOR),
    [TYPE_ELECTRIC] = TRIALS(ROUTE110, ROTOM, ZAP_PLATE, NEW_MAUVILLE_INSIDE, AMPHAROS, AMPHAROSITE, MOSSDEEP_CITY, MAGNEZONE),
    [TYPE_PSYCHIC]  = TRIALS(METEOR_FALLS_1F_1R, ESPEON, MIND_PLATE, MT_PYRE_SUMMIT, ALAKAZAM, ALAKAZITE, MOSSDEEP_CITY, REUNICLUS),
    [TYPE_ICE]      = TRIALS(METEOR_FALLS_1F_1R, GLACEON, ICICLE_PLATE, MT_PYRE_SUMMIT, ABOMASNOW, ABOMASITE, SHOAL_CAVE_LOW_TIDE_ENTRANCE_ROOM, BAXCALIBUR),
    [TYPE_DRAGON]   = TRIALS(METEOR_FALLS_1F_1R, DRAGONAIR, DRACO_PLATE, MT_PYRE_SUMMIT, GARCHOMP, GARCHOMPITE, PACIFIDLOG_TOWN, DRAGAPULT),
    [TYPE_DARK]     = TRIALS(RUSTURF_TUNNEL, ZOROARK, DREAD_PLATE, ABANDONED_SHIP_DECK, HOUNDOOM, HOUNDOOMINITE, SEAFLOOR_CAVERN_ENTRANCE, HYDREIGON),
    [TYPE_FAIRY]    = TRIALS(ROUTE117, TOGETIC, PIXIE_PLATE, ROUTE120, GARDEVOIR, GARDEVOIRITE, SHOAL_CAVE_LOW_TIDE_ENTRANCE_ROOM, TOGEKISS),
};

static const struct Trial *GetOpenTrial(void)
{
    u32 type = VarGet(VAR_MONOTYPE), stage = VarGet(VAR_MONOTYPE_TRIALS), badges = 0;

    for (u32 i = 0; i < NUM_BADGES; i++)
        badges += FlagGet(FLAG_BADGE01_GET + i);
    if (type >= NUMBER_OF_MON_TYPES || stage >= MONOTYPE_TRIALS || sTrials[type][stage].species == SPECIES_NONE
     || badges < sTrialBadges[stage])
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

// Special, on talking to the guardian: readies the battle. VAR_0x8004: the species (and its name in STR_VAR_1),
// VAR_0x8005: the relic, VAR_0x8006: the trial (0-2), VAR_0x8007: the level.
void SetMonotypeTrialBattle(void)
{
    const struct Trial *trial = GetOpenTrial();

    gSpecialVar_0x8004 = trial->species;
    gSpecialVar_0x8005 = trial->relic;
    gSpecialVar_0x8006 = VarGet(VAR_MONOTYPE_TRIALS);
    gSpecialVar_0x8007 = sTrialLevels[gSpecialVar_0x8006];
    StringCopy(gStringVar1, GetSpeciesName(trial->species));
    CreateScriptedWildMon(trial->species, gSpecialVar_0x8007, ITEM_NONE);
}

// Special: a beaten guardian joins the player (party, or the PC when full), as a caught one does.
void GiveMonotypeTrialMon(void)
{
    gSpecialVar_Result = ScriptGiveMon(gSpecialVar_0x8004, gSpecialVar_0x8007, ITEM_NONE);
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
    return sTrialBadges[stage];
}

// For the tests.
u32 GetMonotypeTrialInfo(u32 type, u32 stage, u32 field)
{
    const struct Trial *trial = &sTrials[type][stage];
    return field == 0 ? trial->map : field == 1 ? trial->species : field == 2 ? trial->relic : sTrialLevels[stage];
}
