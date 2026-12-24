#include "global.h"
#include "bg.h"
#include "data.h"
#include "decompress.h"
#include "decoration.h"
#include "decoration_inventory.h"
#include "event_object_movement.h"
#include "field_player_avatar.h"
#include "field_screen_effect.h"
#include "field_weather.h"
#include "fieldmap.h"
#include "gpu_regs.h"
#include "graphics.h"
#include "international_string_util.h"
#include "item.h"
#include "item_icon.h"
#include "item_menu.h"
#include "list_menu.h"
#include "main.h"
#include "malloc.h"
#include "menu.h"
#include "menu_helpers.h"
#include "money.h"
#include "event_data.h"
#include "battle_main.h"
#include "monotype.h"
#include "move.h"
#include "overworld.h"
#include "palette.h"
#include "pokemon_icon.h"
#include "party_menu.h"
#include "scanline_effect.h"
#include "script.h"
#include "shop.h"
#include "sound.h"
#include "sprite.h"
#include "string_util.h"
#include "strings.h"
#include "text_window.h"
#include "tv.h"
#include "shop_criteria.h"
#include "constants/decorations.h"
#include "constants/event_objects.h"
#include "constants/items.h"
#include "constants/metatile_behaviors.h"
#include "constants/rgb.h"
#include "constants/songs.h"

#define TAG_ITEM_ICON_BASE 9110 // immune to time blending

#define MAX_ITEMS_SHOWN 7

enum {
    WIN_BUY_SELL_QUIT,
    WIN_BUY_QUIT,
};

enum {
    WIN_PAGE, // Monotype: the header, the two cards and all that is on the right one
    WIN_ITEM_LIST,
    WIN_QUANTITY_PRICE,
    WIN_MESSAGE,
};

enum {
    COLORID_NORMAL,      // Item descriptions, quantity in bag, and quantity/price
    COLORID_ITEM_LIST,   // The text in the item list, and the cursor normally
    COLORID_GRAY_CURSOR, // When the cursor has selected an item to purchase
};

enum {
    MART_TYPE_NORMAL,
    MART_TYPE_DECOR,
    MART_TYPE_DECOR2,
};

struct MartInfo
{
    void (*callback)(void);
    const struct MenuAction *menuActions;
    const u16 *itemList;
    u16 itemCount;
    u8 windowId;
    u8 martType;
};

struct ShopData
{
    u32 totalCost;
    u16 itemsShowed;
    u16 selectedRow;
    u16 scrollOffset;
    u16 maxQuantity;
    u8 iconSlot;
    u8 itemSpriteIds[2];
    u8 learnerSpriteIds[PARTY_SIZE]; // Monotype
};

static EWRAM_DATA struct MartInfo sMartInfo = {0};
static EWRAM_DATA struct ShopData *sShopData = NULL;
static EWRAM_DATA struct ListMenuItem *sListMenuItems = NULL;
static EWRAM_DATA u8 (*sItemNames)[ITEM_NAME_LENGTH + 2] = {0};
static EWRAM_DATA u8 sPurchaseHistoryId = 0;
EWRAM_DATA struct ItemSlot gMartPurchaseHistory[SMARTSHOPPER_NUM_ITEMS] = {0};

static void Task_ShopMenu(u8 taskId);
static void Task_HandleShopMenuQuit(u8 taskId);
static void CB2_InitBuyMenu(void);
static void Task_GoToBuyOrSellMenu(u8 taskId);
static void MapPostLoadHook_ReturnToShopMenu(void);
static void Task_ReturnToShopMenu(u8 taskId);
static void ShowShopMenuAfterExitingBuyOrSellMenu(u8 taskId);
static void BuyMenuDrawGraphics(void);
static void Task_BuyMenu(u8 taskId);
static void BuyMenuBuildListMenuTemplate(void);
static void BuyMenuInitBgs(void);
static void BuyMenuInitWindows(void);
static void BuyMenuSetListEntry(struct ListMenuItem *, enum Item, u8 *);
static void BuyMenuAddItemIcon(enum Item, u8);
static void BuyMenuRemoveItemIcon(enum Item, u8);
static void BuyMenuPrint(u8 windowId, const u8 *text, u8 x, u8 y, s8 speed, u8 colorSet);
static void ExitBuyMenu(u8 taskId);
static void Task_ExitBuyMenu(u8 taskId);
static void BuyMenuTryMakePurchase(u8 taskId);
static void BuyMenuReturnToItemList(u8 taskId);
static void Task_BuyHowManyDialogueInit(u8 taskId);
static void BuyMenuConfirmPurchase(u8 taskId);
static void BuyMenuPrintItemQuantityAndPrice(u8 taskId);
static void Task_BuyHowManyDialogueHandleInput(u8 taskId);
static void BuyMenuSubtractMoney(u8 taskId);
static void RecordItemPurchase(u8 taskId);
static void Task_ReturnToItemListAfterItemPurchase(u8 taskId);
static void Task_ReturnToItemListAfterDecorationPurchase(u8 taskId);
static void Task_HandleShopMenuBuy(u8 taskId);
static void Task_HandleShopMenuSell(u8 taskId);
static void BuyMenuPrintItemDescriptionAndShowItemIcon(s32 item, bool8 onInit, struct ListMenu *list);
static void BuyMenuPrintPriceInList(u8 windowId, u32 itemId, u8 y);

static const struct YesNoFuncTable sShopPurchaseYesNoFuncs =
{
    BuyMenuTryMakePurchase,
    BuyMenuReturnToItemList
};

static const struct MenuAction sShopMenuActions_BuySellQuit[] =
{
    { gText_ShopBuy, {.void_u8=Task_HandleShopMenuBuy} },
    { gText_ShopSell, {.void_u8=Task_HandleShopMenuSell} },
    { gText_ShopQuit, {.void_u8=Task_HandleShopMenuQuit} }
};

static const struct MenuAction sShopMenuActions_BuyQuit[] =
{
    { gText_ShopBuy, {.void_u8=Task_HandleShopMenuBuy} },
    { gText_ShopQuit, {.void_u8=Task_HandleShopMenuQuit} }
};

static const struct WindowTemplate sShopMenuWindowTemplates[] =
{
    [WIN_BUY_SELL_QUIT] = {
        .bg = 0,
        .tilemapLeft = 2,
        .tilemapTop = 1,
        .width = 9,
        .height = 6,
        .paletteNum = 15,
        .baseBlock = 0x0008,
    },
    // Separate shop menu window for decorations, which can't be sold
    [WIN_BUY_QUIT] = {
        .bg = 0,
        .tilemapLeft = 2,
        .tilemapTop = 1,
        .width = 9,
        .height = 4,
        .paletteNum = 15,
        .baseBlock = 0x0008,
    }
};

#define NAME_WIDTH 68

static const struct ListMenuTemplate sShopBuyMenuListTemplate =
{
    .items = NULL,
    .moveCursorFunc = BuyMenuPrintItemDescriptionAndShowItemIcon,
    .itemPrintFunc = BuyMenuPrintPriceInList,
    .totalItems = 0,
    .maxShowed = 0,
    .windowId = WIN_ITEM_LIST,
    .header_X = 0,
    .item_X = 4,
    .cursor_X = 0,
    .upText_Y = 1,
    .cursorPal = 2,
    .fillValue = 0,
    .cursorShadowPal = 3,
    .lettersSpacing = 0,
    .itemVerticalPadding = 0,
    .scrollMultiple = LIST_MULTIPLE_SCROLL_DPAD, // Monotype: LEFT and RIGHT turn a page (user, Dec 24)
    .fontId = FONT_NARROW,
    .cursorKind = CURSOR_INVISIBLE, // Monotype: the row is lit up on the page
    .textNarrowWidth = NAME_WIDTH,
};

static const struct BgTemplate sShopBuyMenuBgTemplates[] =
{
    {
        .bg = 0,
        .charBaseIndex = 2,
        .mapBaseIndex = 31,
        .screenSize = 0,
        .paletteMode = 0,
        .priority = 0,
        .baseTile = 0
    },
    {
        .bg = 1,
        .charBaseIndex = 0,
        .mapBaseIndex = 30,
        .screenSize = 0,
        .paletteMode = 0,
        .priority = 1,
        .baseTile = 0
    }
};

static const struct WindowTemplate sShopBuyMenuWindowTemplates[] =
{
    [WIN_PAGE] = {
        .bg = 1,
        .tilemapLeft = 0,
        .tilemapTop = 0,
        .width = 30,
        .height = 20,
        .paletteNum = 0,
        .baseBlock = 1,
    },
    [WIN_ITEM_LIST] = {
        .bg = 0,
        .tilemapLeft = 1,
        .tilemapTop = 3,
        .width = 14,
        .height = 14,
        .paletteNum = 15,
        .baseBlock = 0x0032,
    },
    [WIN_QUANTITY_PRICE] = {
        .bg = 0,
        .tilemapLeft = 18,
        .tilemapTop = 11,
        .width = 10,
        .height = 2,
        .paletteNum = 15,
        .baseBlock = 0x018E,
    },
    [WIN_MESSAGE] = {
        .bg = 0,
        .tilemapLeft = 2,
        .tilemapTop = 15,
        .width = 27,
        .height = 4,
        .paletteNum = 15,
        .baseBlock = 0x01A2,
    },
    DUMMY_WIN_TEMPLATE
};

static const struct WindowTemplate sShopBuyMenuYesNoWindowTemplates =
{
    .bg = 0,
    .tilemapLeft = 21,
    .tilemapTop = 9,
    .width = 5,
    .height = 4,
    .paletteNum = 15,
    .baseBlock = 0x020E,
};

static const u8 sShopBuyMenuTextColors[][3] =
{
    [COLORID_NORMAL]      = {1, 2, 3},
    [COLORID_ITEM_LIST]   = {0, 2, 3},
    [COLORID_GRAY_CURSOR] = {0, 3, 2},
};

static const enum Item sShopItemsListDummy[] = { ITEM_NONE };

static u8 CreateShopMenu(u8 martType)
{
    int numMenuItems;

    LockPlayerFieldControls();
    sMartInfo.martType = martType;

    if (martType == MART_TYPE_NORMAL)
    {
        struct WindowTemplate winTemplate = sShopMenuWindowTemplates[WIN_BUY_SELL_QUIT];
        winTemplate.width = GetMaxWidthInMenuTable(sShopMenuActions_BuySellQuit, ARRAY_COUNT(sShopMenuActions_BuySellQuit));
        sMartInfo.windowId = AddWindow(&winTemplate);
        sMartInfo.menuActions = sShopMenuActions_BuySellQuit;
        numMenuItems = ARRAY_COUNT(sShopMenuActions_BuySellQuit);
    }
    else
    {
        struct WindowTemplate winTemplate = sShopMenuWindowTemplates[WIN_BUY_QUIT];
        winTemplate.width = GetMaxWidthInMenuTable(sShopMenuActions_BuyQuit, ARRAY_COUNT(sShopMenuActions_BuyQuit));
        sMartInfo.windowId = AddWindow(&winTemplate);
        sMartInfo.menuActions = sShopMenuActions_BuyQuit;
        numMenuItems = ARRAY_COUNT(sShopMenuActions_BuyQuit);
    }

    SetStandardWindowBorderStyle(sMartInfo.windowId, FALSE);
    PrintMenuTable(sMartInfo.windowId, numMenuItems, sMartInfo.menuActions);
    InitMenuInUpperLeftCornerNormal(sMartInfo.windowId, numMenuItems, 0);
    PutWindowTilemap(sMartInfo.windowId);
    CopyWindowToVram(sMartInfo.windowId, COPYWIN_MAP);

    return CreateTask(Task_ShopMenu, 8);
}

static void SetShopMenuCallback(void (*callback)(void))
{
    sMartInfo.callback = callback;
}

static void SetShopItemsForSale(const u16 *items)
{
    u16 i = 0;

    sMartInfo.itemList = items;
    sMartInfo.itemCount = 0;

    assertf(items != NULL, "Shop items list should never be set as NULL")
    {
        sMartInfo.itemList = sShopItemsListDummy;
        return;
    }

    // Read items until ITEM_NONE / DECOR_NONE is reached
    while (sMartInfo.itemList[i])
    {
        sMartInfo.itemCount++;
        i++;
    }
}

static void Task_ShopMenu(u8 taskId)
{
    s8 inputCode = Menu_ProcessInputNoWrap();
    switch (inputCode)
    {
    case MENU_NOTHING_CHOSEN:
        break;
    case MENU_B_PRESSED:
        PlaySE(SE_SELECT);
        Task_HandleShopMenuQuit(taskId);
        break;
    default:
        sMartInfo.menuActions[inputCode].func.void_u8(taskId);
        break;
    }
}

#define tItemCount  data[1]
#define tItemId     data[5]
#define tListTaskId data[7]
#define tCallbackHi data[8]
#define tCallbackLo data[9]

static void Task_HandleShopMenuBuy(u8 taskId)
{
    s16 *data = gTasks[taskId].data;
    tCallbackHi = (u32)CB2_InitBuyMenu >> 16;
    tCallbackLo = (u32)CB2_InitBuyMenu;
    gTasks[taskId].func = Task_GoToBuyOrSellMenu;
    FadeScreen(FADE_TO_BLACK, 0);
}

static void Task_HandleShopMenuSell(u8 taskId)
{
    s16 *data = gTasks[taskId].data;
    tCallbackHi = (u32)CB2_GoToSellMenu >> 16;
    tCallbackLo = (u32)CB2_GoToSellMenu;
    gTasks[taskId].func = Task_GoToBuyOrSellMenu;
    FadeScreen(FADE_TO_BLACK, 0);
}

void CB2_ExitSellMenu(void)
{
    gFieldCallback = MapPostLoadHook_ReturnToShopMenu;
    SetMainCallback2(CB2_ReturnToField);
}

static void Task_HandleShopMenuQuit(u8 taskId)
{
    ClearStdWindowAndFrameToTransparent(sMartInfo.windowId, 2); // Incorrect use, making it not copy it to vram.
    RemoveWindow(sMartInfo.windowId);
    TryPutSmartShopperOnAir();
    UnlockPlayerFieldControls();
    DestroyTask(taskId);

    if (sMartInfo.callback)
        sMartInfo.callback();
}

static void Task_GoToBuyOrSellMenu(u8 taskId)
{
    s16 *data = gTasks[taskId].data;
    if (!gPaletteFade.active)
    {
        DestroyTask(taskId);
        SetMainCallback2((MainCallback)((u16)tCallbackHi << 16 | (u16)tCallbackLo));
    }
}

static void MapPostLoadHook_ReturnToShopMenu(void)
{
    FadeInFromBlack();
    CreateTask(Task_ReturnToShopMenu, 8);
}

static void Task_ReturnToShopMenu(u8 taskId)
{
    if (IsWeatherNotFadingIn() == TRUE)
    {
        if (sMartInfo.martType == MART_TYPE_DECOR2)
            DisplayItemMessageOnField(taskId, gText_CanIHelpWithAnythingElse, ShowShopMenuAfterExitingBuyOrSellMenu);
        else
            DisplayItemMessageOnField(taskId, gText_AnythingElseICanHelp, ShowShopMenuAfterExitingBuyOrSellMenu);
    }
}

static void ShowShopMenuAfterExitingBuyOrSellMenu(u8 taskId)
{
    CreateShopMenu(sMartInfo.martType);
    DestroyTask(taskId);
}

static void CB2_BuyMenu(void)
{
    RunTasks();
    AnimateSprites();
    BuildOamBuffer();
    DoScheduledBgTilemapCopiesToVram();
    UpdatePaletteFade();
}

static void VBlankCB_BuyMenu(void)
{
    LoadOam();
    ProcessSpriteCopyRequests();
    TransferPlttBuffer();
}

static void CB2_InitBuyMenu(void)
{
    u8 taskId;

    switch (gMain.state)
    {
    case 0:
        SetVBlankHBlankCallbacksToNull();
        CpuFastFill(0, (void *)OAM, OAM_SIZE);
        ScanlineEffect_Stop();
        ResetTempTileDataBuffers();
        FreeAllSpritePalettes();
        ResetPaletteFade();
        ResetSpriteData();
        ResetTasks();
        ClearScheduledBgCopiesToVram();
        sShopData = AllocZeroed(sizeof(struct ShopData));
        sShopData->itemSpriteIds[0] = SPRITE_NONE;
        sShopData->itemSpriteIds[1] = SPRITE_NONE;
        memset(sShopData->learnerSpriteIds, SPRITE_NONE, sizeof(sShopData->learnerSpriteIds));
        if (sMartInfo.martType == MART_TYPE_NORMAL)
            TryBuildDynamicShopItemList(&sMartInfo.itemList, &sMartInfo.itemCount);
        BuyMenuBuildListMenuTemplate();
        BuyMenuInitBgs();
        FillBgTilemapBufferRect_Palette0(0, 0, 0, 0, 0x20, 0x20);
        FillBgTilemapBufferRect_Palette0(1, 0, 0, 0, 0x20, 0x20);
        BuyMenuInitWindows();
        gMain.state++;
        break;
    case 1:
        if (!FreeTempTileDataBuffersIfPossible())
            gMain.state++;
        break;
    default:
        BuyMenuDrawGraphics();
        taskId = CreateTask(Task_BuyMenu, 8);
        gTasks[taskId].tListTaskId = ListMenuInit(&gMultiuseListMenuTemplate, 0, 0);
        BlendPalettes(PALETTES_ALL, 16, RGB_BLACK);
        BeginNormalPaletteFade(PALETTES_ALL, 0, 16, 0, RGB_BLACK);
        SetVBlankCallback(VBlankCB_BuyMenu);
        SetMainCallback2(CB2_BuyMenu);
        break;
    }
}

static void BuyMenuFreeMemory(void)
{
    if (sMartInfo.martType == MART_TYPE_NORMAL)
        TryFreeDynamicShopItemList(&sMartInfo.itemList);

    Free(sShopData);
    Free(sListMenuItems);
    Free(sItemNames);
    FreeAllWindowBuffers();
}

static void BuyMenuBuildListMenuTemplate(void)
{
    u16 i;

    sListMenuItems = Alloc((sMartInfo.itemCount + 1) * sizeof(*sListMenuItems));
    sItemNames = Alloc((sMartInfo.itemCount + 1) * sizeof(*sItemNames));
    for (i = 0; i < sMartInfo.itemCount; i++)
        BuyMenuSetListEntry(&sListMenuItems[i], sMartInfo.itemList[i], sItemNames[i]);

    StringCopy(sItemNames[i], gText_Cancel2);
    sListMenuItems[i].name = sItemNames[i];
    sListMenuItems[i].id = LIST_CANCEL;

    gMultiuseListMenuTemplate = sShopBuyMenuListTemplate;
    gMultiuseListMenuTemplate.items = sListMenuItems;
    gMultiuseListMenuTemplate.totalItems = sMartInfo.itemCount + 1;
    if (gMultiuseListMenuTemplate.totalItems > MAX_ITEMS_SHOWN)
        gMultiuseListMenuTemplate.maxShowed = MAX_ITEMS_SHOWN;
    else
        gMultiuseListMenuTemplate.maxShowed = gMultiuseListMenuTemplate.totalItems;

    sShopData->itemsShowed = gMultiuseListMenuTemplate.maxShowed;
}

static void BuyMenuSetListEntry(struct ListMenuItem *menuItem, enum Item item, u8 *name)
{
    if (sMartInfo.martType == MART_TYPE_NORMAL && GetItemPocket(item) == POCKET_TM_HM)
        PrependFontIdToFit(name, StringCopy(name, GetMoveName(ItemIdToBattleMoveId(item))), FONT_NARROW, NAME_WIDTH); // Monotype: TMs by move name
    else if (sMartInfo.martType == MART_TYPE_NORMAL)
        CopyItemName(item, name);
    else
        StringCopy(name, gDecorations[item].name);

    menuItem->name = name;
    menuItem->id = item;
}

// Monotype: the shop is a page in the look of the Pokédex (user, Dec 24): the goods on the left card, and on the
// right one all there is to know of the one under the cursor.
enum
{
    PAGE_NONE,
    PAGE_PAPER,
    PAGE_WHITE,
    PAGE_INK,
    PAGE_SHADOW,
    PAGE_EDGE,
    PAGE_ACCENT,
    PAGE_PALE,
    PAGE_GRAY,
    PAGE_DEEP,
    PAGE_TYPE,
    PAGE_TYPE_DARK,
};

#define CARD_TOP        19
#define CARD_HEIGHT     124
#define CARD_LEFT       122 // the right card
#define CARD_WIDTH      114
#define FACTS_LEFT      (CARD_LEFT + 5)
#define FACTS_RIGHT     (CARD_LEFT + CARD_WIDTH - 5)
#define FACTS_WIDTH     (FACTS_RIGHT - FACTS_LEFT)
#define TM_LINES        3 // above the ones who can learn it
#define ITEM_LINES      6
#define TEXT_TOP        64
#define LINE_HEIGHT     12
#define LEARNERS_TOP    103

static void PagePrint(u32 font, u32 x, u32 y, u32 ink, u32 shadow, const u8 *text)
{
    u8 color[3] = {TEXT_COLOR_TRANSPARENT, ink, shadow};

    AddTextPrinterParameterized4(WIN_PAGE, font, x, y, 0, 0, color, TEXT_SKIP_DRAW, text);
}

static void PagePrintRight(u32 font, u32 right, u32 y, u32 ink, u32 shadow, const u8 *text)
{
    PagePrint(font, right - GetStringWidth(font, text, 0), y, ink, shadow, text);
}

static void PageBox(u32 ink, u32 x, u32 y, u32 width, u32 height)
{
    FillWindowPixelRect(WIN_PAGE, PIXEL_FILL(ink), x + 1, y, width - 2, height);
    FillWindowPixelRect(WIN_PAGE, PIXEL_FILL(ink), x, y + 1, width, height - 2);
}

static void PageCard(u32 x, u32 width)
{
    PageBox(PAGE_EDGE, x, CARD_TOP, width, CARD_HEIGHT);
    PageBox(PAGE_WHITE, x + 1, CARD_TOP + 1, width - 2, CARD_HEIGHT - 2);
}

static void PageLoadColors(void)
{
    u16 accent = MonotypeTypeColor(VarGet(VAR_MONOTYPE));
    u16 colors[] =
    {
        [PAGE_NONE] = RGB(29, 30, 30),
        [PAGE_PAPER] = RGB(29, 30, 30),
        [PAGE_WHITE] = RGB_WHITE,
        [PAGE_INK] = RGB(6, 7, 9),
        [PAGE_SHADOW] = RGB(26, 27, 28),
        [PAGE_EDGE] = RGB(22, 23, 25),
        [PAGE_ACCENT] = accent,
        [PAGE_PALE] = MonotypeDexShade(accent, 25, 0),
        [PAGE_GRAY] = RGB(14, 15, 17),
        [PAGE_DEEP] = MonotypeDexShade(accent, 0, 10),
    };

    LoadPalette(colors, BG_PLTT_ID(0), sizeof(colors));
}

static bool32 IsTM(s32 item)
{
    return sMartInfo.martType == MART_TYPE_NORMAL && item != LIST_CANCEL && GetItemPocket(item) == POCKET_TM_HM;
}

static void PageDrawHeader(void)
{
    u8 text[16] = {CHAR_CURRENCY};

    ConvertIntToDecimalStringN(text + 1, GetMoney(&gSaveBlock1Ptr->money), STR_CONV_MODE_LEFT_ALIGN, MAX_MONEY_DIGITS);
    FillWindowPixelRect(WIN_PAGE, PIXEL_FILL(PAGE_ACCENT), 0, 0, 240, 15);
    PagePrint(FONT_NORMAL, 6, 0, PAGE_WHITE, PAGE_DEEP, IsTM(sMartInfo.itemList[0]) ? COMPOUND_STRING("TM SHOP") : COMPOUND_STRING("SHOP"));
    PagePrintRight(FONT_NORMAL, 234, 0, PAGE_WHITE, PAGE_DEEP, text);
}

static void PageDrawListCard(u32 row, u32 scrollOffset)
{
    u32 total = sMartInfo.itemCount + 1;

    PageCard(4, 116);
    PageBox(PAGE_ACCENT, 7, 24 + row * 16, 106, 16);
    PageBox(PAGE_PALE, 8, 25 + row * 16, 104, 14);
    if (total > MAX_ITEMS_SHOWN)
    {
        u32 height = MAX_ITEMS_SHOWN * 16, bar = max(height * MAX_ITEMS_SHOWN / total, 6);

        FillWindowPixelRect(WIN_PAGE, PIXEL_FILL(PAGE_SHADOW), 115, 25, 3, height);
        FillWindowPixelRect(WIN_PAGE, PIXEL_FILL(PAGE_ACCENT), 115, 25 + (height - bar) * scrollOffset / (total - MAX_ITEMS_SHOWN), 3, bar);
    }
}

// Lays a description out for the card's width in the larger font that keeps it to the lines there are.
static void PagePrintDescription(const u8 *description, u32 maxLines)
{
    static const u8 fonts[] = {FONT_NARROW, FONT_NARROWER};
    u8 text[160], *at, *line, *space;

    for (u32 i = 0; i < ARRAY_COUNT(fonts); i++)
    {
        u32 lines = 1;

        at = text;
        for (const u8 *from = description; *from != EOS && at < &text[sizeof(text) - 1]; from++)
        {
            if (*from != CHAR_NEWLINE)
                *at++ = *from;
            else if (at > text && at[-1] != CHAR_HYPHEN && at[-1] != CHAR_SPACE) // "Fire-" and "type" are one word
                *at++ = CHAR_SPACE;
        }
        *at = EOS;
        line = text;
        space = NULL;
        for (at = text; ; at++)
        {
            u8 end = *at;

            if (end != CHAR_SPACE && end != EOS)
                continue;
            *at = EOS;
            if (space != NULL && GetStringWidth(fonts[i], line, 0) > FACTS_WIDTH)
            {
                *space = CHAR_NEWLINE;
                line = space + 1;
                lines++;
            }
            *at = end;
            space = at;
            if (end == EOS)
                break;
        }
        if (lines > maxLines && i + 1 < ARRAY_COUNT(fonts))
            continue;
        line = text;
        for (u32 y = 0; y < maxLines; y++)
        {
            for (at = line; *at != CHAR_NEWLINE && *at != EOS; at++)
                ;
            bool32 last = *at == EOS;

            *at = EOS;
            PagePrint(fonts[i], FACTS_LEFT, TEXT_TOP + y * LINE_HEIGHT, PAGE_INK, PAGE_SHADOW, line);
            if (last)
                break;
            line = at + 1;
        }
        return;
    }
}

static bool32 CanTeachFromMart(struct Pokemon *mon, enum Move move)
{
    enum Species species = GetMonData(mon, MON_DATA_SPECIES);

    return species != SPECIES_NONE && !GetMonData(mon, MON_DATA_IS_EGG) && CanLearnTeachableMove(species, move) && !MonKnowsMove(mon, move);
}

static void PageDrawTMFacts(enum Move move, bool32 asking)
{
    u32 type = GetMoveType(move), learners = 0, party = 0, out = 0, width;
    u16 colors[2] = {MonotypeTypeColor(type), MonotypeDexShade(MonotypeTypeColor(type), 0, 12)};
    const u8 *name = gTypesInfo[type].name;
    static const u8 *const categories[] =
    {
        [DAMAGE_CATEGORY_PHYSICAL] = COMPOUND_STRING("Physical"),
        [DAMAGE_CATEGORY_SPECIAL] = COMPOUND_STRING("Special"),
        [DAMAGE_CATEGORY_STATUS] = COMPOUND_STRING("Status"),
    };
    u8 number[8];

    LoadPalette(colors, BG_PLTT_ID(0) + PAGE_TYPE, sizeof(colors));
    width = GetStringWidth(FONT_SMALL_NARROW, name, 0) + 8;
    PageBox(PAGE_TYPE, FACTS_LEFT + 30, 23, width, 12);
    PagePrint(FONT_SMALL_NARROW, FACTS_LEFT + 34, 23, PAGE_WHITE, PAGE_TYPE_DARK, name);
    PagePrint(FONT_SMALL_NARROW, FACTS_LEFT + 30, 35, PAGE_GRAY, PAGE_SHADOW, categories[GetMoveCategory(move)]);

    StringCopy(number, COMPOUND_STRING("---"));
    if (GetMovePower(move) > 1)
        ConvertIntToDecimalStringN(number, GetMovePower(move), STR_CONV_MODE_LEFT_ALIGN, 3);
    PagePrint(FONT_NARROW, FACTS_LEFT, 50, PAGE_GRAY, PAGE_SHADOW, COMPOUND_STRING("Power"));
    PagePrintRight(FONT_NARROW, FACTS_LEFT + 46, 50, PAGE_INK, PAGE_SHADOW, number);
    StringCopy(number, COMPOUND_STRING("---"));
    if (GetMoveAccuracy(move) != 0)
        ConvertIntToDecimalStringN(number, GetMoveAccuracy(move), STR_CONV_MODE_LEFT_ALIGN, 3);
    PagePrint(FONT_NARROW, FACTS_LEFT + 56, 50, PAGE_GRAY, PAGE_SHADOW, COMPOUND_STRING("Acc."));
    PagePrintRight(FONT_NARROW, FACTS_RIGHT, 50, PAGE_INK, PAGE_SHADOW, number);

    if (asking)
        return;
    for (u32 i = 0; i < PARTY_SIZE; i++)
    {
        if (GetMonData(&gParties[B_TRAINER_PLAYER][i], MON_DATA_SPECIES) == SPECIES_NONE)
            continue;
        party++;
        if (CanTeachFromMart(&gParties[B_TRAINER_PLAYER][i], move))
            learners++;
        else
            out = i;
    }
    FillWindowPixelRect(WIN_PAGE, PIXEL_FILL(PAGE_SHADOW), FACTS_LEFT, LEARNERS_TOP, FACTS_WIDTH, 1);
    if (learners == 0)
    {
        PagePrint(FONT_SMALL_NARROW, FACTS_LEFT, LEARNERS_TOP + 9, PAGE_GRAY, PAGE_SHADOW, COMPOUND_STRING("No one in your party"));
        PagePrint(FONT_SMALL_NARROW, FACTS_LEFT, LEARNERS_TOP + 20, PAGE_GRAY, PAGE_SHADOW, COMPOUND_STRING("can learn it."));
        return;
    }
    if (learners > 4 || (learners == 4 && party == 4)) // more pictures than fit side by side
    {
        PagePrint(FONT_SMALL_NARROW, FACTS_LEFT, LEARNERS_TOP + 9, PAGE_GRAY, PAGE_SHADOW, learners == party ? COMPOUND_STRING("Everyone in your party") : COMPOUND_STRING("Everyone can learn it"));
        if (learners == party)
        {
            StringCopy(gStringVar1, COMPOUND_STRING("can learn it."));
        }
        else
        {
            GetMonNickname(&gParties[B_TRAINER_PLAYER][out], gStringVar2);
            StringExpandPlaceholders(gStringVar1, COMPOUND_STRING("except {STR_VAR_2}."));
        }
        PagePrint(FONT_SMALL_NARROW, FACTS_LEFT, LEARNERS_TOP + 20, PAGE_GRAY, PAGE_SHADOW, gStringVar1);
        return;
    }
    PagePrint(FONT_SMALL_NARROW, FACTS_LEFT, LEARNERS_TOP, PAGE_GRAY, PAGE_SHADOW, COMPOUND_STRING("Can learn it"));
    for (u32 i = 0, x = learners > 3 ? CARD_LEFT + 15 : FACTS_LEFT + 14; i < PARTY_SIZE; i++)
    {
        struct Pokemon *mon = &gParties[B_TRAINER_PLAYER][i];
        enum Species species = GetMonData(mon, MON_DATA_SPECIES);

        if (!CanTeachFromMart(mon, move))
            continue;
        LoadMonIconPalette(species);
        sShopData->learnerSpriteIds[i] = CreateMonIcon(species, SpriteCallbackDummy, x, 127, 0, GetMonData(mon, MON_DATA_PERSONALITY));
        x += learners > 3 ? 28 : 32;
    }
}

static void PageDrawButton(u32 x, const u8 *button, const u8 *word)
{
    PageBox(PAGE_WHITE, x, 148, 9, 10);
    PagePrint(FONT_SMALL_NARROW, x + 2, 147, PAGE_ACCENT, PAGE_WHITE, button);
    PagePrint(FONT_SMALL_NARROW, x + 12, 147, PAGE_WHITE, PAGE_DEEP, word);
}

// While the clerk asks something, the lower half of the card stays clear for the number and the YES/NO box.
static void PageDrawFacts(s32 item, bool32 asking)
{
    const u8 *description = gText_QuitShopping;

    for (u32 i = 0; i < PARTY_SIZE; i++)
    {
        if (sShopData->learnerSpriteIds[i] != SPRITE_NONE)
            FreeAndDestroyMonIconSprite(&gSprites[sShopData->learnerSpriteIds[i]]);
        sShopData->learnerSpriteIds[i] = SPRITE_NONE;
    }
    PageCard(CARD_LEFT, CARD_WIDTH);
    if (item != LIST_CANCEL)
        description = sMartInfo.martType == MART_TYPE_NORMAL ? GetItemDescription(item) : gDecorations[item].description;
    if (IsTM(item))
    {
        PageDrawTMFacts(ItemIdToBattleMoveId(item), asking);
    }
    else if (sMartInfo.martType == MART_TYPE_NORMAL && item != LIST_CANCEL)
    {
        ConvertIntToDecimalStringN(gStringVar1, CountTotalItemQuantityInBag(item), STR_CONV_MODE_LEFT_ALIGN, MAX_ITEM_DIGITS + 1);
        PagePrint(FONT_NARROW, FACTS_LEFT + 34, 30, PAGE_GRAY, PAGE_SHADOW, COMPOUND_STRING("In Bag"));
        PagePrintRight(FONT_NARROW, FACTS_RIGHT, 30, PAGE_INK, PAGE_SHADOW, gStringVar1);
    }
    FillWindowPixelRect(WIN_PAGE, PIXEL_FILL(PAGE_SHADOW), FACTS_LEFT, IsTM(item) ? 50 : 56, FACTS_WIDTH, 1);
    FillWindowPixelRect(WIN_PAGE, PIXEL_FILL(PAGE_ACCENT), 0, 146, 240, 14);
    if (asking)
        return;
    PagePrintDescription(description, IsTM(item) ? TM_LINES : ITEM_LINES);
    PageDrawButton(6, COMPOUND_STRING("A"), COMPOUND_STRING("BUY"));
    PageDrawButton(44, COMPOUND_STRING("B"), COMPOUND_STRING("LEAVE"));
    if (sMartInfo.itemCount + 1 > gMultiuseListMenuTemplate.maxShowed) // LEFT and RIGHT turn a page
    {
        PageBox(PAGE_WHITE, 96, 148, 17, 10);
        PagePrint(FONT_SMALL_NARROW, 97, 147, PAGE_ACCENT, PAGE_WHITE, COMPOUND_STRING("{LEFT_ARROW}{RIGHT_ARROW}"));
        PagePrint(FONT_SMALL_NARROW, 116, 147, PAGE_WHITE, PAGE_DEEP, COMPOUND_STRING("PAGE"));
    }
}

static void BuyMenuPrintItemDescriptionAndShowItemIcon(s32 item, bool8 onInit, struct ListMenu *list)
{
    if (onInit != TRUE)
        PlaySE(SE_SELECT);

    if (item != LIST_CANCEL)
        BuyMenuAddItemIcon(item, sShopData->iconSlot);
    else
        BuyMenuAddItemIcon(ITEM_LIST_END, sShopData->iconSlot);

    BuyMenuRemoveItemIcon(item, sShopData->iconSlot ^ 1);
    sShopData->iconSlot ^= 1;
    PageDrawListCard(list->selectedRow, list->scrollOffset);
    PageDrawFacts(item, FALSE);
    CopyWindowToVram(WIN_PAGE, COPYWIN_GFX);
}

static void BuyMenuPrintPriceInList(u8 windowId, u32 itemId, u8 y)
{
    u8 x;

    if (itemId != LIST_CANCEL)
    {
        if (sMartInfo.martType == MART_TYPE_NORMAL)
        {
            ConvertIntToDecimalStringN(
                gStringVar1,
                GetItemPrice(itemId) >> IsPokeNewsActive(POKENEWS_SLATEPORT),
                STR_CONV_MODE_LEFT_ALIGN,
                6);
        }
        else
        {
            ConvertIntToDecimalStringN(
                gStringVar1,
                gDecorations[itemId].price,
                STR_CONV_MODE_LEFT_ALIGN,
                6);
        }

        if (GetItemImportance(itemId) && (CheckBagHasItem(itemId, 1) || CheckPCHasItem(itemId, 1)))
            StringCopy(gStringVar4, COMPOUND_STRING("OWNED"));
        else
            StringExpandPlaceholders(gStringVar4, gText_PokedollarVar1);
        x = GetStringRightAlignXOffset(FONT_NARROW, gStringVar4, 102);
        AddTextPrinterParameterized4(windowId, FONT_NARROW, x, y, 0, 0, sShopBuyMenuTextColors[COLORID_ITEM_LIST], TEXT_SKIP_DRAW, gStringVar4);
    }
}

static void BuyMenuAddItemIcon(enum Item item, u8 iconSlot)
{
    u8 spriteId;
    u8 *spriteIdPtr = &sShopData->itemSpriteIds[iconSlot];
    if (*spriteIdPtr != SPRITE_NONE)
        return;

    if (sMartInfo.martType == MART_TYPE_NORMAL || item == ITEM_LIST_END)
    {
        spriteId = AddItemIconSprite(iconSlot + TAG_ITEM_ICON_BASE, iconSlot + TAG_ITEM_ICON_BASE, item);
        if (spriteId != MAX_SPRITES)
        {
            *spriteIdPtr = spriteId;
            gSprites[spriteId].x2 = FACTS_LEFT + 16;
            gSprites[spriteId].y2 = 39;
        }
    }
    else
    {
        spriteId = AddDecorationIconObject(item, FACTS_LEFT + 12, 35, 1, iconSlot + TAG_ITEM_ICON_BASE, iconSlot + TAG_ITEM_ICON_BASE);
        if (spriteId != MAX_SPRITES)
            *spriteIdPtr = spriteId;
    }
}

static void BuyMenuRemoveItemIcon(enum Item item, u8 iconSlot)
{
    u8 *spriteIdPtr = &sShopData->itemSpriteIds[iconSlot];
    if (*spriteIdPtr == SPRITE_NONE)
        return;

    FreeSpriteTilesByTag(iconSlot + TAG_ITEM_ICON_BASE);
    FreeSpritePaletteByTag(iconSlot + TAG_ITEM_ICON_BASE);
    DestroySprite(&gSprites[*spriteIdPtr]);
    *spriteIdPtr = SPRITE_NONE;
}

static void BuyMenuInitBgs(void)
{
    ResetBgsAndClearDma3BusyFlags(0);
    InitBgsFromTemplates(0, sShopBuyMenuBgTemplates, ARRAY_COUNT(sShopBuyMenuBgTemplates));
    SetGpuReg(REG_OFFSET_BG0HOFS, 0);
    SetGpuReg(REG_OFFSET_BG0VOFS, 0);
    SetGpuReg(REG_OFFSET_BG1HOFS, 0);
    SetGpuReg(REG_OFFSET_BG1VOFS, 0);
    SetGpuReg(REG_OFFSET_BG2HOFS, 0);
    SetGpuReg(REG_OFFSET_BG2VOFS, 0);
    SetGpuReg(REG_OFFSET_BG3HOFS, 0);
    SetGpuReg(REG_OFFSET_BG3VOFS, 0);
    SetGpuReg(REG_OFFSET_BLDCNT, 0);
    SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_MODE_0 | DISPCNT_OBJ_ON | DISPCNT_OBJ_1D_MAP);
    ShowBg(0);
    ShowBg(1);
}

static void BuyMenuInitWindows(void)
{
    InitWindows(sShopBuyMenuWindowTemplates);
    DeactivateAllTextPrinters();
    LoadUserWindowBorderGfx(WIN_ITEM_LIST, 1, BG_PLTT_ID(13));
    LoadMessageBoxGfx(WIN_ITEM_LIST, 0xA, BG_PLTT_ID(14));
    PutWindowTilemap(WIN_PAGE);
    PutWindowTilemap(WIN_ITEM_LIST);
}

static void BuyMenuPrint(u8 windowId, const u8 *text, u8 x, u8 y, s8 speed, u8 colorSet)
{
    AddTextPrinterParameterized4(windowId, FONT_NORMAL, x, y, 0, 0, sShopBuyMenuTextColors[colorSet], speed, text);
}

static void BuyMenuDisplayMessage(u8 taskId, const u8 *text, TaskFunc callback)
{
    DisplayMessageAndContinueTask(taskId, WIN_MESSAGE, 10, 14, FONT_NORMAL, GetPlayerTextSpeedDelay(), text, callback);
    if (sShopData->selectedRow != 5) // the message box cuts this row in two
        FillBgTilemapBufferRect_Palette0(0, 0, 1, 13, 14, 1);
    ScheduleBgCopyTilemapToVram(0);
}

static void BuyMenuDrawGraphics(void)
{
    PageLoadColors();
    FillWindowPixelBuffer(WIN_PAGE, PIXEL_FILL(PAGE_PAPER));
    PageDrawHeader();
    CopyWindowToVram(WIN_PAGE, COPYWIN_FULL); // the cards come with the list (BuyMenuPrintItemDescriptionAndShowItemIcon)
    ScheduleBgCopyTilemapToVram(0);
}

static void Task_BuyMenu(u8 taskId)
{
    s16 *data = gTasks[taskId].data;

    if (!gPaletteFade.active)
    {
        s32 itemId = ListMenu_ProcessInput(tListTaskId);
        ListMenuGetScrollAndRow(tListTaskId, &sShopData->scrollOffset, &sShopData->selectedRow);

        switch (itemId)
        {
        case LIST_NOTHING_CHOSEN:
            break;
        case LIST_CANCEL:
            PlaySE(SE_SELECT);
            ExitBuyMenu(taskId);
            break;
        default:
            PlaySE(SE_SELECT);
            tItemId = itemId;
            PageDrawFacts(itemId, TRUE);
            CopyWindowToVram(WIN_PAGE, COPYWIN_GFX);

            if (sMartInfo.martType == MART_TYPE_NORMAL)
                sShopData->totalCost = (GetItemPrice(itemId) >> IsPokeNewsActive(POKENEWS_SLATEPORT));
            else
                sShopData->totalCost = gDecorations[itemId].price;

            if (GetItemImportance(itemId) && (CheckBagHasItem(itemId, 1) || CheckPCHasItem(itemId, 1)))
                BuyMenuDisplayMessage(taskId, gText_ThatItemIsSoldOut, BuyMenuReturnToItemList);
            else if (!IsEnoughMoney(&gSaveBlock1Ptr->money, sShopData->totalCost))
            {
                BuyMenuDisplayMessage(taskId, gText_YouDontHaveMoney, BuyMenuReturnToItemList);
            }
            else
            {
                if (sMartInfo.martType == MART_TYPE_NORMAL)
                {
                    CopyItemName(itemId, gStringVar1);
                    if (GetItemPocket(itemId) == POCKET_TM_HM) // Monotype: by its move, as in the list
                        StringCopy(gStringVar1, GetMoveName(ItemIdToBattleMoveId(itemId)));
                    if (GetItemImportance(itemId))
                    {
                        ConvertIntToDecimalStringN(gStringVar2, sShopData->totalCost, STR_CONV_MODE_LEFT_ALIGN, 6);
                        StringExpandPlaceholders(gStringVar4, gText_YouWantedVar1ThatllBeVar2);
                        tItemCount = 1;
                        sShopData->totalCost = (GetItemPrice(tItemId) >> IsPokeNewsActive(POKENEWS_SLATEPORT)) * tItemCount;
                        BuyMenuDisplayMessage(taskId, gStringVar4, BuyMenuConfirmPurchase);
                    }
                    else if (GetItemPocket(itemId) == POCKET_TM_HM)
                    {
                        StringCopy(gStringVar2, GetMoveName(ItemIdToBattleMoveId(itemId)));
                        BuyMenuDisplayMessage(taskId, gText_Var1CertainlyHowMany2, Task_BuyHowManyDialogueInit);
                    }
                    else
                    {
                        BuyMenuDisplayMessage(taskId, gText_Var1CertainlyHowMany, Task_BuyHowManyDialogueInit);
                    }
                }
                else
                {
                    StringCopy(gStringVar1, gDecorations[itemId].name);
                    ConvertIntToDecimalStringN(gStringVar2, sShopData->totalCost, STR_CONV_MODE_LEFT_ALIGN, MAX_MONEY_DIGITS);

                    if (sMartInfo.martType == MART_TYPE_DECOR)
                        StringExpandPlaceholders(gStringVar4, gText_Var1IsItThatllBeVar2);
                    else // MART_TYPE_DECOR2
                        StringExpandPlaceholders(gStringVar4, gText_YouWantedVar1ThatllBeVar2);

                    BuyMenuDisplayMessage(taskId, gStringVar4, BuyMenuConfirmPurchase);
                }
            }
            break;
        }
    }
}

static void Task_BuyHowManyDialogueInit(u8 taskId)
{
    s16 *data = gTasks[taskId].data;

    u16 maxQuantity;

    // Monotype: how many are in the Bag stands beside the item's picture all the time (PageDrawFacts).
    tItemCount = 1;
    DrawStdFrameWithCustomTileAndPalette(WIN_QUANTITY_PRICE, FALSE, 1, 13);
    BuyMenuPrintItemQuantityAndPrice(taskId);
    ScheduleBgCopyTilemapToVram(0);

    // Avoid division by zero in-case something costs 0 pokedollars.
    if (sShopData->totalCost == 0)
        maxQuantity = MAX_BAG_ITEM_CAPACITY;
    else
        maxQuantity = GetMoney(&gSaveBlock1Ptr->money) / sShopData->totalCost;

    if (maxQuantity > MAX_BAG_ITEM_CAPACITY)
        sShopData->maxQuantity = MAX_BAG_ITEM_CAPACITY;
    else
        sShopData->maxQuantity = maxQuantity;

    gTasks[taskId].func = Task_BuyHowManyDialogueHandleInput;
}

static void Task_BuyHowManyDialogueHandleInput(u8 taskId)
{
    s16 *data = gTasks[taskId].data;

    if (AdjustQuantityAccordingToDPadInput(&tItemCount, sShopData->maxQuantity) == TRUE)
    {
        sShopData->totalCost = (GetItemPrice(tItemId) >> IsPokeNewsActive(POKENEWS_SLATEPORT)) * tItemCount;
        BuyMenuPrintItemQuantityAndPrice(taskId);
    }
    else
    {
        if (JOY_NEW(A_BUTTON))
        {
            PlaySE(SE_SELECT);
            ClearStdWindowAndFrameToTransparent(WIN_QUANTITY_PRICE, FALSE);
            ClearWindowTilemap(WIN_QUANTITY_PRICE);
            PutWindowTilemap(WIN_ITEM_LIST);
            CopyItemName(tItemId, gStringVar1);
            ConvertIntToDecimalStringN(gStringVar2, tItemCount, STR_CONV_MODE_LEFT_ALIGN, MAX_ITEM_DIGITS);
            ConvertIntToDecimalStringN(gStringVar3, sShopData->totalCost, STR_CONV_MODE_LEFT_ALIGN, MAX_MONEY_DIGITS);
            BuyMenuDisplayMessage(taskId, gText_Var1AndYouWantedVar2, BuyMenuConfirmPurchase);
        }
        else if (JOY_NEW(B_BUTTON))
        {
            PlaySE(SE_SELECT);
            ClearStdWindowAndFrameToTransparent(WIN_QUANTITY_PRICE, FALSE);
            ClearWindowTilemap(WIN_QUANTITY_PRICE);
            BuyMenuReturnToItemList(taskId);
        }
    }
}

static void BuyMenuConfirmPurchase(u8 taskId)
{
    CreateYesNoMenuWithCallbacks(taskId, &sShopBuyMenuYesNoWindowTemplates, 1, 0, 0, 1, 13, &sShopPurchaseYesNoFuncs);
}

static void BuyMenuTryMakePurchase(u8 taskId)
{
    s16 *data = gTasks[taskId].data;

    PutWindowTilemap(WIN_ITEM_LIST);

    if (sMartInfo.martType == MART_TYPE_NORMAL)
    {
        if (AddBagItem(tItemId, tItemCount) == TRUE)
        {
            GetSetItemObtained(tItemId, FLAG_SET_ITEM_OBTAINED);
            RecordItemPurchase(taskId);
            BuyMenuDisplayMessage(taskId, gText_HereYouGoThankYou, BuyMenuSubtractMoney);
        }
        else
        {
            BuyMenuDisplayMessage(taskId, gText_NoMoreRoomForThis, BuyMenuReturnToItemList);
        }
    }
    else
    {
        if (DecorationAdd(tItemId))
        {
            if (sMartInfo.martType == MART_TYPE_DECOR)
                BuyMenuDisplayMessage(taskId, gText_ThankYouIllSendItHome, BuyMenuSubtractMoney);
            else // MART_TYPE_DECOR2
                BuyMenuDisplayMessage(taskId, gText_ThanksIllSendItHome, BuyMenuSubtractMoney);
        }
        else
        {
            BuyMenuDisplayMessage(taskId, gText_SpaceForVar1Full, BuyMenuReturnToItemList);
        }
    }
}

static void BuyMenuSubtractMoney(u8 taskId)
{
    IncrementGameStat(GAME_STAT_SHOPPED);
    RemoveMoney(&gSaveBlock1Ptr->money, sShopData->totalCost);
    PlaySE(SE_SHOP);
    PageDrawHeader();
    CopyWindowToVram(WIN_PAGE, COPYWIN_GFX);

    if (sMartInfo.martType == MART_TYPE_NORMAL)
        gTasks[taskId].func = Task_ReturnToItemListAfterItemPurchase;
    else
        gTasks[taskId].func = Task_ReturnToItemListAfterDecorationPurchase;
}

static void Task_ReturnToItemListAfterItemPurchase(u8 taskId)
{
    s16 *data = gTasks[taskId].data;

    if (JOY_NEW(A_BUTTON | B_BUTTON))
    {
        u16 premierBallsToAdd = tItemCount / 10;
        if (premierBallsToAdd >= 1
         && ((I_PREMIER_BALL_BONUS <= GEN_7 && tItemId == ITEM_POKE_BALL)
          || (I_PREMIER_BALL_BONUS >= GEN_8 && (GetItemPocket(tItemId) == POCKET_POKE_BALLS))))
        {
            u32 spaceAvailable = GetFreeSpaceForItemInBag(ITEM_PREMIER_BALL);
            if (spaceAvailable < premierBallsToAdd)
                premierBallsToAdd = spaceAvailable;
        }
        else
        {
            premierBallsToAdd = 0;
        }

        PlaySE(SE_SELECT);
        AddBagItem(ITEM_PREMIER_BALL, premierBallsToAdd);
        if (premierBallsToAdd > 0)
        {
            ConvertIntToDecimalStringN(gStringVar1, premierBallsToAdd, STR_CONV_MODE_LEFT_ALIGN, MAX_ITEM_DIGITS);
            BuyMenuDisplayMessage(taskId, (premierBallsToAdd >= 2 ? gText_ThrowInPremierBalls : gText_ThrowInPremierBall), BuyMenuReturnToItemList);
        }
        else
        {
            BuyMenuReturnToItemList(taskId);
        }
    }
}

static void Task_ReturnToItemListAfterDecorationPurchase(u8 taskId)
{
    if (JOY_NEW(A_BUTTON | B_BUTTON))
    {
        PlaySE(SE_SELECT);
        BuyMenuReturnToItemList(taskId);
    }
}

static void BuyMenuReturnToItemList(u8 taskId)
{
    s16 *data = gTasks[taskId].data;

    ClearDialogWindowAndFrameToTransparent(WIN_MESSAGE, FALSE);
    RedrawListMenu(tListTaskId);
    PutWindowTilemap(WIN_ITEM_LIST);
    PageDrawFacts(tItemId, FALSE); // the count, or who still has to learn it
    CopyWindowToVram(WIN_PAGE, COPYWIN_GFX);
    ScheduleBgCopyTilemapToVram(0);
    gTasks[taskId].func = Task_BuyMenu;
}

static void BuyMenuPrintItemQuantityAndPrice(u8 taskId)
{
    s16 *data = gTasks[taskId].data;

    FillWindowPixelBuffer(WIN_QUANTITY_PRICE, PIXEL_FILL(1));
    PrintMoneyAmount(WIN_QUANTITY_PRICE, CalculateMoneyTextHorizontalPosition(sShopData->totalCost), 1, sShopData->totalCost, TEXT_SKIP_DRAW);
    ConvertIntToDecimalStringN(gStringVar1, tItemCount, STR_CONV_MODE_LEADING_ZEROS, MAX_ITEM_DIGITS);
    StringExpandPlaceholders(gStringVar4, gText_xVar1);
    BuyMenuPrint(WIN_QUANTITY_PRICE, gStringVar4, 0, 1, 0, COLORID_NORMAL);
}

static void ExitBuyMenu(u8 taskId)
{
    gFieldCallback = MapPostLoadHook_ReturnToShopMenu;
    BeginNormalPaletteFade(PALETTES_ALL, 0, 0, 16, RGB_BLACK);
    gTasks[taskId].func = Task_ExitBuyMenu;
}

static void Task_ExitBuyMenu(u8 taskId)
{
    if (!gPaletteFade.active)
    {
        BuyMenuFreeMemory();
        SetMainCallback2(CB2_ReturnToField);
        DestroyTask(taskId);
    }
}

static void ClearItemPurchases(void)
{
    sPurchaseHistoryId = 0;
    memset(gMartPurchaseHistory, 0, sizeof(gMartPurchaseHistory));
}

static void RecordItemPurchase(u8 taskId)
{
    s16 *data = gTasks[taskId].data;

    u16 i;

    for (i = 0; i < ARRAY_COUNT(gMartPurchaseHistory); i++)
    {
        if (gMartPurchaseHistory[i].itemId == tItemId && gMartPurchaseHistory[i].quantity != 0)
        {
            if (gMartPurchaseHistory[i].quantity + tItemCount > 255)
                gMartPurchaseHistory[i].quantity = 255;
            else
                gMartPurchaseHistory[i].quantity += tItemCount;
            return;
        }
    }

    if (sPurchaseHistoryId < ARRAY_COUNT(gMartPurchaseHistory))
    {
        gMartPurchaseHistory[sPurchaseHistoryId].itemId = tItemId;
        gMartPurchaseHistory[sPurchaseHistoryId].quantity = tItemCount;
        sPurchaseHistoryId++;
    }
}

#undef tItemCount
#undef tItemId
#undef tListTaskId
#undef tCallbackHi
#undef tCallbackLo

void CreatePokemartMenu(const u16 *itemsForSale)
{
    CreateShopMenu(MART_TYPE_NORMAL);
    SetShopItemsForSale(itemsForSale);
    ClearItemPurchases();
    SetShopMenuCallback(ScriptContext_Enable);
}

void CreateDecorationShop1Menu(const u16 *itemsForSale)
{
    CreateShopMenu(MART_TYPE_DECOR);
    SetShopItemsForSale(itemsForSale);
    SetShopMenuCallback(ScriptContext_Enable);
}

void CreateDecorationShop2Menu(const u16 *itemsForSale)
{
    CreateShopMenu(MART_TYPE_DECOR2);
    SetShopItemsForSale(itemsForSale);
    SetShopMenuCallback(ScriptContext_Enable);
}
