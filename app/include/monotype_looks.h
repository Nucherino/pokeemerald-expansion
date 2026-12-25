#ifndef GUARD_MONOTYPE_LOOKS_H
#define GUARD_MONOTYPE_LOOKS_H

// Looks proposed to the owner and not decided yet (tickets UI-011, UI-012, TXT-003). 0 is what the game does today.
// Change a number and run make. Once one is picked, keep its code and remove the switch with the others.

// The party menu's type chips: 0 today, 1 wider gap, 2 stacked at the row's right end, 3 small type symbols.
#define LOOK_PARTY_CHIPS 0

// The quest log's NEW: 0 today, 1 only what was added since the log was last opened, 2 gone once its row is selected,
// 3 a dot, with the rule of 1.
#define LOOK_QUEST_NEW 0

// The quest log's header: 0 "7 open   0 done", 1 "Open 7 / Done 0".
#define LOOK_QUEST_HEADER 0

// Norman with one to three Badges: 0 as today, 1 or 2 one more box (two wordings).
#define LOOK_NORMAN_FOUR 0

#endif // GUARD_MONOTYPE_LOOKS_H
