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
// Partial advice (BAL-026), one of three ways:
#define MONOTYPE_SIM_ADVICE_MONS (1 << 3) // caught all the advised Pokémon, bought none of their TMs
#define MONOTYPE_SIM_ADVICE_TMS  (1 << 4) // caught none of them, taught the advised TMs to Pokémon of their own
#define MONOTYPE_SIM_ADVICE_ONE  (1 << 5) // caught one of them (the seed says which) and taught it its TM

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
    u8 hp;      // result: percent it began the fight with (0: it could not fight)
    u16 item;
};

// The what-if switches of a controlled fight (BAL-029; sim.py --lever, agents/sim/README.md says what each stands for).
// All zero is the game as it is. Each changes who fights, with what, or how the boss chooses: never a stat, a chance
// or a result.
struct MonotypeSimLevers
{
    s8 catchBadges;   // the player's own catches: what the type can have with this many badges more or fewer
    u8 advisedMost;   // the mentor names only the first so many Pokémon of his list (0: all)
    bool8 noAdvisedTm; // he names no TM for them
    s8 tmBadges;      // the TMs on sale: those of this many badges more or fewer
    s8 tmMoves;       // each of the player's Pokémon was taught this many TMs more or fewer than the real one
    s8 bossSpread;    // the boss's Pokémon but its ace: this many levels nearer to it (above 0) or further below
    u8 bossFewer;     // the boss comes without so many of its lowest Pokémon
    bool8 bossNoItems; // its Pokémon hold nothing
    bool8 bossNoRelief; // it eases for no type: no level below its own, no sMonotypeSwaps, no attack left out on Route 103
    u8 bossPair;      // 1: its own first two; 2 and up: its 1st pair, 2nd pair ... (0: the one for the type)
    u8 bossAi;        // MONOTYPE_SIM_AI_*
    u8 unused;
};
enum { MONOTYPE_SIM_AI_AS_IS, MONOTYPE_SIM_AI_PLAIN, MONOTYPE_SIM_AI_SHARP, MONOTYPE_SIM_AIS };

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
    // a shaped team placed at a level against the boss's strongest Pokémon (sim.py --mode controlled, BAL-026)
    bool8 controlled; // the median level of the team's Pokémon that can fight is the ace's + delta (else: level, levelOffset)
    s8 delta;
    u8 steps;         // how often the battle runs in one frame (main.c): nobody watches, so more than the player's FAST option's 2
    u8 adviceGym;     // whose advice the player has: the Gym's badge count + 1; 0: nobody's yet
    // results
    u8 aceLevel;      // the highest level among the foes that were fought
    u8 advisedMons;   // how many of the team are of a line the mentor named
    u8 advisedTms;    // how many of the team's moves are an advised TM's
    struct MonotypeSimLevers levers; // (the request again) of a controlled fight
};
#define MONOTYPE_SIM_NO_SUCH_STEP 255 // `outcome`: no such team can stand at this level (a starter below Lv5), or the game has not what a switch asks for; nothing was fought
#define MONOTYPE_SIM_STARTER_LEVEL 5  // a starter is given at this level

enum { MONOTYPE_SIM_SKILL_WEAK, MONOTYPE_SIM_SKILL_AVERAGE, MONOTYPE_SIM_SKILL_STRONG };

struct Trainer;
extern struct MonotypeSim gMonotypeSim;
extern u16 gMonotypeSimBag[4]; // the simulated player's healing items for this battle (MAX_TRAINER_ITEMS)

// A controlled fight is on: it must go the same way every time, and nobody watches it.
static inline bool32 MonotypeSim_IsControlledFight(void)
{
    return gMonotypeSim.state == MONOTYPE_SIM_RUNNING && gMonotypeSim.controlled;
}

// The switches of the fight that is on: none in the real game.
static inline const struct MonotypeSimLevers *MonotypeSim_GetLevers(void)
{
    static const struct MonotypeSimLevers sNone = {0};
    return MonotypeSim_IsControlledFight() ? &gMonotypeSim.levers : &sNone;
}

bool32 MonotypeSim_TryStart(void);
void MonotypeSim_BuildTeam(const struct MonotypeSim *sim, u32 level, u32 trainerClass);
void MonotypeSim_FinishMon(struct Pokemon *mon, const struct MonotypeSimSlot *slot);
s32 MonotypeSim_TwiceMedian(s32 *levels, u32 count);
u32 MonotypeSim_TeachGymTm(u32 type, u32 gym);
void MonotypeSim_RecordFoeHp(void);
s32 MonotypeSim_GetLevelSpread(const struct Trainer *trainer, const u32 *monIndices, u32 count, u32 slot);
bool32 MonotypeSim_ChangeFoes(struct Pokemon *party);
u64 MonotypeSim_ChangeAiFlags(u64 flags);
bool32 MonotypeSim_GameHasLevers(const struct MonotypeSim *sim, const struct Trainer *trainer);

#endif // GUARD_MONOTYPE_SIM_H
