#include "global.h"
#include "battle_anim.h"
#include "monotype.h"
#include "constants/battle_anim.h"
#include "test/battle.h"

// The hack's own Mega Evolution (monotype/mega_anim.c) moves, scales and hides what is on the field: all of it is as
// it was when the battle goes on. (Its colours cannot be checked here: the battle is fading out by then.) Both Pokemon at the left Mega Evolve, one from either side.
DOUBLE_BATTLE_TEST("Monotype: the Mega Evolution animation leaves the field as it was")
{
    FORCE_MOVE_ANIM(TRUE);
    GIVEN {
        PLAYER(SPECIES_VENUSAUR) { Item(ITEM_VENUSAURITE); }
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_METAGROSS) { Item(ITEM_METAGROSSITE); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(playerLeft, MOVE_LEER, gimmick: GIMMICK_MEGA); MOVE(opponentLeft, MOVE_LEER, gimmick: GIMMICK_MEGA); }
    } SCENE {
        ANIMATION(ANIM_TYPE_GENERAL, B_ANIM_MEGA_EVOLUTION, playerLeft);
        ANIMATION(ANIM_TYPE_GENERAL, B_ANIM_MEGA_EVOLUTION, opponentLeft);
    } THEN {
        FORCE_MOVE_ANIM(FALSE);
        EXPECT_EQ(playerLeft->species, SPECIES_VENUSAUR_MEGA);
        EXPECT_EQ(opponentLeft->species, SPECIES_METAGROSS_MEGA);
        EXPECT_EQ(gLoadFail, FALSE);
        EXPECT_EQ(gMonotypeFeel.megaBeats, 1); // the player's Mega Evolution alone has the thud
        EXPECT_EQ(GetSpriteTileStartByTag(ANIM_TAG_MEGA_SYMBOL), 0xFFFF);
        EXPECT_EQ(gBattle_BG3_X, 0);
        EXPECT_EQ(gBattle_BG3_Y, 0);
        for (u32 battler = 0; battler < MAX_BATTLERS_COUNT; battler++)
        {
            struct Sprite *sprite = &gSprites[gBattlerSpriteIds[battler]];

            EXPECT_EQ((u32)sprite->invisible, FALSE);
            EXPECT_EQ(sprite->x2, 0);
            EXPECT_EQ(sprite->y2, 0);
            EXPECT_EQ((u32)sprite->oam.affineMode, ST_OAM_AFFINE_NORMAL);
            EXPECT_EQ(gOamMatrices[sprite->oam.matrixNum].d, 0x100);
        }
    }
}
