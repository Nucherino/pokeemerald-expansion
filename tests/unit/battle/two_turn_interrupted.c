#include "global.h"
#include "test/battle.h"

// A two-turn move stopped on its second turn (a flinch here; confusion and sleep take the same path) must start
// over the next time: charge, then hit. It used to keep its charge, hit at once, and then lock the user into
// "used -!" for the rest of the battle.
SINGLE_BATTLE_TEST("Two-turn moves charge again after their second turn is stopped")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET) { Speed(10); }
        OPPONENT(SPECIES_WOBBUFFET) { Speed(20); }
        OPPONENT(SPECIES_WYNAUT) { Speed(20); }
    } WHEN {
        TURN { SWITCH(opponent, 1); MOVE(player, MOVE_SKY_ATTACK); }
        TURN { MOVE(opponent, MOVE_FAKE_OUT); SKIP_TURN(player); }
        TURN { MOVE(opponent, MOVE_CELEBRATE); MOVE(player, MOVE_SKY_ATTACK); }
        TURN { MOVE(opponent, MOVE_CELEBRATE); SKIP_TURN(player); }
        TURN { MOVE(opponent, MOVE_CELEBRATE); MOVE(player, MOVE_CELEBRATE); }
    } SCENE {
        MESSAGE("Wobbuffet became cloaked in a harsh light!");
        MESSAGE("Wobbuffet flinched and couldn't move!");
        MESSAGE("Wobbuffet became cloaked in a harsh light!");
        ANIMATION(ANIM_TYPE_MOVE, MOVE_SKY_ATTACK, player);
        HP_BAR(opponent);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_CELEBRATE, player);
    }
}
