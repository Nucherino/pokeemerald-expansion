#include "global.h"
#include "monotype.h"
#include "test/battle.h"

// Monotype (TXT-025): the mentor's practice fight after the second trial (src/monotype/practice.c).

WILD_BATTLE_TEST("Monotype practice: without a Mega Evolution the foe holds on through the first turn, and the mentor calls out")
{
    GIVEN {
        gMonotypePracticeBattle = TRUE;
        PLAYER(SPECIES_PIDGEOT) { Level(50); Item(ITEM_PIDGEOTITE); Speed(100); }
        OPPONENT(SPECIES_ODDISH) { Level(45); HP(2); Speed(1); }
    } WHEN {
        TURN { MOVE(player, MOVE_AIR_SLASH); }
        TURN { MOVE(player, MOVE_AIR_SLASH, gimmick: GIMMICK_MEGA); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_AIR_SLASH, player);
        MESSAGE("Your mentor: “Press START when you pick your move!”");
        ANIMATION(ANIM_TYPE_GENERAL, B_ANIM_MEGA_EVOLUTION, player);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_AIR_SLASH, player);
        HP_BAR(opponent, hp: 0);
        NOT EXPERIENCE_BAR(player); // nothing is gained
    } THEN {
        gMonotypePracticeBattle = FALSE;
    }
}

WILD_BATTLE_TEST("Monotype practice: a Mega Evolution on the first turn fells the foe, with no reminder and no experience")
{
    GIVEN {
        gMonotypePracticeBattle = TRUE;
        PLAYER(SPECIES_PIDGEOT) { Level(50); Item(ITEM_PIDGEOTITE); }
        OPPONENT(SPECIES_ODDISH) { Level(45); HP(2); }
    } WHEN {
        TURN { MOVE(player, MOVE_AIR_SLASH, gimmick: GIMMICK_MEGA); }
    } SCENE {
        ANIMATION(ANIM_TYPE_GENERAL, B_ANIM_MEGA_EVOLUTION, player);
        HP_BAR(opponent, hp: 0);
        NONE_OF {
            MESSAGE("Your mentor: “Press START when you pick your move!”");
            EXPERIENCE_BAR(player);
        }
    } THEN {
        gMonotypePracticeBattle = FALSE;
    }
}

WILD_BATTLE_TEST("Monotype practice: losing it says nothing of blacking out or money")
{
    GIVEN {
        gMonotypePracticeBattle = TRUE;
        PLAYER(SPECIES_PIDGEOT) { HP(1); Speed(1); }
        OPPONENT(SPECIES_ODDISH) { Speed(100); }
    } WHEN {
        TURN { MOVE(opponent, MOVE_TACKLE); }
    } SCENE {
        HP_BAR(player, hp: 0);
        NOT MESSAGE("You have no more Pokémon that can fight!");
    } THEN {
        gMonotypePracticeBattle = FALSE;
    }
}
