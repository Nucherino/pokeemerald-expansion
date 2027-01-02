#include "global.h"
#include "event_data.h"
#include "monotype.h"
#include "pokemon.h"
#include "string_util.h"
#include "constants/items.h"
#include "constants/species.h"
#include "constants/vars.h"

// The late gifts: Mega Stones by Badge count (data/scripts/monotype_mentor.inc, Common_EventScript_PowerUps).
// The mentor hands over what is owed after a scene, after a Gym's advice and in the Totem Den. VAR_MONOTYPE_POWER_UPS: a bit for each column's stone given.

#include "data/power_ups.h"

// The stone of a type's column, ITEM_NONE for no type.
u32 GetMonotypePowerUpStone(u32 type, u32 column)
{
    return type < NUMBER_OF_MON_TYPES && column < MONOTYPE_POWER_UP_COLUMNS ? sPowerUps[type][column].stone : ITEM_NONE;
}

// The Pokémon that stone is for.
enum Species GetMonotypePowerUpSpecies(u32 type, u32 column)
{
    return type < NUMBER_OF_MON_TYPES && column < MONOTYPE_POWER_UP_COLUMNS ? sPowerUps[type][column].species : SPECIES_NONE;
}

// How many Badges a column's stone takes.
u32 GetMonotypePowerUpBadges(u32 column)
{
    return sPowerUpColumns[column].badges;
}

// The columns whose stone the mentor gives by this Badge count, a bit each, whether or not it is given yet.
u32 GetMonotypeMentorPowerUps(u32 badges)
{
    u32 columns = 0;

    for (u32 column = 0; column < MONOTYPE_POWER_UP_COLUMNS; column++)
    {
        if (sPowerUpColumns[column].giver == POWER_UP_MENTOR && badges >= sPowerUpColumns[column].badges)
            columns |= 1 << column;
    }
    return columns;
}

// The first column the mentor still owes the player, or MONOTYPE_POWER_UP_COLUMNS.
static u32 GetOwedColumn(void)
{
    u32 type = VarGet(VAR_MONOTYPE), owed = GetMonotypeMentorPowerUps(CountBadges()) & ~VarGet(VAR_MONOTYPE_POWER_UPS);

    for (u32 column = 0; column < MONOTYPE_POWER_UP_COLUMNS; column++)
    {
        // TYPE_NONE and the other types without a mentor have no row: nothing is owed.
        if ((owed & (1 << column)) && GetMonotypePowerUpStone(type, column) != ITEM_NONE)
            return column;
    }
    return MONOTYPE_POWER_UP_COLUMNS;
}

bool32 IsMonotypePowerUpOwed(void)
{
    return GetOwedColumn() < MONOTYPE_POWER_UP_COLUMNS;
}

// Special: TRUE if the mentor owes a stone, with it in VAR_0x8005, the mentor's name in STR_VAR_1 and the Pokémon's
// in STR_VAR_2. (giveitem overwrites the last two.)
bool8 BufferMonotypePowerUp(void)
{
    u32 type = VarGet(VAR_MONOTYPE), column = GetOwedColumn();

    if (column >= MONOTYPE_POWER_UP_COLUMNS)
        return FALSE;
    gSpecialVar_0x8005 = sPowerUps[type][column].stone;
    StringCopy(gStringVar1, GetMonotypeMentorName(type));
    BufferMonotypeCapitals(gStringVar2, GetSpeciesName(sPowerUps[type][column].species));
    return TRUE;
}

// Special, once the stone BufferMonotypePowerUp named is in the Bag.
void SetMonotypePowerUpGiven(void)
{
    u32 column = GetOwedColumn();

    if (column < MONOTYPE_POWER_UP_COLUMNS)
        VarSet(VAR_MONOTYPE_POWER_UPS, VarGet(VAR_MONOTYPE_POWER_UPS) | (1 << column));
}
