// "The one that beat you": a boss fight that was lost remembers which of their Pokémon felled the most of yours (loss.c
// counts them). On the next try it is named as it comes out, and when it falls there is a fanfare, "REVENGE!" and a word
// from the boss, and the memory is gone. Nothing about the fight itself changes.
#include "global.h"
#include "battle.h"
#include "battle_controllers.h"
#include "battle_script_commands.h"
#include "battle_scripts.h"
#include "battle_setup.h"
#include "battle_util.h"
#include "event_data.h"
#include "monotype.h"
#include "pokemon.h"
#include "string_util.h"
#include "trainer_slide.h"
#include "constants/opponents.h"

// Each Leader's memory has a var of its own (GetLeaderVar), which the mentor reads too. The others share one, for
// the last of them to beat you: who, above the species.
#define OTHER_SHIFT 11
STATIC_ASSERT(NUM_SPECIES <= (1 << OTHER_SHIFT), sMonotypeSpeciesFitsTheMemory);
STATIC_ASSERT(MONOTYPE_MEMORY_RIVAL == 8 && MONOTYPE_MEMORY_WALLACE == 15, sMonotypeMemoriesKeepTheirPlacesInTheSave);

// The save's places for the six Gyms after the first eight (vars that had no use).
static const u16 sLaterLeaderVars[] =
{
    VAR_MONOTYPE_BEATEN_BY_9, VAR_MONOTYPE_BEATEN_BY_10, VAR_MONOTYPE_BEATEN_BY_11,
    VAR_MONOTYPE_BEATEN_BY_12, VAR_MONOTYPE_BEATEN_BY_13, VAR_MONOTYPE_BEATEN_BY_14,
};
STATIC_ASSERT(ARRAY_COUNT(sLaterLeaderVars) == MONOTYPE_MEMORY_PLACES - MONOTYPE_MEMORY_LATER_GYMS, sMonotypeEveryLaterGymHasAMemory);

static const struct
{
    u16 trainer;
    u8 memory;
} sOthers[] = // and every rival fight after Route 103
{
    {TRAINER_MAXIE_MAGMA_HIDEOUT, MONOTYPE_MEMORY_MAXIE},
    {TRAINER_MAXIE_MT_CHIMNEY, MONOTYPE_MEMORY_MAXIE},
    {TRAINER_MAXIE_MOSSDEEP, MONOTYPE_MEMORY_MAXIE},
    {TRAINER_ARCHIE, MONOTYPE_MEMORY_ARCHIE},
    {TRAINER_SIDNEY, MONOTYPE_MEMORY_SIDNEY},
    {TRAINER_PHOEBE, MONOTYPE_MEMORY_PHOEBE},
    {TRAINER_GLACIA, MONOTYPE_MEMORY_GLACIA},
    {TRAINER_DRAKE, MONOTYPE_MEMORY_DRAKE},
    {TRAINER_WALLACE, MONOTYPE_MEMORY_WALLACE},
};

static EWRAM_DATA u8 sNamed = 0; // in this battle: the party slot + 1 of the one that has been named
static EWRAM_DATA u8 sLine[POKEMON_NAME_LENGTH + 32] = {0};

// The var of this Leader's memory, 0 for the rival, Maxie, Archie and the League.
static u32 GetLeaderVar(u32 memory)
{
    if (memory < MONOTYPE_MEMORY_RIVAL)
        return VAR_MONOTYPE_BEATEN_BY_1 + memory;
    return memory >= MONOTYPE_MEMORY_LATER_GYMS ? sLaterLeaderVars[memory - MONOTYPE_MEMORY_LATER_GYMS] : 0;
}

// What the mentor has done for this Leader's Gym: his advice was heard, or (not `heard`) his TM handed over after a loss.
static u32 GetGymTipBit(u32 leader, bool32 heard, u32 *var)
{
    bool32 later = leader >= MONOTYPE_MEMORY_LATER_GYMS;

    *var = later ? VAR_MONOTYPE_GYM_TIPS_LATER : VAR_MONOTYPE_GYM_TIPS;
    return 1 << ((later ? leader - MONOTYPE_MEMORY_LATER_GYMS : leader) + (heard ? 8 : 0));
}

bool32 GetMonotypeGymTip(u32 leader, bool32 heard)
{
    u32 var, bit = GetGymTipBit(leader, heard, &var);

    return (VarGet(var) & bit) != 0;
}

void SetMonotypeGymTip(u32 leader, bool32 heard)
{
    u32 var, bit = GetGymTipBit(leader, heard, &var);

    VarSet(var, VarGet(var) | bit);
}

// Whose memory a fight against this trainer is (enum MonotypeMemory), -1 for one that keeps none.
s32 GetMonotypeMemory(u32 trainerId)
{
    s32 gym;

    if (trainerId == TRAINER_NONE)
        return -1;
    gym = GetMonotypeGym(trainerId);
    if (gym >= 0)
        return GetMonotypeRoadLeader(gym);
    for (u32 i = 0; i < ARRAY_COUNT(sOthers); i++)
    {
        if (sOthers[i].trainer == trainerId)
            return sOthers[i].memory;
    }
    return GetMonotypeRivalFight(trainerId) >= 1 ? MONOTYPE_MEMORY_RIVAL : -1;
}

enum Species GetMonotypeRemembered(u32 memory)
{
    u32 other, var = GetLeaderVar(memory);

    if (var != 0)
        return VarGet(var);
    other = VarGet(VAR_MONOTYPE_BEATEN_BY_OTHER);
    return (other >> OTHER_SHIFT) == memory - MONOTYPE_MEMORY_RIVAL + 1 ? other & ((1 << OTHER_SHIFT) - 1) : SPECIES_NONE;
}

// SPECIES_NONE forgets, and only this fight's memory.
void SetMonotypeRemembered(u32 memory, enum Species species)
{
    u32 var = GetLeaderVar(memory);

    if (var != 0)
        VarSet(var, species);
    else if (species != SPECIES_NONE)
        VarSet(VAR_MONOTYPE_BEATEN_BY_OTHER, (memory - MONOTYPE_MEMORY_RIVAL + 1) << OTHER_SHIFT | species);
    else if (GetMonotypeRemembered(memory) != SPECIES_NONE)
        VarSet(VAR_MONOTYPE_BEATEN_BY_OTHER, SPECIES_NONE);
}

void MonotypeResetRevenge(void)
{
    sNamed = 0;
}

// Is `older` an earlier stage of `species`?
static bool32 ComesBefore(enum Species older, enum Species species)
{
    for (u32 stage = 0; stage < 2 && species != SPECIES_NONE; stage++)
    {
        species = GetSpeciesPreEvolution(species);
        if (species == older)
            return TRUE;
    }
    return FALSE;
}

// Where the remembered one is in the boss's team, -1 if nowhere: the same Pokémon in whatever form (a Mega is the same
// one), or else an earlier or later stage of it. Two that only share an ancestor are not the same.
static s32 FindRemembered(enum Species remembered)
{
    for (u32 pass = 0; pass < 2; pass++)
    {
        for (u32 i = 0; i < PARTY_SIZE; i++)
        {
            enum Species species = GetMonData(&gParties[B_TRAINER_OPPONENT_A][i], MON_DATA_SPECIES);

            if (species == SPECIES_NONE)
                continue;
            if (pass == 0 ? gSpeciesInfo[species].natDexNum == gSpeciesInfo[remembered].natDexNum
                          : ComesBefore(GetBaseSpecies(remembered), GetBaseSpecies(species))
                         || ComesBefore(GetBaseSpecies(species), GetBaseSpecies(remembered)))
                return i;
        }
    }
    return -1;
}

// A battler of the boss whose memory this may be.
static bool32 IsBossBattler(enum BattlerId battler)
{
    return (gBattleTypeFlags & BATTLE_TYPE_TRAINER) && !IsOnPlayerSide(battler)
        && GetBattlerTrainer(battler) == B_TRAINER_OPPONENT_A && !IsMonotypeBossQuiet();
}

// TRUE once a battle, as the remembered Pokémon stands there: the line naming it is in gBattleStruct->trainerSlideMsg.
// Not while it looks like another one (Illusion).
bool32 TakeMonotypeBeatYouLine(enum BattlerId battler)
{
    s32 memory;
    enum Species remembered;

    if (sNamed != 0 || !IsBossBattler(battler) || !IsBattlerAlive(battler) || gBattleStruct->illusion[battler].state == ILLUSION_ON)
        return FALSE;
    memory = GetMonotypeMemory(TRAINER_BATTLE_PARAM.opponentA);
    if (memory < 0)
        return FALSE;
    remembered = GetMonotypeRemembered(memory);
    if (remembered == SPECIES_NONE || FindRemembered(remembered) != gBattlerPartyIndexes[battler])
        return FALSE;
    sNamed = gBattlerPartyIndexes[battler] + 1;
    BufferMonotypeCapitals(sLine, GetSpeciesName(GetMonData(GetBattlerMon(battler), MON_DATA_SPECIES)));
    StringAppend(sLine, COMPOUND_STRING(".\nThe one that beat you."));
    gBattleStruct->trainerSlideMsg = sLine;
    return TRUE;
}

// TRUE when the one that was named has fallen, and the player is still standing: "REVENGE!" is in
// gBattleStruct->trainerSlideMsg and the memory is gone.
bool32 TakeMonotypeRevenge(enum BattlerId battler)
{
    s32 memory;

    if (sNamed == 0 || !IsBossBattler(battler) || gBattlerPartyIndexes[battler] != sNamed - 1 || IsBattlerAlive(battler) || NoAliveMonsForPlayer())
        return FALSE;
    memory = GetMonotypeMemory(TRAINER_BATTLE_PARAM.opponentA);
    if (memory < 0 || GetMonotypeRemembered(memory) == SPECIES_NONE)
        return FALSE;
    SetMonotypeRemembered(memory, SPECIES_NONE);
    // one word from the boss a turn: the super effective hit that felled it is not spoken of as well
    MarkInitializedTrainerSlidesAsPlayed(battler, TRAINER_SLIDE_DEFENDER_TAKES_FIRST_SUPER_EFFECTIVE_HIT);
    MarkInitializedTrainerSlidesAsPlayed(GetPartnerBattler(battler), TRAINER_SLIDE_DEFENDER_TAKES_FIRST_SUPER_EFFECTIVE_HIT);
    gBattleStruct->trainerSlideMsg = COMPOUND_STRING("REVENGE!");
    return TRUE;
}

// As the switch-in events begin, after anyone is sent out.
bool32 TryMonotypeBeatYouLine(void)
{
    for (enum BattlerId battler = 0; battler < gBattlersCount; battler++)
    {
        if (TakeMonotypeBeatYouLine(battler))
        {
            BattleScriptCall(BattleScript_MonotypeBeatYou);
            return TRUE;
        }
    }
    return FALSE;
}

// The boss's word, after "REVENGE!" (data/battle_scripts_2.s).
void BS_SetMonotypeRevengeLine(void)
{
    const struct __attribute__((packed)) { u8 opcode; void (*func)(void); const u8 nextInstr[0]; } *const cmd = (const void *)gBattlescriptCurrInstr;

    gBattleStruct->trainerSlideMsg = GetMonotypeRevengeLine(GetMonotypeMemory(TRAINER_BATTLE_PARAM.opponentA));
    gBattlescriptCurrInstr = cmd->nextInstr;
}
