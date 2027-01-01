#ifndef GUARD_MONOTYPE_PARTY_GRID_H
#define GUARD_MONOTYPE_PARTY_GRID_H

#define PARTY_CARD_TILE       62 // dev_scripts/monotype_party_gfx.py
#define PARTY_CARD_WIDTH      15
#define PARTY_CARD_HEIGHT     6
#define PARTY_CARD_BAR_WIDTH  34 // HP and EXP, without the HP bar's frame

// Colours of a card's palette that the base's boxes use for other art, and the ids they are loaded from (the script's PAL)
#define PARTY_CARD_EXP        3
#define PARTY_CARD_EXP_REST   15
#define PARTY_CARD_EXP_ID      164
#define PARTY_CARD_EXP_REST_ID 165
#define PARTY_CARD_NO_MON_ID   166
#define PARTY_CARD_PAGE_ID     62

// As MENU_DIR_* in src/party_menu.c
#define PARTY_GRID_DOWN   1
#define PARTY_GRID_UP    -1
#define PARTY_GRID_RIGHT  2
#define PARTY_GRID_LEFT  -2

bool32 MonotypePartyGridLayout(u32 layout);
void MonotypePartyDrawCard(u32 windowId);
void MonotypePartyItemWords(u32 windowId, enum Item item);
u32 MonotypePartyExpWidth(struct Pokemon *mon, u32 width);
void MonotypePartyExpBar(u32 windowId, struct Pokemon *mon);
s8 MonotypePartyGridStep(s8 slot, s32 dir, u32 count, bool32 confirm, u32 column);
u32 MonotypePartyCardCell(u32 layout, u32 slot);
s8 MonotypePartyTagStep(s8 slot, s32 dir, u32 taken, u32 last);
void MonotypePartySlideCard(u32 windowId, u32 right);

#endif // GUARD_MONOTYPE_PARTY_GRID_H
