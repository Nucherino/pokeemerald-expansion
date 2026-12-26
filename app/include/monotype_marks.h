#ifndef GUARD_MONOTYPE_MARKS_H
#define GUARD_MONOTYPE_MARKS_H

#include "constants/field_move.h"

// Three small marks on the base's screens (src/monotype/dex_chip.c, field_moves.c, mega_tab.c).

// The Pokédex list: a number of the player's type, on a filled chip. x, y: where the number's text cell begins.
void MonotypeDexNumberChip(u32 windowId, const u8 *number, u32 x, u32 y);

// The party menu: a field move that does nothing where the player stands is pale grey.
#define MONOTYPE_TEXT_GREY         14 // in the menu text's palette, which uses neither slot for anything else
#define MONOTYPE_TEXT_GREY_SHADOW  15

bool32 MonotypeFieldMoveWorksHere(enum FieldMove fieldMove);
void MonotypeLoadFieldMoveGreys(u32 paletteOffset);

// Battle: the START MEGA tab on the Mega trigger.
#define MONOTYPE_MEGA_TAB_TAG      0xE724 // beside the move menu's other tabs (src/battle_interface.c)

void MonotypeMegaTabShow(enum BattlerId battler);
void MonotypeMegaTabDestroy(void);
u32 MonotypeMegaTabSpriteId(void); // MAX_SPRITES while there is none

#endif // GUARD_MONOTYPE_MARKS_H
