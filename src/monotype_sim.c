#include "global.h"
#include "battle.h"
#include "battle_setup.h"
#include "battle_util.h"
#include "data.h"
#include "event_data.h"
#include "field_screen_effect.h"
#include "item.h"
#include "main.h"
#include "monotype.h"
#include "monotype_sim.h"
#include "overworld.h"
#include "pokemon.h"
#include "random.h"
#include "regions.h"
#include "shop_criteria.h"
#include "wild_encounter.h"
#include "constants/battle_ai.h"
#include "constants/battle_partner.h"
#include "constants/opponents.h"

EWRAM_DATA struct MonotypeSim gMonotypeSim = {0};

static u32 PartyHpPercent(struct Pokemon *party)
{
    u32 hp = 0, maxHp = 0;

    for (u32 i = 0; i < PARTY_SIZE; i++)
    {
        if (GetMonData(&party[i], MON_DATA_SPECIES) != SPECIES_NONE)
        {
            hp += GetMonData(&party[i], MON_DATA_HP);
            maxHp += GetMonData(&party[i], MON_DATA_MAX_HP);
        }
    }
    return maxHp != 0 ? hp * 100 / maxHp : 0;
}

// The battle clears the opponent's party before it hands back control. It calls this on several frames,
// so only the first one, with the party still there, counts.
void MonotypeSim_RecordFoeHp(void)
{
    if (gMonotypeSim.state == MONOTYPE_SIM_RUNNING && GetMonData(&gParties[B_TRAINER_OPPONENT_A][0], MON_DATA_SPECIES) != SPECIES_NONE)
        gMonotypeSim.foeHp = PartyHpPercent(gParties[B_TRAINER_OPPONENT_A]);
}

static void CB2_EndSimBattle(void)
{
    gMonotypeSim.outcome = gBattleOutcome;
    gMonotypeSim.turns = min(gBattleResults.battleTurnCounter, 255);
    gMonotypeSim.playerHp = PartyHpPercent(gParties[B_TRAINER_PLAYER]);
    FlagClear(B_FLAG_AI_VS_AI_BATTLE);
    gMonotypeSim.state = MONOTYPE_SIM_DONE;
    SetMainCallback2(CB2_ReturnToField); // never a whiteout: the next request starts from the same spot
    gFieldCallback = FieldCB_ReturnToFieldNoScriptCheckMusic;
}

// Called each frame the player could move. Starts the requested battle; TRUE if it did.
bool32 MonotypeSim_TryStart(void)
{
    struct MonotypeSim *sim = &gMonotypeSim;
    const struct Trainer *trainer = GetTrainerStructFromId(sim->trainerId);
    u32 level = 1;

    if (sim->state != MONOTYPE_SIM_REQUEST)
        return FALSE;
    VarSet(VAR_MONOTYPE, sim->type); // tailored boss teams follow it
    for (u32 i = 0; i < NUM_BADGES; i++)
    {
        if (i < sim->badges)
            FlagSet(FLAG_BADGE01_GET + i);
        else
            FlagClear(FLAG_BADGE01_GET + i);
    }
    for (u32 i = 0; i < trainer->partySize; i++)
        level = max(level, trainer->party[i].lvl);
    if (GetMonotypeGeneratedBossLevel(trainer) != 0)
        level = GetMonotypeGeneratedBossLevel(trainer); // the rival and Wally
    level = min(max((s32)level + sim->levelOffset, 2), MAX_LEVEL);
    MonotypeBuildTeam(gParties[B_TRAINER_PLAYER], sim->type, sim->badges, level, sim->partySize, sim->style, sim->items, sim->seed);
    CalculatePlayerPartyCount();
    memset(sim->party, 0, sizeof(sim->party));
    for (u32 i = 0; i < gPartiesCount[B_TRAINER_PLAYER]; i++)
    {
        sim->party[i].species = GetMonData(&gParties[B_TRAINER_PLAYER][i], MON_DATA_SPECIES);
        sim->party[i].level = GetMonData(&gParties[B_TRAINER_PLAYER][i], MON_DATA_LEVEL);
        sim->party[i].item = GetMonData(&gParties[B_TRAINER_PLAYER][i], MON_DATA_HELD_ITEM);
        for (u32 j = 0; j < MAX_MON_MOVES; j++)
            sim->party[i].moves[j] = GetMonData(&gParties[B_TRAINER_PLAYER][i], MON_DATA_MOVE1 + j);
    }

    gSaveBlock2Ptr->optionsTextSpeed = OPTIONS_TEXT_SPEED_INSTANT; // nobody is watching: fewer frames per battle
    gSaveBlock2Ptr->optionsBattleSceneOff = TRUE;
    FlagSet(B_FLAG_AI_VS_AI_BATTLE);
    gPartnerTrainerId = TRAINER_PARTNER(PARTNER_STEVEN); // AI-vs-AI shows the player's side as a trainer: it needs a name, class and picture
    SeedRng(sim->battleSeed);
    SeedRng2(sim->battleSeed);
    gBattleTypeFlags = BATTLE_TYPE_TRAINER;
    if (GetTrainerBattleType(sim->trainerId) == TRAINER_BATTLE_TYPE_DOUBLES)
        gBattleTypeFlags |= BATTLE_TYPE_DOUBLE;
    TRAINER_BATTLE_PARAM.opponentA = sim->trainerId;
    TRAINER_BATTLE_PARAM.opponentB = 0xFFFF;
    CreateNPCTrainerPartyFromTrainer(gParties[B_TRAINER_OPPONENT_A], trainer);
    CalculateEnemyPartyCount();
    gBattleEnvironment = BattleSetup_GetEnvironmentId();
    BattleSetup_StartTrainerBattle_Debug();
    gMain.savedCallback = CB2_EndSimBattle;
    sim->state = MONOTYPE_SIM_RUNNING;
    return TRUE;
}
