#include "global.h"
#include "event_data.h"
#include "field_effect.h"
#include "field_move.h"
#include "fldeff.h"
#include "link.h"
#include "menu_helpers.h"
#include "palette.h"
#include "party_menu.h"
#include "constants/rgb.h"
#include "monotype_marks.h"

// Monotype (UI-010): every Pokémon offers Fly and Flash, so a move's line says nothing about whether it works here.
// The party menu prints it pale grey when choosing it would only say that it can't be used.

// As CursorCb_FieldMove (src/party_menu.c) answers for the Pokémon the party menu's cursor is on.
bool32 MonotypeFieldMoveWorksHere(enum FieldMove fieldMove)
{
    if (gFieldMoveInfo[fieldMove].fieldMoveFunc == NULL || MenuHelpers_IsLinkActive() || InUnionRoom()
     || !IsFieldMoveUnlocked(fieldMove))
        return FALSE;

    // The move's own function both answers and prepares its use: what it prepared is put back.
    void (*callback)(void) = gPostMenuFieldCallback;
    bool8 (*callback2)(void) = gFieldCallback2;
    u16 result = gSpecialVar_Result, lastTalked = gSpecialVar_LastTalked;
    struct MapPosition facing = gPlayerFacingPosition;
    bool32 works = SetUpFieldMove(fieldMove);

    gPostMenuFieldCallback = callback;
    gFieldCallback2 = callback2;
    gSpecialVar_Result = result;
    gSpecialVar_LastTalked = lastTalked;
    gPlayerFacingPosition = facing;
    return works;
}

void MonotypeLoadFieldMoveGreys(u32 paletteOffset)
{
    static const u16 greys[] =
    {
        [MONOTYPE_TEXT_GREY - MONOTYPE_TEXT_GREY] = RGB(21, 21, 22),
        [MONOTYPE_TEXT_GREY_SHADOW - MONOTYPE_TEXT_GREY] = RGB(28, 28, 28),
    };

    LoadPalette(greys, paletteOffset + MONOTYPE_TEXT_GREY, sizeof(greys));
}
