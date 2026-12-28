#ifndef GUARD_MONOTYPE_SIM_H
#define GUARD_MONOTYPE_SIM_H

// T2 balance simulator (debug builds). agents/sim/sim.py writes a request here through the emulator,
// the game builds a legal team, fights the trainer AI-vs-AI and writes the result back.
// agents/sim/sim.py unpacks this struct by offset: keep the two in step.
enum
{
    MONOTYPE_SIM_IDLE,
    MONOTYPE_SIM_REQUEST, // written by sim.py
    MONOTYPE_SIM_RUNNING,
    MONOTYPE_SIM_DONE,
};

enum
{
    MONOTYPE_SIM_STYLE_STAB,     // the four strongest attacks
    MONOTYPE_SIM_STYLE_COVERAGE, // the strongest attack of four different types
    MONOTYPE_SIM_STYLE_MIXED,    // three coverage attacks and a status move
    MONOTYPE_SIM_STYLE_RANDOM,   // the strongest attack and three random moves
    MONOTYPE_SIM_STYLES,         // the sim samples the four above
    MONOTYPE_SIM_STYLE_LEVEL_UP = MONOTYPE_SIM_STYLES, // the last four moves learned by level, like any early trainer
};

// What the simulated player took from the mentor, at a first try against a Gym (every other boss: nothing changes).
#define MONOTYPE_SIM_ADVISED (1 << 0) // caught the Pokémon advised for this Gym and taught each its advised TM
#define MONOTYPE_SIM_GYM_TM  (1 << 1) // also has the Gym TM, which the mentor hands over after a loss

struct MonotypeSimMon
{
    u16 species;
    u16 moves[MAX_MON_MOVES];
    u8 level;
    u8 unused;
    u16 item;
};

struct MonotypeSim
{
    u8 state;
    u8 type;
    u8 badges;
    s8 levelOffset; // from the trainer's highest level
    u8 partySize;
    u8 style;
    u16 trainerId;
    u32 seed;       // builds the team
    u32 battleSeed; // the battle's dice: one team can fight many times
    bool8 items;    // held items (see GiveItem), or none
    // results
    u8 outcome;     // B_OUTCOME_*
    u8 turns;
    u8 playerHp;    // percent of the party's total HP left
    u8 foeHp;
    u8 skill;       // MONOTYPE_SIM_SKILL_*: how well the simulated player picks moves, switches and heals
    bool8 carry;    // one over-levelled Pokémon and a weak bench (see MonotypeBuildPlayerTeam)
    u8 mentor;      // MONOTYPE_SIM_ADVISED | MONOTYPE_SIM_GYM_TM
    u8 level;       // the team's level before levelOffset (agents/sim/sim.py --levels); 0: the built-in one
    struct MonotypeSimMon party[PARTY_SIZE];
};

enum { MONOTYPE_SIM_SKILL_WEAK, MONOTYPE_SIM_SKILL_AVERAGE, MONOTYPE_SIM_SKILL_STRONG };

extern struct MonotypeSim gMonotypeSim;
extern u16 gMonotypeSimBag[4]; // the simulated player's healing items for this battle (MAX_TRAINER_ITEMS)

bool32 MonotypeSim_TryStart(void);
void MonotypeSim_BuildTeam(const struct MonotypeSim *sim, u32 level, u32 trainerClass);
u32 MonotypeSim_TeachGymTm(u32 type, u32 gym);
void MonotypeSim_RecordFoeHp(void);

#endif // GUARD_MONOTYPE_SIM_H
