#include "global.h"
#include "battle.h"
#include "battle_anim.h"
#include "battle_controllers.h"
#include "battle_util.h"
#include "data.h"
#include "gpu_regs.h"
#include "m4a.h"
#include "monotype.h"
#include "palette.h"
#include "sound.h"
#include "sprite.h"
#include "task.h"
#include "constants/battle.h"
#include "constants/rgb.h"
#include "constants/songs.h"
#include "constants/trainers.h"

// Three things that make a fight be felt: the player's super effective hit jolts the field and flashes it in the
// move's type's colour, a boss's last Pokemon brings new music, and the player's Mega Evolution has a thud at its
// burst. None of them holds the battle up, and with BATTLE SCENE off there is none of them (docs/DESIGN.md).

EWRAM_DATA struct MonotypeFeel gMonotypeFeel = {0};

// At the start of every battle.
void MonotypeFeelReset(void)
{
    memset(&gMonotypeFeel, 0, sizeof(gMonotypeFeel));
}

// The simulator's battles have BATTLE SCENE off, so they get none of this either.
static bool32 IsFeelOn(void)
{
    return !(gHitMarker & HITMARKER_NO_ANIMATIONS);
}

// The hit.

// The frames of the jolt: how far the picture stands to the left (only to the left: the battlefield has pixels to
// spare on that side alone), and how far it is tinted, of 16.
static const u8 sJolt[] = {6, 6, 0, 0, 4, 4, 0, 2, 2, 0, 0}; // the last one brings the field back
static const u8 sFlash[] = {9, 9, 8, 6, 5, 4, 3, 2, 1, 0, 0};
STATIC_ASSERT(ARRAY_COUNT(sJolt) == ARRAY_COUNT(sFlash), JoltAndFlashAreAsLong);

#define tTimer    data[0]
#define tBattlers data[1] // whose sprites move with the field
#define tColor    data[2]
#define tShift    data[3] // how far the sprites stand to the left
#define tField    data[4] // how far the field does

static void Task_SuperHit(u8 taskId)
{
    struct Task *task = &gTasks[taskId];
    u32 t = task->tTimer++, battler;
    s32 move = sJolt[t] - task->tShift;

    // By how much it moves, so that whatever else places these stays as it is. The sprites are gathered before the
    // tasks run, so they show this a frame later: the field waits for them.
    gBattle_BG3_X += task->tShift - task->tField;
    task->tField = task->tShift;
    task->tShift = sJolt[t];
    for (battler = 0; battler < MAX_BATTLERS_COUNT; battler++)
    {
        if (task->tBattlers & (1 << battler))
            gSprites[gBattlerSpriteIds[battler]].x2 -= move;
    }
    // The field alone: a flash over the Pokemon and the health boxes would be hard on the eyes.
    BlendPalettes(UnpackSelectedBattlePalettes(F_PAL_BG), sFlash[t], task->tColor);
    if (t + 1 >= ARRAY_COUNT(sJolt))
        DestroyTask(taskId);
}

// Called as the hit Pokemon start to blink, with a bit for each of them.
void MonotypeSuperHit(enum BattlerId attacker, enum Move move, u32 hit)
{
    u32 battler, color, taskId;

    // Only the first strike of a move that strikes more than once: five jolts in a row are a flicker.
    if (!IsFeelOn() || gSpecialStatuses[attacker].multiHitOn || GetBattlerTrainer(attacker) != B_TRAINER_PLAYER)
        return;
    for (battler = 0; battler < gBattlersCount; battler++)
    {
        if ((hit & (1u << battler)) && !IsOnPlayerSide(battler)
         && (gBattleStruct->moveResultFlags[battler] & MOVE_RESULT_HIGH_EFFECTIVENESS))
            break;
    }
    if (battler == gBattlersCount || FuncIsActiveTask(Task_SuperHit))
        return;

    color = GetMonotypeRimColorOfType(GetBattleMoveType(move));
    if (color == RGB_BLACK)
        color = GetMonotypeRimColorOfType(TYPE_NORMAL);
    gMonotypeFeel.jolts++;
    gMonotypeFeel.joltColor = color;
    taskId = CreateTask(Task_SuperHit, 5);
    gTasks[taskId].tColor = color;
    for (battler = 0; battler < gBattlersCount; battler++)
    {
        if (IsBattlerSpriteVisible(battler))
            gTasks[taskId].tBattlers |= 1 << battler;
    }
}

#undef tTimer
#undef tBattlers
#undef tColor
#undef tShift
#undef tField

// The last stand.

// The theme one step above the one each boss is fought to. 0: nobody whose last Pokemon changes anything.
static u32 GetLastStandSong(u32 trainerId)
{
    switch (GetTrainerClassFromId(trainerId))
    {
    case TRAINER_CLASS_LEADER:
        return MUS_VS_FRONTIER_BRAIN;
    case TRAINER_CLASS_RIVAL: // May, Brendan, Wally, Steven
        return MUS_VS_ELITE_FOUR;
    case TRAINER_CLASS_AQUA_LEADER:
    case TRAINER_CLASS_MAGMA_LEADER:
        return MUS_VS_KYOGRE_GROUDON; // what they are after
    case TRAINER_CLASS_ELITE_FOUR:
        return MUS_VS_CHAMPION;
    case TRAINER_CLASS_CHAMPION:
        return MUS_RG_VS_CHAMPION;
    default:
        return 0;
    }
}

// Whether the foe has one Pokemon left, and it is out.
static bool32 IsFoeAtLastPokemon(void)
{
    u32 onField[MAX_BATTLE_TRAINERS] = {0};
    u32 battler, i, out = 0, left = 0;
    enum BattleTrainer trainer;

    for (battler = 0; battler < gBattlersCount; battler++)
    {
        if (IsOnPlayerSide(battler) || (gAbsentBattlerFlags & (1u << battler)))
            continue;
        onField[GetBattlerTrainer(battler)] |= 1u << gBattlerPartyIndexes[battler];
        if (gBattleMons[battler].hp != 0) // the party may not have heard of a faint yet
            out++;
    }
    for (trainer = B_TRAINER_OPPONENT_A; trainer < MAX_BATTLE_TRAINERS; trainer++)
    {
        if (trainer == B_TRAINER_PARTNER || (trainer == B_TRAINER_OPPONENT_B && !(gBattleTypeFlags & BATTLE_TYPE_TWO_OPPONENTS)))
            continue;
        for (i = 0; i < PARTY_SIZE; i++)
        {
            struct Pokemon *mon = &gParties[trainer][i];

            if (!(onField[trainer] & (1u << i)) && GetMonData(mon, MON_DATA_SPECIES) != SPECIES_NONE
             && !GetMonData(mon, MON_DATA_IS_EGG) && GetMonData(mon, MON_DATA_HP) != 0)
                left++;
        }
    }
    return out == 1 && left == 0;
}

#define tSong data[0]

static void Task_LastStandMusic(u8 taskId)
{
    if (gBattleOutcome != 0) // over already: the victory music is not to be played over
    {
        DestroyTask(taskId);
    }
    else if (IsFanfareTaskInactive()) // a level up's fanfare ends first
    {
        PlayBGM(gTasks[taskId].tSong);
        DestroyTask(taskId);
    }
}

// Called when a foe has come out and when one has fainted (in a double battle the last one may be out already).
// It goes by who is left, not by any message.
void MonotypeTryLastStand(void)
{
    u32 song;

    if (!IsFeelOn() || gMonotypeFeel.lastStandSong != 0 || !(gBattleTypeFlags & BATTLE_TYPE_TRAINER)
     || (gBattleTypeFlags & (BATTLE_TYPE_LINK | BATTLE_TYPE_RECORDED_LINK | BATTLE_TYPE_FRONTIER | BATTLE_TYPE_TRAINER_HILL | BATTLE_TYPE_SECRET_BASE)))
        return;
    song = GetLastStandSong(TRAINER_BATTLE_PARAM.opponentA);
    if (song == 0 && (gBattleTypeFlags & BATTLE_TYPE_TWO_OPPONENTS))
        song = GetLastStandSong(TRAINER_BATTLE_PARAM.opponentB);
    if (song == 0 || !IsFoeAtLastPokemon())
        return;
    gMonotypeFeel.lastStandSong = song;
    gTasks[CreateTask(Task_LastStandMusic, 5)].tSong = song;
}

#undef tSong

// The Mega Evolution.

// One low thud under the burst's explosion, for the player's own Pokemon.
void MonotypeMegaBeat(enum BattlerId battler, s8 pan)
{
    if (!IsFeelOn() || GetBattlerTrainer(battler) != B_TRAINER_PLAYER)
        return;
    gMonotypeFeel.megaBeats++;
    PlaySE2WithPanning(SE_WALL_HIT, pan); // the explosion is on the other sound effect player
    m4aMPlayVolumeControl(&gMPlayInfo_SE2, TRACKS_ALL, 0x1C0); // 0x100 is as it is
    m4aMPlayPitchControl(&gMPlayInfo_SE2, TRACKS_ALL, -0x300); // three semitones down
}
