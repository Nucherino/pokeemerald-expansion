#include "global.h"
#include "event_data.h"
#include "monotype.h"
#include "palette.h"
#include "text_window.h"
#include "window.h"
#include "constants/rgb.h"

// The little pictures beside the start menu's lines (UI-009, the owner's pick). The menu's window has a palette of its
// own: the text's three colours are the field's, then the icons'.

#define ICON_WIDTH  10
#define ICON_HEIGHT 9

enum
{
    INK_OUTLINE = 4,
    INK_ACCENT, // the player's type colour
    INK_GOLD,
    INK_RED,
    INK_COUNT,
};

#define INK_WHITE 1 // TEXT_COLOR_WHITE in the field's palette

// One letter a pixel: o outline, a the type's colour, w white, g gold, r red, a dot shows the window.
static const char sIcons[MONOTYPE_ICON_COUNT][ICON_HEIGHT][ICON_WIDTH + 1] =
{
    [MONOTYPE_ICON_POKEDEX] = {"ooooooooo.", "oaaaaaaao.", "oawwaaaao.", "oawwaaaao.", "oaaaaaaao.", "ooooooooo.", "oaaoaoaao.", "oaaaaaaao.", "ooooooooo."},
    [MONOTYPE_ICON_POKEMON] = {"..ooooo...", ".orrrrro..", "orrrrrrro.", "orrrorrro.", "ooooworoo.", "owwwowwwo.", "owwwwwwwo.", ".owwwwwo..", "..ooooo..."},
    [MONOTYPE_ICON_BAG]     = {"...ooo....", "..o...o...", "..ooooo...", ".oaaaaao..", "oaaaaaaao.", "oaoooooao.", "oaowwwoao.", "oaaaaaaao.", ".ooooooo.."},
    [MONOTYPE_ICON_POKENAV] = {".......oo.", ".......o..", "ooooooooo.", "oaaaaaaao.", "oawwwwwao.", "oawwwwwao.", "oaaaaaaao.", "oaaoaoaao.", "ooooooooo."},
    [MONOTYPE_ICON_QUESTS]  = {"..ooooo...", ".oggggggo.", "oggggoggo.", "oggggoggo.", "oggggoggo.", "oggggggggo", "oggggoggo.", ".oggggggo.", "..ooooo..."},
    [MONOTYPE_ICON_CARD]    = {"..........", "oooooooooo", "oaaaaaaaao", "owwwwwwwwo", "owaawooowo", "owaawwwwwo", "owaawooowo", "oooooooooo", ".........."},
    [MONOTYPE_ICON_SAVE]    = {"oooooooo..", "oaowwwoao.", "oaowwwoao.", "oaoooooao.", "oaaaaaaao.", "oaooooaao.", "oaowwoaao.", "oaowwoaao.", "ooooooooo."},
    [MONOTYPE_ICON_OPTION]  = {"...ooo....", ".o.oao.o..", ".oooaooo..", "ooaaaaaoo.", "oaaawaaao.", "ooaaaaaoo.", ".oooaooo..", ".o.oao.o..", "...ooo...."},
    // EXIT and RETIRE: a door and the way out
    [MONOTYPE_ICON_EXIT]    = {"oooooo....", "oaaaao....", "oaaaao.o..", "oaaaooooo.", "oaaaowwwwo", "oaaaooooo.", "oaaaao.o..", "oaaaao....", "oooooo...."},
};

// Palette MONOTYPE_START_MENU_PALETTE, which the field leaves free: load it before the menu is drawn.
void LoadMonotypeStartMenuPalette(void)
{
    u16 colors[INK_COUNT];

    CpuCopy16(GetOverworldTextboxPalettePtr(), colors, INK_OUTLINE * sizeof(u16)); // clear, white, the two grays
    colors[INK_OUTLINE] = RGB(5, 5, 7);
    colors[INK_ACCENT] = MonotypeTypeColor(VarGet(VAR_MONOTYPE));
    colors[INK_GOLD] = RGB(31, 26, 7);
    colors[INK_RED] = RGB(28, 8, 6);
    LoadPalette(colors, BG_PLTT_ID(MONOTYPE_START_MENU_PALETTE), sizeof(colors));
}

void DrawMonotypeStartMenuIcon(u32 windowId, enum MonotypeMenuIcon icon, u32 x, u32 y)
{
    for (u32 row = 0; row < ICON_HEIGHT; row++)
    {
        for (u32 column = 0; column < ICON_WIDTH; column++)
        {
            u32 ink;

            switch (sIcons[icon][row][column])
            {
            case 'o': ink = INK_OUTLINE; break;
            case 'a': ink = INK_ACCENT;  break;
            case 'w': ink = INK_WHITE;   break;
            case 'g': ink = INK_GOLD;    break;
            case 'r': ink = INK_RED;     break;
            default:  continue;
            }
            FillWindowPixelRect(windowId, PIXEL_FILL(ink), x + column, y + row, 1, 1);
        }
    }
}
