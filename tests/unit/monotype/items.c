// Monotype tests, items and rules that go by the holder's type: the species given a second type for variety get the
// effects of it (BAL-050).
#include "global.h"
#include "test/battle.h"

SINGLE_BATTLE_TEST("Monotype: Black Sludge heals a Pokemon given a second Poison type")
{
    u32 species;

    PARAMETRIZE { species = SPECIES_TANGELA; }
    PARAMETRIZE { species = SPECIES_TANGROWTH; }
    PARAMETRIZE { species = SPECIES_SHELMET; }
    PARAMETRIZE { species = SPECIES_ACCELGOR; }

    GIVEN {
        ASSUME(GetItemHoldEffect(ITEM_BLACK_SLUDGE) == HOLD_EFFECT_BLACK_SLUDGE);
        PLAYER(species) { MaxHP(160); HP(1); Item(ITEM_BLACK_SLUDGE); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN {}
    } SCENE {
        ITEM_POPUP(player, ITEM_BLACK_SLUDGE);
        HP_BAR(player, damage: -10);
    }
}

// A Poison type soaks the spikes up even in Heavy-Duty Boots; any other booted Pokemon leaves them lying.
SINGLE_BATTLE_TEST("Monotype: a second Poison type in Heavy-Duty Boots still soaks up Toxic Spikes")
{
    u32 species;
    bool32 soaks;

    PARAMETRIZE { species = SPECIES_TANGELA; soaks = TRUE; }
    PARAMETRIZE { species = SPECIES_SHELMET; soaks = TRUE; }
    PARAMETRIZE { species = SPECIES_WOBBUFFET; soaks = FALSE; }

    GIVEN {
        ASSUME(GetItemHoldEffect(ITEM_HEAVY_DUTY_BOOTS) == HOLD_EFFECT_HEAVY_DUTY_BOOTS);
        ASSUME(GetMoveEffect(MOVE_TOXIC_SPIKES) == EFFECT_TOXIC_SPIKES);
        PLAYER(SPECIES_WOBBUFFET);
        PLAYER(species) { Item(ITEM_HEAVY_DUTY_BOOTS); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(opponent, MOVE_TOXIC_SPIKES); }
        TURN { SWITCH(player, 1); }
    } SCENE {
        if (soaks)
            MESSAGE("The toxic spikes disappeared from the ground around your side!");
        else
            NOT MESSAGE("The toxic spikes disappeared from the ground around your side!");
    }
}

SINGLE_BATTLE_TEST("Monotype: a Toxic Orb does not poison a second Poison or Steel type")
{
    u32 species, status;

    PARAMETRIZE { species = SPECIES_TANGELA; status = STATUS1_NONE; }
    PARAMETRIZE { species = SPECIES_SHELMET; status = STATUS1_NONE; }
    PARAMETRIZE { species = SPECIES_SANDSHREW; status = STATUS1_NONE; }
    PARAMETRIZE { species = SPECIES_MUDBRAY; status = STATUS1_NONE; }
    PARAMETRIZE { species = SPECIES_PHANPY; status = STATUS1_NONE; }
    PARAMETRIZE { species = SPECIES_FALINKS; status = STATUS1_NONE; }
    PARAMETRIZE { species = SPECIES_WOBBUFFET; status = STATUS1_TOXIC_POISON; }

    GIVEN {
        ASSUME(GetItemHoldEffect(ITEM_TOXIC_ORB) == HOLD_EFFECT_TOXIC_ORB);
        PLAYER(species) { Item(ITEM_TOXIC_ORB); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN {}
    } THEN {
        EXPECT_EQ(player->status1 & STATUS1_PSN_ANY, status);
    }
}

SINGLE_BATTLE_TEST("Monotype: a Flame Orb does not burn a second Fire type")
{
    u32 species, status;

    PARAMETRIZE { species = SPECIES_CUBONE; status = STATUS1_NONE; }
    PARAMETRIZE { species = SPECIES_MAROWAK; status = STATUS1_NONE; }
    PARAMETRIZE { species = SPECIES_SNUBBULL; status = STATUS1_NONE; }
    PARAMETRIZE { species = SPECIES_GRANBULL; status = STATUS1_NONE; }
    PARAMETRIZE { species = SPECIES_WOBBUFFET; status = STATUS1_BURN; }

    GIVEN {
        ASSUME(GetItemHoldEffect(ITEM_FLAME_ORB) == HOLD_EFFECT_FLAME_ORB);
        PLAYER(species) { Item(ITEM_FLAME_ORB); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN {}
    } THEN {
        EXPECT_EQ(player->status1 & STATUS1_BURN, status);
    }
}

SINGLE_BATTLE_TEST("Monotype: hail does not hurt a second Ice type")
{
    u32 species;

    PARAMETRIZE { species = SPECIES_KRABBY; }
    PARAMETRIZE { species = SPECIES_REMORAID; }
    PARAMETRIZE { species = SPECIES_BUIZEL; }
    PARAMETRIZE { species = SPECIES_ARROKUDA; }
    PARAMETRIZE { species = SPECIES_FINIZEN; }
    PARAMETRIZE { species = SPECIES_FINNEON; }

    GIVEN {
        ASSUME(GetMoveWeatherType(MOVE_HAIL) == BATTLE_WEATHER_HAIL);
        PLAYER(species);
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(opponent, MOVE_HAIL); }
    } THEN {
        EXPECT_EQ(player->hp, player->maxHP);
        EXPECT_LT(opponent->hp, opponent->maxHP);
    }
}

// Tropius gave up Flying for Dragon, so what only reaches a grounded Pokemon reaches it: a Ground move with no help from
// a Ring Target, and Toxic Spikes, which Heavy-Duty Boots now keep it safe from.
SINGLE_BATTLE_TEST("Monotype: Tropius stands on the ground")
{
    u32 item, status;

    PARAMETRIZE { item = ITEM_NONE; status = STATUS1_POISON; }
    PARAMETRIZE { item = ITEM_HEAVY_DUTY_BOOTS; status = STATUS1_NONE; }

    GIVEN {
        PLAYER(SPECIES_WOBBUFFET);
        PLAYER(SPECIES_TROPIUS) { Item(item); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(opponent, MOVE_TOXIC_SPIKES); }
        TURN { SWITCH(player, 1); }
        TURN { MOVE(opponent, MOVE_MUD_SLAP); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_MUD_SLAP, opponent); // a Flying Tropius would get none
        HP_BAR(player);
    } THEN {
        EXPECT_EQ(player->status1 & STATUS1_PSN_ANY, status);
    }
}

// Falinks is the one line whose second Steel type is what keeps the sand off: the others are Ground already.
SINGLE_BATTLE_TEST("Monotype: a sandstorm does not hurt Falinks, part Steel now")
{
    GIVEN {
        PLAYER(SPECIES_FALINKS);
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(opponent, MOVE_SANDSTORM); }
    } THEN {
        EXPECT_EQ(player->hp, player->maxHP);
        EXPECT_LT(opponent->hp, opponent->maxHP);
    }
}

// A third of the catch rate at full HP, times 3.5 from a Net Ball on a Water or Bug type.
WILD_BATTLE_TEST("Monotype: a Net Ball gets its bonus on a second Bug type, and still on a Water type given another")
{
    u32 species, recordedOdds;

    PARAMETRIZE { species = SPECIES_ZANGOOSE; }
    PARAMETRIZE { species = SPECIES_KRABBY; }

    GIVEN {
        ASSUME(GetItemBattleUsage(ITEM_NET_BALL) == EFFECT_ITEM_THROW_BALL);
        VAR_SET(VAR_MONOTYPE, TYPE_NONE);
        WITH_CONFIG(B_LOW_LEVEL_CATCH_BONUS, GEN_7);
        WITH_CONFIG(B_MISSING_BADGE_CATCH_MALUS, GEN_7);
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(species) { Level(30); }
    } WHEN {
        TURN { USE_ITEM(player, ITEM_NET_BALL); }
    } SCENE {
        CATCHING_CHANCE(&recordedOdds);
    } THEN {
        EXPECT_EQ(recordedOdds, gSpeciesInfo[species].catchRate / 3 * 350 / 100);
    }
}

// Glare, which no type is immune to by the type chart: only the Electric type's own immunity stops it.
SINGLE_BATTLE_TEST("Monotype: a second Electric type cannot be paralysed")
{
    u32 species, status;

    PARAMETRIZE { species = SPECIES_PORYGON; status = STATUS1_NONE; }
    PARAMETRIZE { species = SPECIES_KLINK; status = STATUS1_NONE; }
    PARAMETRIZE { species = SPECIES_ELGYEM; status = STATUS1_NONE; }
    PARAMETRIZE { species = SPECIES_WOBBUFFET; status = STATUS1_PARALYSIS; }

    GIVEN {
        ASSUME(GetMoveNonVolatileStatus(MOVE_GLARE) == MOVE_EFFECT_PARALYSIS);
        PLAYER(species);
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(opponent, MOVE_GLARE); }
    } THEN {
        EXPECT_EQ(player->status1 & STATUS1_PARALYSIS, status);
    }
}
