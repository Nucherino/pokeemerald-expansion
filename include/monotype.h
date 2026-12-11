#ifndef GUARD_MONOTYPE_H
#define GUARD_MONOTYPE_H

extern const u16 gMonotypeStarters[NUMBER_OF_MON_TYPES][3];
extern const u16 gMonotypeEarlyWildMons[NUMBER_OF_MON_TYPES][2];
extern const u16 gMonotypeLegendaries[NUMBER_OF_MON_TYPES];

bool32 IsBoxMonAllowedInParty(struct BoxPokemon *boxMon);
enum Species GetMonotypeStarter(u32 starterId);
enum Species GetMonotypeEarlyWildMon(enum Species species);

#endif // GUARD_MONOTYPE_H
