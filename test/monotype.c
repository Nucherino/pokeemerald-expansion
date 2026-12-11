#include "global.h"
#include "event_data.h"
#include "pokemon_storage_system.h"
#include "monotype.h"
#include "test/overworld_script.h"
#include "test/test.h"

static bool32 HasType(enum Species species, enum Type type)
{
    return GetSpeciesType(species, 0) == type || GetSpeciesType(species, 1) == type;
}

TEST("Every monotype starter, early wild mon and legendary has its type")
{
    for (enum Type type = TYPE_NONE + 1; type < NUMBER_OF_MON_TYPES; type++)
    {
        if (type == TYPE_MYSTERY || type == TYPE_STELLAR)
            continue;
        for (u32 i = 0; i < 3; i++)
            EXPECT(HasType(gMonotypeStarters[type][i], type));
        for (u32 i = 0; i < 2; i++)
            EXPECT(HasType(gMonotypeEarlyWildMons[type][i], type));
        EXPECT(HasType(gMonotypeLegendaries[type], type));
    }
}

TEST("Monotype: on-type gifts join the party, off-type gifts go to the PC")
{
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
