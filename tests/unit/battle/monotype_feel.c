#include "global.h"
#include "monotype.h"
#include "test/battle.h"
#include "constants/songs.h"

// The hack's three beats (monotype/feel.c): what a test can see of them is that they were asked for.

SINGLE_BATTLE_TEST("Monotype: only the player's super effective hit jolts the screen, once a move")
{
    enum Move playerMove, foeMove;
    u32 jolts;

    PARAMETRIZE { playerMove = MOVE_THUNDERBOLT; foeMove = MOVE_CELEBRATE; jolts = 1; }
    PARAMETRIZE { playerMove = MOVE_SCRATCH; foeMove = MOVE_CELEBRATE; jolts = 0; }    // neutral
    PARAMETRIZE { playerMove = MOVE_CELEBRATE; foeMove = MOVE_THUNDERBOLT; jolts = 0; } // the foe's own
    PARAMETRIZE { playerMove = MOVE_ARM_THRUST; foeMove = MOVE_CELEBRATE; jolts = 0; } // not very effective
    PARAMETRIZE { playerMove = MOVE_ROCK_BLAST; foeMove = MOVE_CELEBRATE; jolts = 1; } // every strike is super effective
    FORCE_MOVE_ANIM(TRUE);
    GIVEN {
        PLAYER(SPECIES_GYARADOS);
        OPPONENT(SPECIES_GYARADOS) { HP(9999); MaxHP(9999); }
    } WHEN {
        TURN { MOVE(player, playerMove); MOVE(opponent, foeMove); }
    } SCENE {
    } THEN {
        FORCE_MOVE_ANIM(FALSE);
        EXPECT_EQ(gMonotypeFeel.jolts, jolts);
        EXPECT_EQ(gBattle_BG3_X, 0); // the field and the Pokemon are back where they were
        EXPECT_EQ(gSprites[gBattlerSpriteIds[0]].x2, 0);
        EXPECT_EQ(gSprites[gBattlerSpriteIds[1]].x2, 0);
    }
}

// The test's own opponent is of the Rival class; trainer 3 is nobody in particular.
#define ROUTE_TRAINER 3

AI_SINGLE_BATTLE_TEST("Monotype: a boss's last Pokemon changes the music, a route trainer's does not")
{
    u32 trainer, foes, song;

    PARAMETRIZE { trainer = 0; foes = 2; song = MUS_VS_ELITE_FOUR; }
    PARAMETRIZE { trainer = 0; foes = 3; song = 0; } // two left
    PARAMETRIZE { trainer = ROUTE_TRAINER; foes = 2; song = 0; }
    GIVEN {
        if (trainer != 0)
            gBattleTestRunnerState->data.recordedBattle.opponentA = trainer;
        AI_FLAGS(AI_FLAG_CHECK_BAD_MOVE);
        PLAYER(SPECIES_WOBBUFFET);
        for (u32 i = 0; i < foes; i++)
            OPPONENT(SPECIES_WOBBUFFET) { HP(1); Moves(MOVE_CELEBRATE); }
    } WHEN {
        TURN { MOVE(player, MOVE_SCRATCH); EXPECT_SEND_OUT(opponent, foes - 1); } // the AI takes the last
    } SCENE {
    } THEN {
        EXPECT_EQ(gMonotypeFeel.lastStandSong, song);
    }
}

AI_DOUBLE_BATTLE_TEST("Monotype: in a double battle the music changes when a boss has one Pokemon left, already out")
{
    GIVEN {
        AI_FLAGS(AI_FLAG_CHECK_BAD_MOVE);
        PLAYER(SPECIES_WOBBUFFET);
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WOBBUFFET) { HP(1); Moves(MOVE_CELEBRATE); }
        OPPONENT(SPECIES_WOBBUFFET) { Moves(MOVE_CELEBRATE); }
    } WHEN {
        TURN { MOVE(playerLeft, MOVE_SCRATCH, target: opponentLeft); }
    } SCENE {
    } THEN {
        EXPECT_EQ(gMonotypeFeel.lastStandSong, MUS_VS_ELITE_FOUR);
    }
}

AI_SINGLE_BATTLE_TEST("Monotype: with BATTLE SCENE off there is no jolt and no new music")
{
    GIVEN {
        gBattleTestRunnerState->data.recordedBattle.battleScene = TRUE; // TRUE is "off"
        AI_FLAGS(AI_FLAG_CHECK_BAD_MOVE);
        PLAYER(SPECIES_GYARADOS);
        OPPONENT(SPECIES_GYARADOS) { HP(1); Moves(MOVE_CELEBRATE); }
        OPPONENT(SPECIES_WOBBUFFET) { Moves(MOVE_CELEBRATE); }
    } WHEN {
        TURN { MOVE(player, MOVE_THUNDERBOLT); EXPECT_SEND_OUT(opponent, 1); }
    } SCENE {
    } THEN {
        EXPECT_EQ(gMonotypeFeel.jolts, 0);
        EXPECT_EQ(gMonotypeFeel.lastStandSong, 0);
    }
}
