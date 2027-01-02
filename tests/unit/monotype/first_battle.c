// Monotype tests, Birch's first battle: the wild Pokemon that chases him.
#include "monotype_test.h"
#include "battle_controllers.h"
#include "battle_util2.h"

// BUG-030: the team's wild level rule (BAL-051) made it Lv 3 against a Lv 5 starter.
TEST("Monotype: the first battle's wild Pokemon is Lv 2 against a Lv 5 starter, for every type")
{
    struct Pokemon *starter = &gParties[B_TRAINER_PLAYER][0], *foe = &gParties[B_TRAINER_OPPONENT_A][0];

    SetBadges(0);
    AllocateBattleResources();
    for (u32 type = TYPE_NORMAL; type < NUMBER_OF_MON_TYPES; type++)
    {
        if (!IsValidMonotype(type))
            continue;
        VarSet(VAR_MONOTYPE, type);
        ZeroPlayerPartyMons();
        CreateMon(starter, GetMonotypeStarter(0), 5, 0, OTID_STRUCT_PLAYER_ID);
        CalculateMonStats(starter);
        EXPECT_EQ(GetMonData(starter, MON_DATA_LEVEL), 5);

        gBattleTypeFlags = BATTLE_TYPE_FIRST_BATTLE;
        SetUpBattleVarsAndBirchZigzagoon();
        EXPECT_EQ(GetMonData(foe, MON_DATA_SPECIES), GetMonotypeFirstBattleMon());
        EXPECT_EQ(GetMonData(foe, MON_DATA_LEVEL), 2);
    }
    // The next wild one follows the team again, though the battle's flags stay set until another battle starts.
    CreateWildMon(SPECIES_ZIGZAGOON, 2);
    EXPECT_EQ(GetMonData(foe, MON_DATA_LEVEL), 3);

    FreeBattleResources();
    gBattleTypeFlags = 0;
    VarSet(VAR_MONOTYPE, TYPE_NONE);
    ZeroPlayerPartyMons();
}
