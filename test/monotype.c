#include "global.h"
#include "battle.h"
#include "event_data.h"
#include "field_player_avatar.h"
#include "item.h"
#include "move_relearner.h"
#include "pokemon_storage_system.h"
#include "shop_criteria.h"
#include "monotype.h"
#include "test/overworld_script.h"
#include "test/test.h"

static bool32 HasType(enum Species species, enum Type type)
{
    return GetSpeciesType(species, 0) == type || GetSpeciesType(species, 1) == type;
}

// The first Pokémon in the evolution line that lacks the type, or SPECIES_NONE.
static enum Species FindSpeciesWithoutType(enum Species species, enum Type type)
{
    const struct Evolution *evolutions = GetSpeciesEvolutions(species);

    if (!HasType(species, type))
        return species;
    for (u32 i = 0; evolutions != NULL && evolutions[i].method != EVOLUTIONS_END; i++)
    {
        enum Species found = FindSpeciesWithoutType(evolutions[i].targetSpecies, type);
        if (found != SPECIES_NONE)
            return found;
    }
    return SPECIES_NONE;
}

static bool32 KnowsDamagingMove(enum Species species, u32 level)
{
    struct Pokemon mon;

    CreateMon(&mon, species, level, 0, OTID_STRUCT_PLAYER_ID);
    GiveMonInitialMoveset(&mon);
    for (u32 i = 0; i < MAX_MON_MOVES; i++)
    {
        enum Move move = GetMonData(&mon, MON_DATA_MOVE1 + i);
        if (move != MOVE_NONE && GetMoveCategory(move) != DAMAGE_CATEGORY_STATUS)
            return TRUE;
    }
    return FALSE;
}

// CreateMon leaves HP at 0, so this also calculates stats.
static void CreatePartyMon(u32 slot, enum Species species)
{
    CreateMon(&gParties[B_TRAINER_PLAYER][slot], species, 20, 0, OTID_STRUCT_PLAYER_ID);
    CalculateMonStats(&gParties[B_TRAINER_PLAYER][slot]);
    CalculatePlayerPartyCount();
}

static bool32 IsValidMonotype(enum Type type)
{
    return type != TYPE_NONE && type != TYPE_MYSTERY && type != TYPE_STELLAR;
}

// Starters and early mons must never evolve out of the party.
TEST("Every monotype starter and early wild mon line keeps its type, and every legendary has it")
{
    for (enum Type type = TYPE_NONE + 1; type < NUMBER_OF_MON_TYPES; type++)
    {
        if (!IsValidMonotype(type))
            continue;
        for (u32 i = 0; i < 3; i++)
            EXPECT_EQ(FindSpeciesWithoutType(gMonotypeStarters[type][i], type), SPECIES_NONE);
        for (u32 i = 0; i < 2; i++)
            EXPECT_EQ(FindSpeciesWithoutType(gMonotypeEarlyWildMons[type][i], type), SPECIES_NONE);
        EXPECT(HasType(gMonotypeLegendaries[type], type));
    }
}

TEST("Monotype starters know a damaging move at Lv5, and early wild mons at Lv2")
{
    for (enum Type type = TYPE_NONE + 1; type < NUMBER_OF_MON_TYPES; type++)
    {
        if (!IsValidMonotype(type))
            continue;
        for (u32 i = 0; i < 3; i++)
        {
            if (!KnowsDamagingMove(gMonotypeStarters[type][i], 5))
                EXPECT_EQ(gMonotypeStarters[type][i], SPECIES_NONE); // prints the species
        }
        for (u32 i = 0; i < 2; i++)
        {
            if (!KnowsDamagingMove(gMonotypeEarlyWildMons[type][i], 2))
                EXPECT_EQ(gMonotypeEarlyWildMons[type][i], SPECIES_NONE);
        }
    }
}

// Multi-hit moves count as 3 hits (S6).
static u32 EffectivePower(enum Move move)
{
    if (IsMultiHitMove(move))
        return GetMovePower(move) * 3;
    return GetMovePower(move) * max(1, GetMoveStrikeCount(move));
}

static bool32 IsStabAttack(enum Move move, enum Type type, u32 minPower)
{
    return GetMoveType(move) == type && GetMoveCategory(move) != DAMAGE_CATEGORY_STATUS && EffectivePower(move) >= minPower;
}

// Does the line, evolving by level and keeping the type, get such a move by this level,
// by level-up (with the relearner) or from a TM sold with this many badges?
static bool32 LineGetsStabAttack(enum Species species, enum Type type, u32 minPower, u32 level, u32 badges)
{
    const struct LevelUpMove *learnset = GetSpeciesLevelUpLearnset(species);
    const struct Evolution *evolutions = GetSpeciesEvolutions(species);

    for (u32 i = 0; learnset[i].move != LEVEL_UP_MOVE_END; i++)
    {
        if (learnset[i].level <= level && IsStabAttack(learnset[i].move, type, minPower))
            return TRUE;
    }
    for (u32 i = 1; i <= gTMsForSaleByBadges[badges]; i++)
    {
        if (IsStabAttack(GetTMHMMoveId(i), type, minPower) && CanLearnTeachableMove(species, GetTMHMMoveId(i)))
            return TRUE;
    }
    for (u32 i = 0; evolutions != NULL && evolutions[i].method != EVOLUTIONS_END; i++)
    {
        if (evolutions[i].method == EVO_LEVEL && evolutions[i].param <= level && HasType(evolutions[i].targetSpecies, type)
         && LineGetsStabAttack(evolutions[i].targetSpecies, type, minPower, level, badges))
            return TRUE;
    }
    return FALSE;
}

// S6 STAB rule: a damaging move of the type by Lv10, and one with 75+ power by gym 4 (Lv29, 3 badges).
TEST("Monotype: every starter and early wild mon line gets attacks of its type in time")
{
    for (enum Type type = TYPE_NONE + 1; type < NUMBER_OF_MON_TYPES; type++)
    {
        if (!IsValidMonotype(type))
            continue;
        for (u32 i = 0; i < 5; i++)
        {
            enum Species species = i < 3 ? gMonotypeStarters[type][i] : gMonotypeEarlyWildMons[type][i - 3];
            if (!LineGetsStabAttack(species, type, 1, 10, 0) || !LineGetsStabAttack(species, type, 75, 29, 3))
                EXPECT_EQ(species, SPECIES_NONE); // prints the species
        }
    }
}

TEST("No monotype starter is an early wild mon")
{
    for (enum Type starterType = TYPE_NONE + 1; starterType < NUMBER_OF_MON_TYPES; starterType++)
    {
        for (enum Type wildType = TYPE_NONE + 1; wildType < NUMBER_OF_MON_TYPES; wildType++)
        {
            if (!IsValidMonotype(starterType) || !IsValidMonotype(wildType))
                continue;
            for (u32 i = 0; i < 3; i++)
            {
                for (u32 j = 0; j < 2; j++)
                    EXPECT_NE(gMonotypeStarters[starterType][i], gMonotypeEarlyWildMons[wildType][j]);
            }
        }
    }
}

TEST("Monotype: a Pokémon that evolves out of your type goes to the PC, unless it's the last one able to battle")
{
    struct Pokemon *party = gParties[B_TRAINER_PLAYER];
    u32 hp = 0;

    ZeroPlayerPartyMons();
    VarSet(VAR_MONOTYPE, TYPE_GROUND);
    CreatePartyMon(0, SPECIES_NINCADA);
    EXPECT_EQ(GetMonotypeEvolutionResult(0, SPECIES_NINJASK), MONOTYPE_EVO_STAYS_LAST);

    CreatePartyMon(1, SPECIES_DIGLETT);
    EXPECT_EQ(GetMonotypeEvolutionResult(0, SPECIES_NINJASK), MONOTYPE_EVO_TO_PC);
    EXPECT_EQ(GetMonotypeEvolutionResult(1, SPECIES_DUGTRIO), MONOTYPE_EVO_STAYS);

    SetMonData(&party[1], MON_DATA_HP, &hp);
    EXPECT_EQ(GetMonotypeEvolutionResult(0, SPECIES_NINJASK), MONOTYPE_EVO_STAYS_LAST);
}

TEST("Monotype: sending a Pokémon to the PC shifts the evolution loops' party slot bits")
{
    struct Pokemon *party = gParties[B_TRAINER_PLAYER];

    ZeroPlayerPartyMons();
    CreatePartyMon(0, SPECIES_NINJASK);
    CreatePartyMon(1, SPECIES_DIGLETT);
    CreatePartyMon(2, SPECIES_SANDSHREW);
    gTriedEvolving = 1 << 0;
    gLeveledUpInBattle = (1 << 0) | (1 << 2);

    SendPartyMonToPC(0);

    EXPECT_EQ(CalculatePlayerPartyCount(), 2);
    EXPECT_EQ(GetMonData(&party[0], MON_DATA_SPECIES), SPECIES_DIGLETT);
    EXPECT_EQ(GetMonData(&party[1], MON_DATA_SPECIES), SPECIES_SANDSHREW);
    EXPECT_EQ(GetBoxMonDataAt(0, 0, MON_DATA_SPECIES), SPECIES_NINJASK);
    EXPECT_EQ(gTriedEvolving, 0);
    EXPECT_EQ(gLeveledUpInBattle, 1 << 1);
    gTriedEvolving = 0;
    gLeveledUpInBattle = 0;
}

TEST("Monotype: a party Pokémon can't change into a form without your type")
{
    struct Pokemon *mon = &gParties[B_TRAINER_PLAYER][0];
    enum Item plate = ITEM_FLAME_PLATE;

    ZeroPlayerPartyMons();
    CreateMon(mon, SPECIES_ARCEUS_NORMAL, 50, 0, OTID_STRUCT_PLAYER_ID);
    CalculatePlayerPartyCount();
    VarSet(VAR_MONOTYPE, TYPE_NORMAL);
    EXPECT(IsHeldItemBlockedByMonotype(mon, ITEM_FLAME_PLATE));
    EXPECT(!IsHeldItemBlockedByMonotype(mon, ITEM_LEFTOVERS));

    SetMonData(mon, MON_DATA_HELD_ITEM, &plate);
    EXPECT(!TryFormChange(mon, FORM_CHANGE_ITEM_HOLD, B_TRAINER_PLAYER));
    EXPECT_EQ(GetMonData(mon, MON_DATA_SPECIES), SPECIES_ARCEUS_NORMAL);

    VarSet(VAR_MONOTYPE, TYPE_NONE);
    EXPECT(TryFormChange(mon, FORM_CHANGE_ITEM_HOLD, B_TRAINER_PLAYER));
    EXPECT_EQ(GetMonData(mon, MON_DATA_SPECIES), SPECIES_ARCEUS_FIRE);
}

TEST("Monotype: HMs only need the badge")
{
    ZeroPlayerPartyMons();
    RUN_OVERWORLD_SCRIPT(
        givemon SPECIES_CHARMANDER, 5;
        checkfieldmove FIELD_MOVE_CUT, TRUE;
    );
    EXPECT_EQ(gSpecialVar_Result, PARTY_SIZE);
    EXPECT(!PartyHasMonWithSurf());

    FlagSet(FLAG_BADGE01_GET);
    FlagSet(FLAG_BADGE05_GET);
    RUN_OVERWORLD_SCRIPT(
        checkfieldmove FIELD_MOVE_CUT, TRUE;
    );
    EXPECT_EQ(gSpecialVar_Result, 0);
    EXPECT(PartyHasMonWithSurf());
}

TEST("Monotype: Secret Power only needs the Route 111 gift")
{
    ZeroPlayerPartyMons();
    RUN_OVERWORLD_SCRIPT(
        givemon SPECIES_CHARMANDER, 5;
        checkfieldmove FIELD_MOVE_SECRET_POWER;
    );
    EXPECT_EQ(gSpecialVar_Result, PARTY_SIZE);

    FlagSet(FLAG_RECEIVED_SECRET_POWER);
    RUN_OVERWORLD_SCRIPT(
        checkfieldmove FIELD_MOVE_SECRET_POWER;
    );
    EXPECT_EQ(gSpecialVar_Result, 0);
}

TEST("Monotype: TM shops unlock TMs by badge count, and prices follow the tier")
{
    static const u16 sPriceByTier[NUM_BADGES] = {1000, 1000, 2000, 2000, 3000, 3000, 5000, 5000};
    u32 tier = 0;
    for (u32 i = 1; i <= NUM_TECHNICAL_MACHINES; i++)
    {
        while (i > gTMsForSaleByBadges[tier])
            tier++;
        EXPECT_EQ(GetItemPrice(GetTMHMItemId(i)), sPriceByTier[tier]);
    }

    for (u32 badges = 0; badges <= NUM_BADGES; badges++)
    {
        for (u32 flag = FLAG_BADGE01_GET; flag < FLAG_BADGE01_GET + NUM_BADGES; flag++)
        {
            if (flag < FLAG_BADGE01_GET + badges)
                FlagSet(flag);
            else
                FlagClear(flag);
        }
        for (u32 i = 1; i <= NUM_TECHNICAL_MACHINES; i++)
            EXPECT_EQ(IsItemShopCriteriaFulfilled(GetTMHMItemId(i)), i <= gTMsForSaleByBadges[badges]);
    }
}

TEST("Monotype: the relearner teaches egg moves after badge 3, and never tutor moves")
{
    struct BoxPokemon *mon = &gParties[B_TRAINER_PLAYER][0].box;
    ZeroPlayerPartyMons();
    RUN_OVERWORLD_SCRIPT(
        givemon SPECIES_CHARMANDER, 5;
    );
    FlagClear(FLAG_BADGE03_GET);
    EXPECT(!CanBoxMonRelearnMoves(mon, MOVE_RELEARNER_EGG_MOVES));
    FlagSet(FLAG_BADGE03_GET);
    EXPECT(CanBoxMonRelearnMoves(mon, MOVE_RELEARNER_EGG_MOVES));
    EXPECT(!CanBoxMonRelearnMoves(mon, MOVE_RELEARNER_TUTOR_MOVES));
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
