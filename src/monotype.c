#include "global.h"
#include "battle.h"
#include "event_data.h"
#include "main.h"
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
    [TYPE_NORMAL]   = { SPECIES_MUNCHLAX,   SPECIES_LILLIPUP,   SPECIES_TEDDIURSA },
    [TYPE_FIGHTING] = { SPECIES_RIOLU,      SPECIES_TIMBURR,    SPECIES_MIENFOO },
    [TYPE_FLYING]   = { SPECIES_ROOKIDEE,   SPECIES_FLETCHLING, SPECIES_STARLY },
    [TYPE_POISON]   = { SPECIES_BULBASAUR,  SPECIES_NIDORAN_M,  SPECIES_MAREANIE },
    [TYPE_GROUND]   = { SPECIES_DRILBUR,    SPECIES_HIPPOPOTAS, SPECIES_SANDILE },
    [TYPE_ROCK]     = { SPECIES_NACLI,      SPECIES_ROCKRUFF,   SPECIES_CRANIDOS },
    [TYPE_BUG]      = { SPECIES_VENIPEDE,   SPECIES_GRUBBIN,    SPECIES_LARVESTA },
    [TYPE_GHOST]    = { SPECIES_GASTLY,     SPECIES_LITWICK,    SPECIES_SINISTEA },
    [TYPE_STEEL]    = { SPECIES_TINKATINK,  SPECIES_HONEDGE,    SPECIES_MAGNEMITE },
    [TYPE_FIRE]     = { SPECIES_CHARMANDER, SPECIES_CYNDAQUIL,  SPECIES_TORCHIC },
    [TYPE_WATER]    = { SPECIES_SQUIRTLE,   SPECIES_TOTODILE,   SPECIES_MUDKIP },
    [TYPE_GRASS]    = { SPECIES_CHIKORITA,  SPECIES_TREECKO,    SPECIES_GROOKEY },
    [TYPE_ELECTRIC] = { SPECIES_PIKACHU,    SPECIES_SHINX,      SPECIES_MAREEP },
    [TYPE_PSYCHIC]  = { SPECIES_ABRA,       SPECIES_HATENNA,    SPECIES_SOLOSIS },
    [TYPE_ICE]      = { SPECIES_SNORUNT,    SPECIES_SWINUB,     SPECIES_SPHEAL },
    [TYPE_DRAGON]   = { SPECIES_DRATINI,    SPECIES_BAGON,      SPECIES_AXEW },
    [TYPE_DARK]     = { SPECIES_HOUNDOUR,   SPECIES_ZORUA,      SPECIES_SCRAGGY },
    [TYPE_FAIRY]    = { SPECIES_TOGEPI,     SPECIES_FLABEBE,    SPECIES_FIDOUGH },
};

// Two catchable species per type, mixed into the grass before the first gym.
const u16 gMonotypeEarlyWildMons[NUMBER_OF_MON_TYPES][2] =
{
    [TYPE_NORMAL]   = { SPECIES_WOOLOO,     SPECIES_BUNEARY },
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
    [TYPE_PSYCHIC]  = { SPECIES_DROWZEE,    SPECIES_SPOINK },
    [TYPE_ICE]      = { SPECIES_SNOVER,     SPECIES_CUBCHOO },
    [TYPE_DRAGON]   = { SPECIES_GOOMY,      SPECIES_NOIBAT },
    [TYPE_DARK]     = { SPECIES_NICKIT,     SPECIES_PURRLOIN },
    [TYPE_FAIRY]    = { SPECIES_SNUBBULL,   SPECIES_CLEFFA },
};

// Replaces Rayquaza at the top of Sky Pillar.
const u16 gMonotypeLegendaries[NUMBER_OF_MON_TYPES] =
{
    [TYPE_NORMAL]   = SPECIES_ARCEUS,
    [TYPE_FIGHTING] = SPECIES_ZAMAZENTA,
    [TYPE_FLYING]   = SPECIES_LUGIA,
    [TYPE_POISON]   = SPECIES_ETERNATUS,
    [TYPE_GROUND]   = SPECIES_LANDORUS_THERIAN,
    [TYPE_ROCK]     = SPECIES_DIANCIE,
    [TYPE_BUG]      = SPECIES_GENESECT,
    [TYPE_GHOST]    = SPECIES_GIRATINA,
    [TYPE_STEEL]    = SPECIES_DIALGA,
    [TYPE_FIRE]     = SPECIES_HO_OH,
    [TYPE_WATER]    = SPECIES_PALKIA,
    [TYPE_GRASS]    = SPECIES_ZARUDE,
    [TYPE_ELECTRIC] = SPECIES_ZEKROM,
    [TYPE_PSYCHIC]  = SPECIES_MEWTWO,
    [TYPE_ICE]      = SPECIES_KYUREM,
    [TYPE_DRAGON]   = SPECIES_RAYQUAZA,
    [TYPE_DARK]     = SPECIES_YVELTAL,
    [TYPE_FAIRY]    = SPECIES_XERNEAS,
};

#define EARLY_WILD_MON_CHANCE 25 // percent of encounters on pre-gym routes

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
    CreateScriptedWildMon(species, 50, ITEM_NONE);
}
