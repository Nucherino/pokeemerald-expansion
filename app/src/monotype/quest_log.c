#include "global.h"
#include "bg.h"
#include "event_data.h"
#include "gpu_regs.h"
#include "main.h"
#include "malloc.h"
#include "menu.h"
#include "monotype.h"
#include "overworld.h"
#include "palette.h"
#include "scanline_effect.h"
#include "sound.h"
#include "sprite.h"
#include "string_util.h"
#include "task.h"
#include "text.h"
#include "window.h"
#include "constants/monotype_quests.h"
#include "constants/rgb.h"
#include "constants/songs.h"

// The quest log, from QUESTS in the start menu: one page. The list is on top, with what there is to
// collect first, then what is open, then what is done, each with its mark; what to do for the entry under the
// cursor is written below it, so nothing has to be opened. A turns that text's page if it is longer than the box.

#define ROWS         5
#define ROW_TOP      18
#define ROW_HEIGHT   13
#define PANEL_TOP    86
#define PANEL_LINES  4
#define LINE_HEIGHT  14
#define TEXT_WIDTH   220
#define FOOTER_TOP   146

// What BufferMonotypeQuestEntry says of an entry (src/monotype/mentor.c).
#define STATE_HIDDEN 0
#define STATE_OPEN   1
#define STATE_DONE   2
#define STATE_READY  3

enum
{
    INK_NONE,
    INK_PAGE,
    INK_WHITE,
    INK_DARK,
    INK_SHADOW,
    INK_EDGE,
    INK_ACCENT,
    INK_PALE,
    INK_REWARD,
    INK_DONE,
    INK_GRAY,
    INK_DEEP,
    INK_PALE_SHADOW,
};

struct QuestLog
{
    u8 entries[QUEST_COUNT];
    u8 states[QUEST_COUNT];
    bool8 isNew[QUEST_COUNT];
    u8 count;
    u8 cursor;
    u8 top;
    u8 page;
    u8 pages;
    u8 tilemap[BG_SCREEN_SIZE];
};

static EWRAM_DATA struct QuestLog *sLog = NULL;

static const struct BgTemplate sBgTemplates[] =
{
    {
        .bg = 0,
        .charBaseIndex = 0,
        .mapBaseIndex = 31,
        .screenSize = 0,
        .paletteMode = 0,
        .priority = 0,
        .baseTile = 0
    },
};

static const struct WindowTemplate sWindowTemplates[] =
{
    {
        .bg = 0,
        .tilemapLeft = 0,
        .tilemapTop = 0,
        .width = 30,
        .height = 20,
        .paletteNum = 0,
        .baseBlock = 1,
    },
    DUMMY_WIN_TEMPLATE
};

static void Task_QuestLog(u8 taskId);

static void VBlankCB(void)
{
    LoadOam();
    ProcessSpriteCopyRequests();
    TransferPlttBuffer();
}

static void CB2_QuestLog(void)
{
    RunTasks();
    AnimateSprites();
    BuildOamBuffer();
    DoScheduledBgTilemapCopiesToVram();
    UpdatePaletteFade();
}

static void LoadColors(void)
{
    u16 accent = MonotypeTypeColor(VarGet(VAR_MONOTYPE));
    u16 colors[] =
    {
        [INK_NONE] = RGB(29, 30, 30),
        [INK_PAGE] = RGB(29, 30, 30),
        [INK_WHITE] = RGB_WHITE,
        [INK_DARK] = RGB(6, 7, 9),
        [INK_SHADOW] = RGB(26, 27, 28),
        [INK_EDGE] = RGB(22, 23, 25),
        [INK_ACCENT] = accent,
        [INK_PALE] = MonotypeDexShade(accent, 25, 0),
        [INK_REWARD] = RGB(27, 14, 2),
        [INK_DONE] = RGB(9, 20, 10),
        [INK_GRAY] = RGB(15, 16, 18),
        [INK_DEEP] = MonotypeDexShade(accent, 0, 10),
        [INK_PALE_SHADOW] = MonotypeDexShade(accent, 19, 0),
    };

    LoadPalette(colors, BG_PLTT_ID(0), sizeof(colors));
}

static void Print(u32 font, u32 x, u32 y, u32 ink, u32 shadow, const u8 *text)
{
    u8 color[3] = {TEXT_COLOR_TRANSPARENT, ink, shadow};

    AddTextPrinterParameterized4(0, font, x, y, 0, 0, color, TEXT_SKIP_DRAW, text);
}

static void FillBox(u32 ink, u32 x, u32 y, u32 width, u32 height)
{
    FillWindowPixelRect(0, PIXEL_FILL(ink), x + 1, y, width - 2, height);
    FillWindowPixelRect(0, PIXEL_FILL(ink), x, y + 1, width, height - 2);
}

static bool32 IsSeen(u32 quest)
{
    return (VarGet(quest < 16 ? VAR_MONOTYPE_QUESTS_SEEN_LO : VAR_MONOTYPE_QUESTS_SEEN_HI) >> (quest % 16)) & 1;
}

static void SetSeen(u32 quest)
{
    u32 var = quest < 16 ? VAR_MONOTYPE_QUESTS_SEEN_LO : VAR_MONOTYPE_QUESTS_SEEN_HI;

    VarSet(var, VarGet(var) | (1 << (quest % 16)));
}

// The entry at a place in the page's order: by id (which the "seen" bits keep), but LEGENDS right under Next Step,
// which sends the player to it (it came below the last row, and 52 playtest games missed it), and Field Moves right
// under the mentor, on the first page.
static u32 QuestAtPlace(u32 place)
{
    static const u8 first[] = {QUEST_STORY, QUEST_LEGENDS, QUEST_MENTOR, QUEST_FIELD_MOVES, QUEST_TRIALS, QUEST_POKEDEX, QUEST_TYPE_DEX, QUEST_DEN};

    return place < ARRAY_COUNT(first) ? first[place] : place - ARRAY_COUNT(first) + QUEST_SIDE;
}

// Which entries there are, in the order the page lists them.
static void ListEntries(void)
{
    static const u8 order[] = {STATE_READY, STATE_OPEN, STATE_DONE};

    sLog->count = 0;
    for (u32 i = 0; i < ARRAY_COUNT(order); i++)
    {
        for (u32 place = 0; place < QUEST_COUNT; place++)
        {
            u32 quest = QuestAtPlace(place);

            if (BufferMonotypeQuestEntry(quest) != order[i])
                continue;
            sLog->entries[sLog->count] = quest;
            sLog->states[sLog->count] = order[i];
            sLog->isNew[sLog->count] = order[i] == STATE_OPEN && !IsSeen(quest);
            sLog->count++;
        }
    }
}

static void DrawChip(u32 ink, u32 right, u32 y, const u8 *text)
{
    u32 width = GetStringWidth(FONT_SMALL_NARROW, text, 0) + 6;

    FillBox(ink, right - width, y, width, 11);
    Print(FONT_SMALL_NARROW, right - width + 3, y - 1, INK_WHITE, ink, text);
}

static void DrawList(void)
{
    FillWindowPixelRect(0, PIXEL_FILL(INK_PAGE), 0, ROW_TOP - 1, 240, PANEL_TOP - ROW_TOP);
    for (u32 row = 0; row < ROWS && sLog->top + row < sLog->count; row++)
    {
        u32 i = sLog->top + row, y = ROW_TOP + row * ROW_HEIGHT;
        bool32 chosen = i == sLog->cursor;

        BufferMonotypeQuestEntry(sLog->entries[i]);
        if (chosen)
        {
            FillBox(INK_ACCENT, 4, y - 1, 226, ROW_HEIGHT);
            FillBox(INK_PALE, 5, y, 224, ROW_HEIGHT - 2);
        }
        Print(FONT_NARROW, 10, y - 2, sLog->states[i] == STATE_DONE ? INK_GRAY : INK_DARK, chosen ? INK_PALE_SHADOW : INK_SHADOW, gStringVar1);
        if (sLog->states[i] == STATE_READY)
            DrawChip(INK_REWARD, 226, y, COMPOUND_STRING("REWARD"));
        else if (sLog->states[i] == STATE_DONE)
            DrawChip(INK_DONE, 226, y, COMPOUND_STRING("DONE"));
        else if (sLog->isNew[i])
            DrawChip(INK_ACCENT, 226, y, COMPOUND_STRING("NEW"));
    }
    if (sLog->count > ROWS) // where the list is
    {
        u32 height = ROWS * ROW_HEIGHT - 2, bar = max(height * ROWS / sLog->count, 6);

        FillWindowPixelRect(0, PIXEL_FILL(INK_EDGE), 233, ROW_TOP, 3, height);
        FillWindowPixelRect(0, PIXEL_FILL(INK_ACCENT), 233, ROW_TOP + (height - bar) * sLog->top / (sLog->count - ROWS), 3, bar);
    }
}

// Lays the text out again for the page's own width: as one run of text, or with each of its boxes (\p) on a line of its
// own, for an entry that is a list. Returns how many lines it takes.
static u32 WrapText(u8 *text, bool32 isList)
{
    u8 *line = text, *space = NULL;
    u32 lines = 1;

    for (u8 *at = text; ; at++)
    {
        bool32 breaks = isList && *at == CHAR_PROMPT_CLEAR;

        if (*at == CHAR_NEWLINE || *at == CHAR_PROMPT_SCROLL || *at == CHAR_PROMPT_CLEAR)
            *at = CHAR_SPACE;
        if (*at != CHAR_SPACE && *at != EOS)
            continue;

        u8 end = *at;

        *at = EOS;
        if (space != NULL && GetStringWidth(FONT_NARROW, line, 0) > TEXT_WIDTH)
        {
            *space = CHAR_NEWLINE;
            line = space + 1;
            lines++;
        }
        *at = end;
        space = at;
        if (end == EOS)
            return lines;
        if (breaks)
        {
            *at = CHAR_NEWLINE;
            line = at + 1;
            space = NULL;
            lines++;
        }
    }
}

static void DrawButton(u32 x, const u8 *button, const u8 *word)
{
    FillBox(INK_WHITE, x, FOOTER_TOP + 2, 9, 10);
    Print(FONT_SMALL_NARROW, x + 2, FOOTER_TOP + 1, INK_ACCENT, INK_WHITE, button);
    Print(FONT_SMALL_NARROW, x + 12, FOOTER_TOP + 1, INK_WHITE, INK_DEEP, word);
}

static void DrawText(void)
{
    u8 *line = gStringVar4;
    u32 lines;

    FillBox(INK_EDGE, 4, PANEL_TOP, 232, FOOTER_TOP - PANEL_TOP - 2);
    FillBox(INK_WHITE, 5, PANEL_TOP + 1, 230, FOOTER_TOP - PANEL_TOP - 4);
    BufferMonotypeQuestEntry(sLog->entries[sLog->cursor]);
    lines = WrapText(gStringVar4, sLog->entries[sLog->cursor] == QUEST_FIELD_MOVES);
    sLog->pages = (lines + PANEL_LINES - 1) / PANEL_LINES;
    for (u32 i = 0; i < lines; i++)
    {
        u8 *end = line;

        while (*end != CHAR_NEWLINE && *end != EOS)
            end++;
        if (i / PANEL_LINES == sLog->page)
        {
            u8 kept = *end;

            *end = EOS;
            Print(FONT_NARROW, 10, PANEL_TOP - 1 + (i % PANEL_LINES) * LINE_HEIGHT, INK_DARK, INK_SHADOW, line);
            *end = kept;
        }
        line = end + 1;
    }

    // The footer: the page, then the buttons, like the Pokédex's.
    FillWindowPixelRect(0, PIXEL_FILL(INK_ACCENT), 0, FOOTER_TOP, 240, 160 - FOOTER_TOP);
    DrawButton(6, COMPOUND_STRING("B"), COMPOUND_STRING("CLOSE"));
    if (sLog->pages > 1)
    {
        u8 text[32], *at = StringCopy(text, COMPOUND_STRING("READ ON  "));

        at = ConvertIntToDecimalStringN(at, sLog->page + 1, STR_CONV_MODE_LEFT_ALIGN, 1);
        *at++ = CHAR_SLASH;
        ConvertIntToDecimalStringN(at, sLog->pages, STR_CONV_MODE_LEFT_ALIGN, 1);
        DrawButton(60, COMPOUND_STRING("A"), text);
    }
    SetSeen(sLog->entries[sLog->cursor]); // its mark goes the next time the list is drawn from new
}

// The story's progress, not a count of entries (UI-023): Badges aren't entries, so "Done 0" after five of them read
// as progress lost.
static void DrawHeader(void)
{
    u8 text[32], *at = StringCopy(text, COMPOUND_STRING("Badges "));
    u32 badges = 0;

    for (u32 i = 0; i < NUM_BADGES; i++)
        badges += FlagGet(FLAG_BADGE01_GET + i);
    at = ConvertIntToDecimalStringN(at, badges, STR_CONV_MODE_LEFT_ALIGN, 1);
    *at++ = CHAR_SLASH;
    ConvertIntToDecimalStringN(at, NUM_BADGES, STR_CONV_MODE_LEFT_ALIGN, 1);
    FillWindowPixelRect(0, PIXEL_FILL(INK_ACCENT), 0, 0, 240, 15);
    Print(FONT_NORMAL, 6, 0, INK_WHITE, INK_DEEP, COMPOUND_STRING("QUESTS"));
    Print(FONT_SMALL_NARROW, 234 - GetStringWidth(FONT_SMALL_NARROW, text, 0), 1, INK_WHITE, INK_DEEP, text);
}

static void CB2_InitQuestLog(void)
{
    switch (gMain.state)
    {
    case 0:
        SetVBlankCallback(NULL);
        DmaClearLarge16(3, (void *)(VRAM), VRAM_SIZE, 0x1000);
        DmaClear32(3, OAM, OAM_SIZE);
        SetGpuReg(REG_OFFSET_DISPCNT, 0);
        ResetPaletteFade();
        ScanlineEffect_Stop();
        ResetTasks();
        ResetSpriteData();
        FreeAllSpritePalettes();
        ResetBgsAndClearDma3BusyFlags(0);
        InitBgsFromTemplates(0, sBgTemplates, ARRAY_COUNT(sBgTemplates));
        SetBgTilemapBuffer(0, sLog->tilemap);
        ChangeBgX(0, 0, BG_COORD_SET);
        ChangeBgY(0, 0, BG_COORD_SET);
        InitWindows(sWindowTemplates);
        DeactivateAllTextPrinters();
        ClearScheduledBgCopiesToVram();
        SetGpuReg(REG_OFFSET_BLDCNT, 0);
        SetGpuReg(REG_OFFSET_WININ, 0);
        SetGpuReg(REG_OFFSET_WINOUT, 0);
        gMain.state++;
        break;
    case 1:
        LoadColors();
        FillWindowPixelBuffer(0, PIXEL_FILL(INK_PAGE));
        ListEntries();
        DrawHeader();
        DrawList();
        DrawText();
        PutWindowTilemap(0);
        CopyWindowToVram(0, COPYWIN_FULL);
        gMain.state++;
        break;
    case 2:
        if (IsDma3ManagerBusyWithBgCopy())
            break;
        CreateTask(Task_QuestLog, 0);
        BeginNormalPaletteFade(PALETTES_ALL, 0, 16, 0, RGB_BLACK);
        SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_MODE_0 | DISPCNT_OBJ_ON | DISPCNT_OBJ_1D_MAP);
        ShowBg(0);
        SetVBlankCallback(VBlankCB);
        SetMainCallback2(CB2_QuestLog);
        break;
    }
}

static void Task_CloseQuestLog(u8 taskId)
{
    if (gPaletteFade.active)
        return;
    FreeAllWindowBuffers();
    TRY_FREE_AND_SET_NULL(sLog);
    DestroyTask(taskId);
    SetMainCallback2(CB2_ReturnToFieldContinueScriptPlayMapMusic);
}

static void Task_QuestLog(u8 taskId)
{
    u32 cursor = sLog->cursor;

    if (gPaletteFade.active)
        return;
    if (JOY_NEW(B_BUTTON | SELECT_BUTTON | START_BUTTON))
    {
        PlaySE(SE_SELECT);
        BeginNormalPaletteFade(PALETTES_ALL, 0, 0, 16, RGB_BLACK);
        gTasks[taskId].func = Task_CloseQuestLog;
        return;
    }
    if (JOY_NEW(A_BUTTON) && sLog->pages > 1)
    {
        PlaySE(SE_SELECT);
        sLog->page = (sLog->page + 1) % sLog->pages;
        DrawText();
        CopyWindowToVram(0, COPYWIN_GFX);
        return;
    }
    if (gMain.newAndRepeatedKeys & DPAD_DOWN)
        cursor = cursor + 1 < sLog->count ? cursor + 1 : JOY_NEW(DPAD_DOWN) ? 0 : cursor;
    else if (gMain.newAndRepeatedKeys & DPAD_UP)
        cursor = cursor > 0 ? cursor - 1 : JOY_NEW(DPAD_UP) ? sLog->count - 1 : cursor;
    if (cursor == sLog->cursor)
        return;
    PlaySE(SE_SELECT);
    sLog->isNew[sLog->cursor] = FALSE;
    sLog->cursor = cursor;
    sLog->page = 0;
    if (cursor < sLog->top)
        sLog->top = cursor;
    else if (cursor >= sLog->top + ROWS)
        sLog->top = cursor - ROWS + 1;
    DrawList();
    DrawText();
    CopyWindowToVram(0, COPYWIN_GFX);
}

// Special, behind a black screen; `waitstate` waits for the page to close.
void OpenMonotypeQuestLog(void)
{
    sLog = AllocZeroed(sizeof(*sLog));
    gMain.state = 0;
    SetMainCallback2(CB2_InitQuestLog);
}
