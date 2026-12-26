#include "global.h"
#include "menu.h"
#include "text.h"
#include "window.h"
#include "monotype_marks.h"

// Monotype (UI-019): the list runs through every number, so the kinds of the player's type are few among many rows.
// Their numbers stand on a chip in the type's colour. The colours are slots MonotypeDexLoadColors fills
// (src/pokedex_plus_hgss.c): 7 the type's colour, 9 a darker one.
#define CHIP_FILL    7
#define CHIP_SHADOW  9

void MonotypeDexNumberChip(u32 windowId, const u8 *number, u32 x, u32 y)
{
    static const u8 color[3] = {TEXT_COLOR_TRANSPARENT, TEXT_COLOR_WHITE, CHIP_SHADOW};
    u32 left = x - 2, top = y + 2, width = GetStringWidth(FONT_NARROW, number, 0) + 4, height = 13;

    FillWindowPixelRect(windowId, PIXEL_FILL(CHIP_FILL), left, top, width, height);
    for (u32 corner = 0; corner < 4; corner++) // rounded
        FillWindowPixelRect(windowId, PIXEL_FILL(0), left + (corner & 1) * (width - 1), top + (corner / 2) * (height - 1), 1, 1);
    AddTextPrinterParameterized4(windowId, FONT_NARROW, x, y + 1, 0, 0, color, TEXT_SKIP_DRAW, number);
}
