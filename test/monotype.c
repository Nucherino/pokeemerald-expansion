#include "global.h"
#include "monotype.h"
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
