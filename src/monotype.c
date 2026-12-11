#include "global.h"
#include "event_data.h"
#include "monotype.h"
#include "pokemon_storage_system.h"
#include "random.h"
#include "script_pokemon_util.h"
#include "constants/event_objects.h"
#include "constants/map_groups.h"

// Tables are indexed by the TYPE_* stored in VAR_MONOTYPE.
// TYPE_NONE (no pick, e.g. old saves) falls back to vanilla behaviour.

const u16 gMonotypeStarters[NUMBER_OF_MON_TYPES][3] =
{
    [TYPE_NORMAL]   = { SPECIES_EEVEE,      SPECIES_LILLIPUP,   SPECIES_TEDDIURSA },
    [TYPE_FIGHTING] = { SPECIES_RIOLU,      SPECIES_TIMBURR,    SPECIES_MIENFOO },
    [TYPE_FLYING]   = { SPECIES_ROOKIDEE,   SPECIES_FLETCHLING, SPECIES_STARLY },
    [TYPE_POISON]   = { SPECIES_BULBASAUR,  SPECIES_NIDORAN_M,  SPECIES_MAREANIE },
    [TYPE_GROUND]   = { SPECIES_CUBONE,     SPECIES_PHANPY,     SPECIES_GIBLE },
    [TYPE_ROCK]     = { SPECIES_LARVITAR,   SPECIES_ROCKRUFF,   SPECIES_CRANIDOS },
    [TYPE_BUG]      = { SPECIES_SCYTHER,    SPECIES_NINCADA,    SPECIES_LARVESTA },
    [TYPE_GHOST]    = { SPECIES_GASTLY,     SPECIES_LITWICK,    SPECIES_DREEPY },
    [TYPE_STEEL]    = { SPECIES_ARON,       SPECIES_HONEDGE,    SPECIES_MAGNEMITE },
    [TYPE_FIRE]     = { SPECIES_CHARMANDER, SPECIES_CYNDAQUIL,  SPECIES_FENNEKIN },
    [TYPE_WATER]    = { SPECIES_SQUIRTLE,   SPECIES_TOTODILE,   SPECIES_FROAKIE },
    [TYPE_GRASS]    = { SPECIES_CHIKORITA,  SPECIES_SNIVY,      SPECIES_GROOKEY },
    [TYPE_ELECTRIC] = { SPECIES_PIKACHU,    SPECIES_SHINX,      SPECIES_MAREEP },
    [TYPE_PSYCHIC]  = { SPECIES_ABRA,       SPECIES_ESPURR,     SPECIES_NATU },
    [TYPE_ICE]      = { SPECIES_SNORUNT,    SPECIES_SWINUB,     SPECIES_SPHEAL },
    [TYPE_DRAGON]   = { SPECIES_DRATINI,    SPECIES_BAGON,      SPECIES_AXEW },
    [TYPE_DARK]     = { SPECIES_HOUNDOUR,   SPECIES_ZORUA,      SPECIES_SNEASEL },
    [TYPE_FAIRY]    = { SPECIES_TOGEPI,     SPECIES_FLABEBE,    SPECIES_FIDOUGH },
};

// Two catchable species per type, mixed into the grass before the first gym.
const u16 gMonotypeEarlyWildMons[NUMBER_OF_MON_TYPES][2] =
{
    [TYPE_NORMAL]   = { SPECIES_SKITTY,     SPECIES_BUNEARY },
    [TYPE_FIGHTING] = { SPECIES_MACHOP,     SPECIES_MAKUHITA },
    [TYPE_FLYING]   = { SPECIES_PIDOVE,     SPECIES_HOOTHOOT },
    [TYPE_POISON]   = { SPECIES_NIDORAN_F,  SPECIES_EKANS },
    [TYPE_GROUND]   = { SPECIES_SANDSHREW,  SPECIES_DIGLETT },
    [TYPE_ROCK]     = { SPECIES_GEODUDE,    SPECIES_ROGGENROLA },
    [TYPE_BUG]      = { SPECIES_CATERPIE,   SPECIES_SURSKIT },
    [TYPE_GHOST]    = { SPECIES_SHUPPET,    SPECIES_DUSKULL },
    [TYPE_STEEL]    = { SPECIES_KLINK,      SPECIES_PAWNIARD },
    [TYPE_FIRE]     = { SPECIES_VULPIX,     SPECIES_GROWLITHE },
    [TYPE_WATER]    = { SPECIES_POLIWAG,    SPECIES_PSYDUCK },
    [TYPE_GRASS]    = { SPECIES_ODDISH,     SPECIES_BUDEW },
    [TYPE_ELECTRIC] = { SPECIES_ELECTRIKE,  SPECIES_JOLTIK },
    [TYPE_PSYCHIC]  = { SPECIES_RALTS,      SPECIES_SPOINK },
    [TYPE_ICE]      = { SPECIES_SNOVER,     SPECIES_CUBCHOO },
    [TYPE_DRAGON]   = { SPECIES_GOOMY,      SPECIES_NOIBAT },
    [TYPE_DARK]     = { SPECIES_POOCHYENA,  SPECIES_PURRLOIN },
    [TYPE_FAIRY]    = { SPECIES_SNUBBULL,   SPECIES_CLEFFA },
};

// Replaces Rayquaza at the top of Sky Pillar.
const u16 gMonotypeLegendaries[NUMBER_OF_MON_TYPES] =
{
    [TYPE_NORMAL]   = SPECIES_REGIGIGAS,
    [TYPE_FIGHTING] = SPECIES_ZAMAZENTA,
    [TYPE_FLYING]   = SPECIES_LUGIA,
    [TYPE_POISON]   = SPECIES_ETERNATUS,
    [TYPE_GROUND]   = SPECIES_GROUDON,
    [TYPE_ROCK]     = SPECIES_REGIROCK,
    [TYPE_BUG]      = SPECIES_GENESECT,
    [TYPE_GHOST]    = SPECIES_GIRATINA,
    [TYPE_STEEL]    = SPECIES_DIALGA,
    [TYPE_FIRE]     = SPECIES_HO_OH,
    [TYPE_WATER]    = SPECIES_KYOGRE,
    [TYPE_GRASS]    = SPECIES_ZARUDE,
    [TYPE_ELECTRIC] = SPECIES_ZEKROM,
    [TYPE_PSYCHIC]  = SPECIES_MEWTWO,
    [TYPE_ICE]      = SPECIES_KYUREM,
    [TYPE_DRAGON]   = SPECIES_RAYQUAZA,
    [TYPE_DARK]     = SPECIES_YVELTAL,
    [TYPE_FAIRY]    = SPECIES_XERNEAS,
};

#define EARLY_WILD_MON_CHANCE 25 // percent of encounters on pre-gym routes

static u32 GetMonotype(void)
{
    u32 type = VarGet(VAR_MONOTYPE);
    return type < NUMBER_OF_MON_TYPES ? type : TYPE_NONE;
}

// Eggs count by their species. Before a type is picked, everything is allowed.
bool32 IsBoxMonAllowedInParty(struct BoxPokemon *boxMon)
{
    u32 type = GetMonotype();
    enum Species species = GetBoxMonData(boxMon, MON_DATA_SPECIES);

    return type == TYPE_NONE || GetSpeciesType(species, 0) == type || GetSpeciesType(species, 1) == type;
}

// Special, run after an in-game trade: sends a received off-type mon to the PC.
void SendTradedMonToPCIfNotMonotype(void)
{
    struct Pokemon *mon;

    if (gSpecialVar_0x8004 >= PARTY_SIZE) // traded from the PC, so it's already there
        return;
    mon = &gParties[B_TRAINER_PLAYER][gSpecialVar_0x8004];
    if (IsBoxMonAllowedInParty(&mon->box) || CalculatePlayerPartyCount() == 1)
        return;
    if (CopyMonToPC(mon) == MON_CANT_GIVE)
        return;
    ZeroMonData(mon);
    CompactPartySlots();
    CalculatePlayerPartyCount();
}

enum Species GetMonotypeStarter(u32 starterId)
{
    return gMonotypeStarters[GetMonotype()][starterId];
}

static bool32 IsPreFirstGymMap(void)
{
    u16 map = (gSaveBlock1Ptr->location.mapGroup << 8) | gSaveBlock1Ptr->location.mapNum;

    return map == MAP_ROUTE101
        || map == MAP_ROUTE102
        || map == MAP_ROUTE103
        || map == MAP_ROUTE104
        || map == MAP_PETALBURG_WOODS
        || map == MAP_ROUTE116;
}

enum Species GetMonotypeEarlyWildMon(enum Species species)
{
    u32 type = GetMonotype();

    if (type == TYPE_NONE || !IsPreFirstGymMap() || Random() % 100 >= EARLY_WILD_MON_CHANCE)
        return species;
    return gMonotypeEarlyWildMons[type][Random() % 2];
}

static enum Species GetMonotypeLegendary(void)
{
    u32 type = GetMonotype();
    return type == TYPE_NONE ? SPECIES_RAYQUAZA : gMonotypeLegendaries[type];
}

// Special: shows the type's legendary in place of the Rayquaza sprite.
void SetMonotypeLegendaryGfx(void)
{
    VarSet(VAR_OBJ_GFX_ID_0, GetMonotypeLegendary() + OBJ_EVENT_MON);
}

// Special: sets up the Sky Pillar battle. Puts the species in VAR_0x8004 for the cry and messages.
void SetMonotypeLegendaryBattle(void)
{
    enum Species species = GetMonotypeLegendary();

    gSpecialVar_0x8004 = species;
    CreateScriptedWildMon(species, 70, ITEM_NONE);
}
