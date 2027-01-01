#include "global.h"
#include "bg.h"
#include "item.h"
#include "menu.h"
#include "monotype_party_grid.h"
#include "party_menu.h"
#include "pokemon.h"
#include "string_util.h"
#include "text.h"
#include "window.h"

// The party screen's two columns of three cards: the parts of a card the base's screen does not have, and the cursor.
// src/party_menu.c calls these for every layout that MonotypePartyGridLayout names. x and y in a window are 8 pixels
// left of the card's own cell (15x6 tiles), whose first tile column the window leaves to the card's edge.

static const u8 sWordColors[] = {TEXT_COLOR_TRANSPARENT, TEXT_COLOR_DARK_GRAY, 6}; // as the names: 6 is the card's shadow tint

// Every layout has the cards, the two of a tag battle of half teams too (MonotypePartyCardCell places those).
bool32 MonotypePartyGridLayout(u32 layout)
{
    return layout < PARTY_LAYOUT_COUNT;
}

// The card itself is nine BG1 tiles in the slot's own palette, so its colours follow the slot's state. An empty slot
// has the same card in the page's colours.
void MonotypePartyDrawCard(u32 windowId)
{
    u32 left = GetWindowAttribute(windowId, WINDOW_TILEMAP_LEFT) - 1;
    u32 top = GetWindowAttribute(windowId, WINDOW_TILEMAP_TOP);
    u32 palette = GetWindowAttribute(windowId, WINDOW_PALETTE_NUM);
    static const u8 sRows[][2] = {{0, 1}, {1, PARTY_CARD_HEIGHT - 2}, {PARTY_CARD_HEIGHT - 1, 1}}; // offset, height

    for (u32 i = 0; i < ARRAY_COUNT(sRows); i++)
    {
        u32 tile = PARTY_CARD_TILE + i * 3, y = top + sRows[i][0], height = sRows[i][1];

        FillBgTilemapBufferRect(1, tile, left, y, 1, height, palette);
        FillBgTilemapBufferRect(1, tile + 1, left + 1, y, PARTY_CARD_WIDTH - 2, height, palette);
        FillBgTilemapBufferRect(1, tile + 2, left + PARTY_CARD_WIDTH - 1, y, 1, height, palette);
    }
    ScheduleBgCopyTilemapToVram(1);
    FillWindowPixelBuffer(windowId, PIXEL_FILL(0));
}

// The held item in words, beside the small mark (a sprite). ITEM_NONE takes the words away.
void MonotypePartyItemWords(u32 windowId, enum Item item)
{
    u8 name[ITEM_NAME_LENGTH + 1];

    FillWindowPixelRect(windowId, PIXEL_FILL(0), 40, 34, 72, 11);
    if (item != ITEM_NONE)
    {
        CopyItemName(item, name);
        AddTextPrinterParameterized3(windowId, GetFontIdToFit(name, FONT_SMALL, 0, 67), 40, 32, sWordColors, 0, name);
    }
    CopyWindowToVram(windowId, COPYWIN_GFX);
}

// How far into its level a Pokémon is, in pixels of a bar. Nothing at the last level, as on the summary screen.
u32 MonotypePartyExpWidth(struct Pokemon *mon, u32 width)
{
    enum Species species = GetMonData(mon, MON_DATA_SPECIES);
    u32 level = GetMonData(mon, MON_DATA_LEVEL);
    u32 exp = GetMonData(mon, MON_DATA_EXP);
    const u32 *table = gExperienceTables[gSpeciesInfo[species].growthRate];

    if (level >= MAX_LEVEL || exp <= table[level])
        return 0;
    return min((exp - table[level]) * width / (table[level + 1] - table[level]), width);
}

void MonotypePartyExpBar(u32 windowId, struct Pokemon *mon)
{
    u32 filled = MonotypePartyExpWidth(mon, PARTY_CARD_BAR_WIDTH);

    FillWindowPixelRect(windowId, PIXEL_FILL(PARTY_CARD_EXP_REST), 31, 32, PARTY_CARD_BAR_WIDTH, 2);
    if (filled != 0)
        FillWindowPixelRect(windowId, PIXEL_FILL(PARTY_CARD_EXP), 31, 32, filled, 2);
}

// The slot a direction goes to. Up and down stay in a column and pass CONFIRM (if it is there) and CANCEL below it;
// left and right change columns in a row and go round. column: the one the cursor stood in before it went to those two.
s8 MonotypePartyGridStep(s8 slot, s32 dir, u32 count, bool32 confirm, u32 column)
{
    if (count == 0)
        return PARTY_SIZE + 1;
    if (count == 1)
        column = 0;

    if (slot >= PARTY_SIZE)
    {
        bool32 onCancel = (slot != PARTY_SIZE);

        if (onCancel && confirm && dir != PARTY_GRID_DOWN)
            return PARTY_SIZE;
        if (!onCancel && dir != PARTY_GRID_UP)
            return PARTY_SIZE + 1;
        if (dir == PARTY_GRID_DOWN)
            return column;
        if (dir == PARTY_GRID_UP) // the column's lowest card
            return ((count - 1 - column) & ~1) + column;
        return slot;
    }

    switch (dir)
    {
    case PARTY_GRID_UP:
        return slot >= 2 ? slot - 2 : PARTY_SIZE + 1;
    case PARTY_GRID_DOWN:
        if (slot + 2 < count)
            return slot + 2;
        return confirm ? PARTY_SIZE : PARTY_SIZE + 1;
    default:
        return (slot ^ 1) < count ? slot ^ 1 : slot; // no card beside the last of an odd number
    }
}

// The card (0 to 5, two a row) that a place of the menu stands on: the same number, but in a tag battle of half teams,
// where your three are the left column and your partner's the right one (GetPartyAndSlotFromPartyMenuId, party_menu.c).
u32 MonotypePartyCardCell(u32 layout, u32 slot)
{
    static const u8 sTag[PARTY_SIZE] = {0, 1, 2, 4, 3, 5};         // 0, 2 and 3 are yours (its own inverse)
    static const u8 sTagShowcase[PARTY_SIZE] = {0, 2, 4, 1, 3, 5}; // 0 to 2 are yours, 3 to 5 the partner's

    if (slot < PARTY_SIZE && layout == PARTY_LAYOUT_MULTI)
        return sTag[slot];
    if (slot < PARTY_SIZE && layout == PARTY_LAYOUT_MULTI_SHOWCASE)
        return sTagShowcase[slot];
    return slot;
}

// A tag battle's cursor: as MonotypePartyGridStep over all six cards, past the places where a team has no Pokémon.
// taken: a bit for each place of the menu that has one. last: the place the cursor stood on before CANCEL. There is no
// CONFIRM in a battle.
s8 MonotypePartyTagStep(s8 slot, s32 dir, u32 taken, u32 last)
{
    u32 column = MonotypePartyCardCell(PARTY_LAYOUT_MULTI, last) % 2;
    s8 next = slot;

    for (u32 i = 0; i < PARTY_SIZE / 2; i++) // a column has three cards
    {
        next = MonotypePartyCardCell(PARTY_LAYOUT_MULTI, MonotypePartyGridStep(MonotypePartyCardCell(PARTY_LAYOUT_MULTI, next), dir, PARTY_SIZE, FALSE, column));
        if (next >= PARTY_SIZE || (taken & (1 << next)))
            return next;
    }
    return slot;
}

// A card of the right column and its words `right` tiles right of their place, cut off at the screen's edge: the
// partner's three slide in this way before a tag battle.
void MonotypePartySlideCard(u32 windowId, u32 right)
{
    u32 home = GetWindowAttribute(windowId, WINDOW_TILEMAP_LEFT) - 1;
    u32 top = GetWindowAttribute(windowId, WINDOW_TILEMAP_TOP);
    u32 block = GetWindowAttribute(windowId, WINDOW_BASE_BLOCK);
    u32 palette = GetWindowAttribute(windowId, WINDOW_PALETTE_NUM);

    FillBgTilemapBufferRect(0, 0, home, top, DISPLAY_TILE_WIDTH - home, PARTY_CARD_HEIGHT, 0);
    FillBgTilemapBufferRect(1, 0, home, top, DISPLAY_TILE_WIDTH - home, PARTY_CARD_HEIGHT, 0);
    for (u32 column = 0; column < PARTY_CARD_WIDTH && home + right + column < DISPLAY_TILE_WIDTH; column++)
    {
        u32 part = (column == 0) ? 0 : (column == PARTY_CARD_WIDTH - 1) ? 2 : 1;

        for (u32 row = 0; row < PARTY_CARD_HEIGHT; row++)
        {
            u32 band = (row == 0) ? 0 : (row == PARTY_CARD_HEIGHT - 1) ? 2 : 1;

            FillBgTilemapBufferRect(1, PARTY_CARD_TILE + band * 3 + part, home + right + column, top + row, 1, 1, palette);
            if (column != 0) // the window has no first column
                FillBgTilemapBufferRect(0, block + row * (PARTY_CARD_WIDTH - 1) + column - 1, home + right + column, top + row, 1, 1, palette);
        }
    }
    ScheduleBgCopyTilemapToVram(0);
    ScheduleBgCopyTilemapToVram(1);
}
