// What a screen shows of a TM: its type in a box of the type's colour, and who in the party can learn it. The TM shop
// (src/shop.c) and the Bag's TM pocket (src/item_menu.c) share it.
#include "global.h"
#include "battle_main.h"
#include "menu.h"
#include "monotype.h"
#include "palette.h"
#include "party_menu.h"
#include "pokemon.h"
#include "pokemon_icon.h"
#include "sprite.h"
#include "text.h"
#include "util.h"
#include "window.h"
#include "constants/rgb.h"

// The Bag's party: two rows of three where its picture was, above the description.
#define ICON_LEFT       20
#define ICON_TOP        54
#define ICON_STEP_X     36
#define ICON_STEP_Y     30
#define TAG_PALE_ICON   57000 // plus the slot's number

bool32 CanMonotypeLearnTm(struct Pokemon *mon, enum Move move)
{
    enum Species species = GetMonData(mon, MON_DATA_SPECIES);

    return species != SPECIES_NONE && !GetMonData(mon, MON_DATA_IS_EGG) && CanLearnTeachableMove(species, move) && !MonKnowsMove(mon, move);
}

// Draws the type's name on a box of its colour and returns the box's width. `palette` is the window's, `fill` the first
// of two entries in it that are free for the box, `white` the entry that is white.
u32 DrawMonotypeTypeBox(u32 windowId, u32 type, u32 x, u32 y, u32 palette, u32 fill, u32 white)
{
    u16 colors[2] = {MonotypeTypeColor(type), MonotypeDexShade(MonotypeTypeColor(type), 0, 12)};
    u8 ink[3] = {TEXT_COLOR_TRANSPARENT, white, fill + 1};
    const u8 *name = gTypesInfo[type].name;
    u32 width = GetStringWidth(FONT_SMALL_NARROW, name, 0) + 8;

    LoadPalette(colors, BG_PLTT_ID(palette) + fill, sizeof(colors));
    FillWindowPixelRect(windowId, PIXEL_FILL(fill), x + 1, y, width - 2, 12);
    FillWindowPixelRect(windowId, PIXEL_FILL(fill), x, y + 1, width, 10);
    AddTextPrinterParameterized4(windowId, FONT_SMALL_NARROW, x + 4, y, 0, 0, ink, TEXT_SKIP_DRAW, name);
    return width;
}

void HideMonotypeTmLearners(u8 *spriteIds)
{
    for (u32 i = 0; i < PARTY_SIZE; i++)
    {
        if (spriteIds[i] != SPRITE_NONE)
            FreeAndDestroyMonIconSprite(&gSprites[spriteIds[i]]);
        spriteIds[i] = SPRITE_NONE;
        FreeSpritePaletteByTag(TAG_PALE_ICON + i);
    }
    FreeMonIconPalettes();
}

static u8 CreateLearnerIcon(struct Pokemon *mon, u32 slot)
{
    enum Species species = GetMonData(mon, MON_DATA_SPECIES_OR_EGG);
    u32 personality = GetMonData(mon, MON_DATA_PERSONALITY);

    if (species == SPECIES_EGG)
        LoadMonIconPalette(species);
    else
        LoadMonIconPalettePersonality(species, personality);
    return CreateMonIcon(species, SpriteCallbackDummy, ICON_LEFT + slot % 3 * ICON_STEP_X, ICON_TOP + slot / 3 * ICON_STEP_Y, 0, personality);
}

// The whole party: in colour who can learn the move, washed out who can't (or knows it). FALSE with an empty party.
bool32 ShowMonotypeTmLearners(u8 *spriteIds, enum Move move)
{
    bool32 any = FALSE;

    HideMonotypeTmLearners(spriteIds);
    // The washed-out ones first: each needs its own colours only until they are paled, so the palettes don't run out.
    for (u32 lit = 0; lit < 2; lit++)
    {
        for (u32 i = 0; i < PARTY_SIZE; i++)
        {
            struct Pokemon *mon = &gParties[B_TRAINER_PLAYER][i];
            u16 colors[16];
            struct SpritePalette pale = {colors, TAG_PALE_ICON + i};
            struct Sprite *sprite;

            if (GetMonData(mon, MON_DATA_SPECIES) == SPECIES_NONE || CanMonotypeLearnTm(mon, move) != lit)
                continue;
            any = TRUE;
            spriteIds[i] = CreateLearnerIcon(mon, i);
            if (lit)
                continue;
            sprite = &gSprites[spriteIds[i]];
            CpuCopy16(&gPlttBufferUnfaded[OBJ_PLTT_ID(sprite->oam.paletteNum)], colors, sizeof(colors));
            TintPalette_GrayScale(colors, ARRAY_COUNT(colors));
            for (u32 c = 0; c < ARRAY_COUNT(colors); c++)
                colors[c] = MonotypeDexShade(colors[c], 18, 0);
            FreeMonIconPalettes();
            sprite->oam.paletteNum = LoadSpritePalette(&pale);
        }
    }
    return any;
}
