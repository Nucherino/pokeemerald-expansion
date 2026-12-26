#include "global.h"
#include "battle.h"
#include "battle_interface.h"
#include "sprite.h"
#include "monotype_marks.h"

// Monotype (UI-025): the Mega trigger is a small DNA mark that names no button, so a START MEGA tab stands on it
// for as long as it shows. The mark gets its colours on START as before.

// From the trigger's centre to the tab's: the tab's 28x23 art lies in the sprite's top left corner. On top of the
// mark; a double battle's second Pokémon has its partner's health box there, so its tab stands to the mark's left.
#define MEGA_TAB_X       -4
#define MEGA_TAB_Y       -21
#define MEGA_TAB_SIDE_X  -26
#define MEGA_TAB_SIDE_Y  -2

static const u8 sMegaTabGfx[] = INCGFX_U8("graphics/battle_interface/mega_tab.png", ".4bpp"); // dev_scripts/monotype_mega_tab_gfx.py

static const struct SpriteSheet sSpriteSheet_MegaTab = {sMegaTabGfx, sizeof(sMegaTabGfx), MONOTYPE_MEGA_TAB_TAG};

static const struct OamData sOamData_MegaTab =
{
    .shape = SPRITE_SHAPE(32x32),
    .size = SPRITE_SIZE(32x32),
    .priority = 2,
};

static void SpriteCB_MegaTab(struct Sprite *sprite);

static const struct SpriteTemplate sSpriteTemplate_MegaTab =
{
    .tileTag = MONOTYPE_MEGA_TAB_TAG,
    .paletteTag = TAG_NONE, // the move menu's tabs' palette, set when it is made
    .oam = &sOamData_MegaTab,
    .callback = SpriteCB_MegaTab,
};

static EWRAM_DATA u8 sMegaTabSpriteId = 0;

u32 MonotypeMegaTabSpriteId(void)
{
    if (sMegaTabSpriteId < MAX_SPRITES && gSprites[sMegaTabSpriteId].inUse && gSprites[sMegaTabSpriteId].callback == SpriteCB_MegaTab)
        return sMegaTabSpriteId;
    return MAX_SPRITES;
}

// The tab goes where the trigger goes: it slides out with it, and bobs with the health box.
static void SpriteCB_MegaTab(struct Sprite *sprite)
{
    u32 triggerId = gBattleStruct->gimmick.triggerSpriteId;

    if (triggerId >= MAX_SPRITES || !gSprites[triggerId].inUse
     || gBattleStruct->gimmick.usableGimmick[gSprites[triggerId].data[0]] != GIMMICK_MEGA) // data[0]: its battler
    {
        MonotypeMegaTabDestroy();
        return;
    }

    const struct Sprite *trigger = &gSprites[triggerId];
    bool32 beside = GetBattlerPosition(trigger->data[0]) == B_POSITION_PLAYER_RIGHT;

    sprite->x = trigger->x + (beside ? MEGA_TAB_SIDE_X : MEGA_TAB_X);
    sprite->y = trigger->y + (beside ? MEGA_TAB_SIDE_Y : MEGA_TAB_Y);
    sprite->y2 = trigger->y2;
    sprite->oam.priority = trigger->oam.priority;
    sprite->invisible = trigger->invisible;
}

// Called when the trigger is made (CreateGimmickTriggerSprite): a tab for the Mega trigger, no other.
void MonotypeMegaTabShow(enum BattlerId battler)
{
    if (gBattleStruct->gimmick.usableGimmick[battler] != GIMMICK_MEGA)
    {
        MonotypeMegaTabDestroy();
        return;
    }

    if (MonotypeMegaTabSpriteId() == MAX_SPRITES)
    {
        u32 palette = LoadAbilityPopUpPalette();

        if (GetSpriteTileStartByTag(MONOTYPE_MEGA_TAB_TAG) == 0xFFFF)
            LoadSpriteSheet(&sSpriteSheet_MegaTab);
        sMegaTabSpriteId = CreateSprite(&sSpriteTemplate_MegaTab, 0, 0, 0);
        if (sMegaTabSpriteId == MAX_SPRITES)
            return;
        gSprites[sMegaTabSpriteId].oam.paletteNum = palette;
    }
    SpriteCB_MegaTab(&gSprites[sMegaTabSpriteId]);
}

void MonotypeMegaTabDestroy(void)
{
    u32 spriteId = MonotypeMegaTabSpriteId();

    if (spriteId == MAX_SPRITES)
        return;
    DestroySprite(&gSprites[spriteId]);
    FreeSpriteTilesByTag(MONOTYPE_MEGA_TAB_TAG);
    TryFreeAbilityPopUpPalette();
    sMegaTabSpriteId = MAX_SPRITES;
}
