#ifndef GUARD_MONOTYPE_H
#define GUARD_MONOTYPE_H

// What happens to a party Pokémon when it evolves.
enum MonotypeEvoResult
{
    MONOTYPE_EVO_STAYS,      // still your type, no type picked yet, or the PC is full
    MONOTYPE_EVO_TO_PC,      // evolves out of your type and goes to the PC
    MONOTYPE_EVO_STAYS_LAST, // evolves out of your type, but it's your last Pokémon able to battle
};

extern const u16 gMonotypeStarters[NUMBER_OF_MON_TYPES][3];
extern const u16 gMonotypeEarlyWildMons[NUMBER_OF_MON_TYPES][2];
extern const u16 gMonotypeLegendaries[NUMBER_OF_MON_TYPES];

extern const u8 gText_MonotypeWrongType[];
extern const u8 gText_MonotypeEvoWarning[];
extern const u8 gText_MonotypeEvoSentToPC[];
extern const u8 gText_MonotypeEvoLastMon[];
extern const u8 gText_MonotypeStoneWarning[];

bool32 IsSpeciesAllowedInParty(enum Species species);
bool32 IsBoxMonAllowedInParty(struct BoxPokemon *boxMon);
bool32 IsMonotypeSpecies(enum Species species);
bool32 IsPartyFormChangeBlocked(struct BoxPokemon *boxMon, enum Species targetSpecies);
bool32 IsHeldItemBlockedByMonotype(struct Pokemon *mon, enum Item item);
enum MonotypeEvoResult GetMonotypeEvolutionResult(u32 partyId, enum Species postEvoSpecies);
void SendPartyMonToPC(u32 partyId);
enum Species GetMonotypeStarter(u32 starterId);
enum Species GetMonotypeFirstBattleMon(void);
enum Species GetMonotypeEarlyWildMon(enum Species species);

#endif // GUARD_MONOTYPE_H
