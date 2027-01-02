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

// The Trainer Card's Badges. Up to eight stand in one row (UI-022, the owner's pick): an empty slot shows its Gym's type
// in place of the faint number, and the label counts the Badges won. With more Gyms (UI-034, the owner's pick: drawing
// B3a of agents/work/ideas-1/trainer-card/) Hoenn's eight keep their row and the others fill a second one, with the seal
// marks at its left. All but the won Badges is drawn in a window of its own over the card.

#define ROW_PLACES  8
#define TWO_ROWS    (NUM_BADGES > ROW_PLACES)

#define CHIP_WIDTH  18

// The two-row card's second window half and what stands left of it, on the screen.
#define SECOND_ROW  15 // tiles
#define SEALS_WORD_X 37
#define SEALS_Y     126
#define SEALS_RIGHT 64 // the last mark's place; the others end there
#define SEAL_PLACES 6

// The title, in the card's text window.
#define TITLE_RIGHT 208
#define TITLE_Y     100
#define HEADER_X    120
#define HEADER_Y    9
#define HEADER_WIDTH 96

// badge_slots.png (dev_scripts/monotype_card_gfx.py draws it, and says what lies where).
#define SHEET_WIDTH     40
#define SHEET_HEIGHT    160
#define SHEET_RIGHT     24
#define SHEET_SEAL_Y    48
#define SHEET_DISC_Y    56
#define SHEET_NUMBER_Y  72
#define SHEET_WORD_Y    152
#define GLYPH_SLASH     10

enum
{
    INK_WHITE = 1,                  // to INK_DISC_NUMBER: the sheet's own
    INK_LABEL,
    INK_ACCENT,
    INK_DISC,
    INK_DISC_EDGE,
    INK_DISC_NUMBER,
    INK_CHIP,                       // one for each place of a row, from the left
    INK_COUNT = INK_CHIP + ROW_PLACES,
};
STATIC_ASSERT(INK_COUNT <= 16, TheCardsInksFitAPalette);

static const u32 sBadgeSlots_Gfx[] = INCGFX_U32("graphics/trainer_card/badge_slots.png", ".4bpp");

// shortcut: in monotype.h once a ticket may change it; until then the callers declare them too.
struct Coords8 GetMonotypeCardPlace(const u16 *flags, u32 count, u32 badge);
u8 *BufferMonotypeBadgeCount(u8 *dest, u32 count);

// Hoenn's own eight have the first row.
static bool32 IsHoennBadge(u16 flag)
{
    return flag >= FLAG_BADGE01_GET && flag <= FLAG_BADGE08_GET;
}

// Where a Badge stands on the card, in tiles: its top left corner, two by two. `flags` is the list of `count` Badges in
// road order (gBadgeFlags). A Gym put between two others moves none of Hoenn's Badges.
struct Coords8 GetMonotypeCardPlace(const u16 *flags, u32 count, u32 badge)
{
    bool32 first = count <= ROW_PLACES || IsHoennBadge(flags[badge]);
    u32 before = 0;

    if (count <= ROW_PLACES)
        return (struct Coords8){4 + 3 * badge, 15};
    for (u32 i = 0; i < badge; i++)
        before += IsHoennBadge(flags[i]) == first;
    return first ? (struct Coords8){4 + 3 * before, 13} : (struct Coords8){10 + 3 * before, 16};
}

// Every screen's count of Badges: one or two figures. Returns the end, as ConvertIntToDecimalStringN does.
u8 *BufferMonotypeBadgeCount(u8 *dest, u32 count)
{
    return ConvertIntToDecimalStringN(dest, count, STR_CONV_MODE_LEFT_ALIGN, 2);
}

// One row: takes the slot's frame and number off the card where no Badge is (the plain band left of the slot stands
// there). Two rows: the card has no frames, and a won Badge gets one.
void ClearMonotypeBadgeSlots(u16 *frontTilemap, const u8 *badges)
{
    static const u16 sFrame[] = {0x415, 0x015, 0xC15, 0x815}; // one corner, turned over

    for (u32 i = 0; i < NUM_BADGES; i++)
    {
        struct Coords8 place = GetMonotypeCardPlace(gBadgeFlags, NUM_BADGES, i);
        bool32 won = badges[i] != 0;

        if (won != TWO_ROWS)
            continue;
        for (u32 row = 0; row < 2; row++)
        {
            u16 *slot = &frontTilemap[30 * (place.y + row) + place.x];

            slot[0] = TWO_ROWS ? sFrame[2 * row] : slot[-1];
            slot[1] = TWO_ROWS ? sFrame[2 * row + 1] : slot[-1];
        }
    }
}

// "Fire Master": what the Badges make of the team's aura in battle (aura.c). At the right of the Badge label, or in the
// header of the card with two rows, which has no ID number there.
void PrintMonotypeAuraTitle(u32 windowId, const u8 *colors)
{
    u8 title[24];
    u32 type = VarGet(VAR_MONOTYPE);

    if (!MONOTYPE_TEAM_RIM || GetMonotypeRimColorOfType(type) == RGB_BLACK)
        return;
    BufferMonotypeAuraTitle(title, type, GetMonotypeAuraStage());
    if (TWO_ROWS)
        AddTextPrinterParameterized3(windowId, FONT_NORMAL, HEADER_X + GetStringCenterAlignXOffset(FONT_NORMAL, title, HEADER_WIDTH),
                                     HEADER_Y, colors, TEXT_SKIP_DRAW, title);
    else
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

// A piece of the sheet; `x` and `y` are on the screen.
static void DrawPiece(u32 windowId, u32 sheetX, u32 sheetY, u32 x, u32 y, u32 width, u32 height)
{
    BlitBitmapRectToWindow(windowId, (const u8 *)sBadgeSlots_Gfx, sheetX, sheetY, SHEET_WIDTH, SHEET_HEIGHT,
                           x - 8 * GetWindowAttribute(windowId, WINDOW_TILEMAP_LEFT),
                           y - 8 * GetWindowAttribute(windowId, WINDOW_TILEMAP_TOP), width, height);
}

static void DrawChip(u32 windowId, u32 type, u32 ink, struct Coords8 place)
{
    u32 height = TWO_ROWS ? 14 : 16;
    u32 left = 8 * (place.x - GetWindowAttribute(windowId, WINDOW_TILEMAP_LEFT)) - 1;
    u32 top = 8 * (place.y - GetWindowAttribute(windowId, WINDOW_TILEMAP_TOP)) + 1;

    FillWindowPixelRect(windowId, PIXEL_FILL(ink), left, top, CHIP_WIDTH, height);
    for (u32 i = 0; i < 4; i++) // the corners
        FillWindowPixelRect(windowId, PIXEL_FILL(0), left + i % 2 * (CHIP_WIDTH - 1), top + i / 2 * (height - 1), 1, 1);
    DrawPiece(windowId, 0, 8 * (type - TYPE_NORMAL), 8 * place.x - 1, 8 * place.y + 1 + (height - 4) / 2, CHIP_WIDTH, 5);
}

// shortcut: a Badge of the second row has no picture yet, so it is a plain disc with its number on the road. badges.png
// gets each picture with its Gym (the first with BUG-029).
static void DrawDisc(u32 windowId, u32 number, struct Coords8 place)
{
    u32 x = 8 * place.x + (number < 10 ? 6 : 4);

    DrawPiece(windowId, SHEET_RIGHT, SHEET_DISC_Y, 8 * place.x, 8 * place.y, 16, 16);
    for (u32 unit = number < 10 ? 1 : 10; unit != 0; unit /= 10, x += 4)
    {
        u32 digit = number / unit % 10;
        DrawPiece(windowId, SHEET_RIGHT + 4 * (digit % 4), SHEET_NUMBER_Y + 8 * (digit / 4), x, 8 * place.y + 5, 3, 5);
    }
}

// The word over one mark at nine Gyms and six at fourteen, held ones from the left.
// shortcut: a mark is held for each Badge of the second row, true of part 1's only one. In part 2 two of Hoenn's Leaders
// give one and two new Gyms give none: then count the marks themselves.
static void DrawSeals(u32 windowId, u32 held)
{
    u32 places = min(NUM_BADGES - ROW_PLACES, SEAL_PLACES);

    DrawPiece(windowId, 0, SHEET_WORD_Y, SEALS_WORD_X, SEALS_Y, 34, 6);
    for (u32 i = 0; i < places; i++)
        DrawPiece(windowId, SHEET_RIGHT + (i < held ? 0 : 8), SHEET_SEAL_Y, SEALS_RIGHT - 8 * (places - 1 - i), SEALS_Y + 8, 7, 8);
}

static void DrawCount(u32 windowId, u32 won)
{
    u8 text[8], *at = BufferMonotypeBadgeCount(text, won);
    u32 y = 8 * GetWindowAttribute(windowId, WINDOW_TILEMAP_TOP) + (TWO_ROWS ? 0 : 2); // as the word BADGES

    *at++ = CHAR_SLASH;
    BufferMonotypeBadgeCount(at, NUM_BADGES);
    for (u32 i = 0; text[i] != EOS; i++)
    {
        u32 glyph = text[i] == CHAR_SLASH ? GLYPH_SLASH : text[i] - CHAR_0;
        DrawPiece(windowId, SHEET_RIGHT + 8 * (glyph % 2), 8 * (glyph / 2), 72 + 7 * i, y, 7, 6);
    }
}

// After the card's own palettes, and before the won Badges go on the same background. Each row has a palette of its own.
void DrawMonotypeBadgeSlots(u32 windowId, const u8 *badges)
{
    u32 won = 0, held = 0, chips[2] = {0}, palette = GetWindowAttribute(windowId, WINDOW_PALETTE_NUM);
    u16 colors[2][INK_COUNT] = {0};
    const u16 *card = &gPlttBufferUnfaded[BG_PLTT_ID(0)], *metal = &gPlttBufferUnfaded[BG_PLTT_ID(3)];

    FillWindowPixelBuffer(windowId, PIXEL_FILL(0));
    for (u32 i = 0; i < NUM_BADGES; i++)
    {
        struct Coords8 place = GetMonotypeCardPlace(gBadgeFlags, NUM_BADGES, i);
        u32 row = TWO_ROWS && !IsHoennBadge(gBadgeFlags[i]);

        if (badges[i])
        {
            won++;
            held += row;
            if (row == 1)
                DrawDisc(windowId, i + 1, place);
        }
        else
        {
            u32 ink = INK_CHIP + chips[row]++;

            colors[row][ink] = ChipColor(gMonotypeGymTypes[i], card[11]);
            DrawChip(windowId, gMonotypeGymTypes[i], ink, place);
        }
    }
    DrawCount(windowId, won);
    if (TWO_ROWS)
        DrawSeals(windowId, held);
    PutWindowTilemap(windowId);
    if (TWO_ROWS)
    {
        u32 above = SECOND_ROW - GetWindowAttribute(windowId, WINDOW_TILEMAP_TOP);

        PutWindowRectTilemapOverridePalette(windowId, 0, above, GetWindowAttribute(windowId, WINDOW_WIDTH),
                                            GetWindowAttribute(windowId, WINDOW_HEIGHT) - above, palette + 1);
    }
    for (u32 row = 0; row <= TWO_ROWS; row++)
    {
        colors[row][INK_WHITE] = RGB_WHITE;
        colors[row][INK_LABEL] = card[6]; // as the word BADGES
        colors[row][INK_ACCENT] = card[12];
        colors[row][INK_DISC] = metal[2];
        colors[row][INK_DISC_EDGE] = metal[4];
        colors[row][INK_DISC_NUMBER] = metal[15];
        LoadPalette(colors[row], BG_PLTT_ID(palette + row), sizeof(colors[row]));
    }
    CopyWindowToVram(windowId, COPYWIN_GFX);
}
