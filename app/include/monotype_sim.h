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
#define MONOTYPE_SIM_AS_PLAYED (1 << 2) // caught as many of the advised Pokémon as the real team had, without their TMs

// Who stands in a place of the simulated player's team, when it is shaped like a real game's.
enum
{
    MONOTYPE_SIM_SLOT_NONE,
    MONOTYPE_SIM_SLOT_STARTER,
    MONOTYPE_SIM_SLOT_CATCH,     // any other Pokémon of the type that can be had by now
    MONOTYPE_SIM_SLOT_LEGENDARY, // one of the type's
    MONOTYPE_SIM_SLOT_GUARDIAN,  // + the trial, 0 to 2
};

// One place of the team, as a real game's was (agents/sim/real_teams.py measures them, sim.py asks).
struct MonotypeSimSlot
{
    u8 kind;       // MONOTYPE_SIM_SLOT_*
    s8 level;      // from the team's level
    u8 effort;     // effort values in each of the six stats
    u8 friendship;
    u8 tms;        // how many of its moves come from a TM
    bool8 advised; // one of the mentor's Pokémon for this Gym
    u16 item;      // held, or one of the two below
    u8 hp;         // percent it begins the fight with: real players met some bosses worn out
    u8 unused[3];
};
#define MONOTYPE_SIM_TYPE_ITEM  0xFFFF // the item that strengthens the player's type
#define MONOTYPE_SIM_MEGA_STONE 0xFFFE // the second trial's, for its guardian

// Where the simulated player's team comes from.
enum
{
    MONOTYPE_SIM_TEAM_SAMPLED, // by partySize, style, items and carry: every team until BAL-024
    MONOTYPE_SIM_TEAM_SHAPED,  // `slots`
    MONOTYPE_SIM_TEAM_REPLAY,  // `party` is a real game's team, `slots` its effort values and friendship
};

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
    // the request again, for a team that is not sampled
    u8 team;         // MONOTYPE_SIM_TEAM_*
    u8 itemPercent;  // the chance that a Pokémon was given the evolution item a shop sells by now
    u8 otherPercent; // the same for an evolution without a level (friendship, a known move)
    u8 unused;
    u16 bag[4];      // the healing items the player uses
    struct MonotypeSimSlot slots[PARTY_SIZE];
};

enum { MONOTYPE_SIM_SKILL_WEAK, MONOTYPE_SIM_SKILL_AVERAGE, MONOTYPE_SIM_SKILL_STRONG };

extern struct MonotypeSim gMonotypeSim;
extern u16 gMonotypeSimBag[4]; // the simulated player's healing items for this battle (MAX_TRAINER_ITEMS)

bool32 MonotypeSim_TryStart(void);
void MonotypeSim_BuildTeam(const struct MonotypeSim *sim, u32 level, u32 trainerClass);
void MonotypeSim_FinishMon(struct Pokemon *mon, const struct MonotypeSimSlot *slot);
u32 MonotypeSim_TeachGymTm(u32 type, u32 gym);
void MonotypeSim_RecordFoeHp(void);

#endif // GUARD_MONOTYPE_SIM_H
