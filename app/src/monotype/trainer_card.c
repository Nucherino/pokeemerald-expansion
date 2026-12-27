#include "global.h"
#include "bg.h"
#include "event_data.h"
#include "international_string_util.h"
#include "menu.h"
#include "monotype.h"
#include "palette.h"
#include "string_util.h"
#include "text.h"
#include "window.h"
#include "constants/rgb.h"

// The Trainer Card's Badge row (UI-022, the owner's pick): an empty slot shows its Gym's type in place of the faint
// number, and the label counts the Badges won. Both are drawn in a window of their own over the card.

// The window of trainer_card.c's template, from its top left corner on the screen.
#define WINDOW_X  24
#define WINDOW_Y  112
#define SLOT_X(i) (31 + 24 * (i) - WINDOW_X)
#define SLOT_Y    (121 - WINDOW_Y)
#define SLOT_WIDTH  18
#define SLOT_HEIGHT 16
#define COUNT_X   (72 - WINDOW_X)
#define COUNT_Y   (114 - WINDOW_Y)

// The title, in the card's text window.
#define TITLE_RIGHT 208
#define TITLE_Y     100

// badge_slots.png (dev_scripts/monotype_card_gfx.py): a chip per Gym, 16 rows each, then "012345678/" in 8x8 cells.
#define SHEET_WIDTH     24
#define SHEET_HEIGHT    160
#define SHEET_GLYPHS_Y  (NUM_BADGES * SLOT_HEIGHT)
#define GLYPH_SLASH     9

enum
{
    INK_WHITE = 1,
    INK_GYM,                        // one per Gym, in order
    INK_LABEL = INK_GYM + NUM_BADGES,
    INK_COUNT,
};

static const u32 sBadgeSlots_Gfx[] = INCGFX_U32("graphics/trainer_card/badge_slots.png", ".4bpp");

// Takes the slot's frame and number off the card where no Badge is: the plain band left of the slot stands there.
void ClearMonotypeBadgeSlots(u16 *frontTilemap, const u8 *badges)
{
    for (u32 i = 0; i < NUM_BADGES; i++)
    {
        if (badges[i])
            continue;
        for (u32 row = 15; row <= 16; row++)
        {
            u16 *line = &frontTilemap[30 * row];
            line[4 + 3 * i] = line[5 + 3 * i] = line[3 + 3 * i];
        }
    }
}

// "Fire Master" at the right of the Badge label: what the Badges make of the team's aura in battle (aura.c).
void PrintMonotypeAuraTitle(u32 windowId, const u8 *colors)
{
    u8 title[24];
    u32 type = VarGet(VAR_MONOTYPE);

    if (!MONOTYPE_TEAM_RIM || GetMonotypeRimColorOfType(type) == RGB_BLACK)
        return;
    BufferMonotypeAuraTitle(title, type, GetMonotypeAuraStage());
    AddTextPrinterParameterized3(windowId, FONT_SMALL, GetStringRightAlignXOffset(FONT_SMALL, title, TITLE_RIGHT), TITLE_Y,
                                 colors, TEXT_SKIP_DRAW, title);
}

// Seven parts of the type's colour and three of the band behind it.
static u16 ChipColor(u32 type, u16 band)
{
    u32 color = MonotypeTypeColor(type), out = 0;

    for (u32 i = 0; i < 15; i += 5)
        out |= (((color >> i) & 31) * 7 + ((band >> i) & 31) * 3 + 5) / 10 << i;
    return out;
}

static void DrawGlyph(u32 windowId, u32 glyph, u32 place)
{
    BlitBitmapRectToWindow(windowId, (const u8 *)sBadgeSlots_Gfx, 8 * (glyph % 3), SHEET_GLYPHS_Y + 8 * (glyph / 3),
                           SHEET_WIDTH, SHEET_HEIGHT, COUNT_X + 7 * place, COUNT_Y, 7, 6);
}

// After the card's own palettes, and before the won Badges go on the same background.
void DrawMonotypeBadgeSlots(u32 windowId, const u8 *badges)
{
    u32 won = 0;
    u16 colors[INK_COUNT] = {0};
    u16 band = gPlttBufferUnfaded[BG_PLTT_ID(0) + 11];

    colors[INK_WHITE] = RGB_WHITE;
    colors[INK_LABEL] = gPlttBufferUnfaded[BG_PLTT_ID(0) + 6]; // as the word BADGES
    FillWindowPixelBuffer(windowId, PIXEL_FILL(0));
    for (u32 i = 0; i < NUM_BADGES; i++)
    {
        colors[INK_GYM + i] = ChipColor(gMonotypeGymTypes[i], band);
        if (badges[i])
            won++;
        else
            BlitBitmapRectToWindow(windowId, (const u8 *)sBadgeSlots_Gfx, 0, SLOT_HEIGHT * i, SHEET_WIDTH, SHEET_HEIGHT,
                                   SLOT_X(i), SLOT_Y, SLOT_WIDTH, SLOT_HEIGHT);
    }
    DrawGlyph(windowId, won, 0);
    DrawGlyph(windowId, GLYPH_SLASH, 1);
    DrawGlyph(windowId, NUM_BADGES, 2);
    LoadPalette(colors, BG_PLTT_ID(GetWindowAttribute(windowId, WINDOW_PALETTE_NUM)), sizeof(colors));
    PutWindowTilemap(windowId);
    CopyWindowToVram(windowId, COPYWIN_GFX);
}
