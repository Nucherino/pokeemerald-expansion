// The mentor's practice fight (TXT-025): after the second trial the guardian, holding its Mega Stone, meets a
// harmless foe, so that the player Mega Evolves once with someone saying how. The party is borrowed for the fight
// and put back as it was; nothing is won or lost, and the Pokédex and the Bag are left alone.
// The scene: data/scripts/monotype_trials.inc. A save already past the second trial is asked at the next talk
// with the mentor.

#include "global.h"
#include "battle.h"
#include "battle_gimmick.h"
#include "battle_main.h"
#include "battle_setup.h"
#include "event_data.h"
#include "event_object_movement.h"
#include "field_player_avatar.h"
#include "fieldmap.h"
#include "gpu_regs.h"
#include "item.h"
#include "metatile_behavior.h"
#include "money.h"
#include "monotype.h"
#include "overworld.h"
#include "palette.h"
#include "pokemon.h"
#include "pokemon_storage_system.h"
#include "script_pokemon_util.h"
#include "sprite.h"
#include "string_util.h"
#include "constants/event_objects.h"
#include "constants/flags.h"
#include "constants/items.h"
#include "constants/moves.h"

#define PRACTICE_LEVELS_UNDER 5 // the foe's, under the guardian's

// Lives where the second trial is, hits weakly (it knows TACKLE only) and takes the type's attacks: weak to the
// type where the place has such a one.
static const u16 sFoes[NUMBER_OF_MON_TYPES] =
{
    [TYPE_NORMAL]   = SPECIES_GLOOM,     // Route 120
    [TYPE_FIGHTING] = SPECIES_GEODUDE,   // Route 111
    [TYPE_FLYING]   = SPECIES_ODDISH,    // Route 119
    [TYPE_POISON]   = SPECIES_WINGULL,   // Abandoned Ship
    [TYPE_GROUND]   = SPECIES_GEODUDE,   // Route 111
    [TYPE_ROCK]     = SPECIES_SPINDA,    // Route 111
    [TYPE_BUG]      = SPECIES_LINOONE,   // Route 119
    [TYPE_GHOST]    = SPECIES_SHUPPET,   // Mt. Pyre
    [TYPE_STEEL]    = SPECIES_GULPIN,    // New Mauville, off Route 110
    [TYPE_FIRE]     = SPECIES_ODDISH,    // Scorched Slab, off Route 120
    [TYPE_WATER]    = SPECIES_WINGULL,   // Abandoned Ship
    [TYPE_GRASS]    = SPECIES_MARILL,    // Route 119
    [TYPE_ELECTRIC] = SPECIES_WINGULL,   // New Mauville, off Route 110
    [TYPE_PSYCHIC]  = SPECIES_VULPIX,    // Mt. Pyre (not its Ghosts: the guardian's Double-Edge would do nothing)
    [TYPE_ICE]      = SPECIES_SHUPPET,   // Mt. Pyre
    [TYPE_DRAGON]   = SPECIES_MEDITITE,  // Mt. Pyre (not its Ghosts, as for Psychic)
    [TYPE_DARK]     = SPECIES_TENTACOOL, // Abandoned Ship
    [TYPE_FAIRY]    = SPECIES_LINOONE,   // Route 120
};

EWRAM_DATA bool8 gMonotypePracticeBattle = FALSE; // the players' tools read it too
static EWRAM_DATA bool8 sMegaEvolved = FALSE;
static EWRAM_DATA struct Pokemon sParty[PARTY_SIZE] = {0};
static EWRAM_DATA u32 sMoney = 0;

// The second guardian as the player has it: the one in the party, else in the PC, else one like it (released).
// Rested and holding its Mega Stone. A copy: the player's own is not touched.
static void CopyPracticeGuardian(struct Pokemon *mon)
{
    u32 type = VarGet(VAR_MONOTYPE);
    u32 species = GetMonotypeTrialInfo(type, 1, 1);
    u32 stone = GetMonotypeTrialInfo(type, 1, 2);
    bool32 found = FALSE;

    for (u32 i = 0; i < PARTY_SIZE && !found; i++)
    {
        if (GetMonData(&gParties[B_TRAINER_PLAYER][i], MON_DATA_SPECIES_OR_EGG) == species)
        {
            *mon = gParties[B_TRAINER_PLAYER][i];
            found = TRUE;
        }
    }
    for (u32 box = 0; box < TOTAL_BOXES_COUNT && !found; box++)
    {
        for (u32 position = 0; position < IN_BOX_COUNT && !found; position++)
        {
            struct BoxPokemon *boxMon = GetBoxedMonPtr(box, position);

            if (GetBoxMonData(boxMon, MON_DATA_SPECIES_OR_EGG) == species)
            {
                BoxMonToMon(boxMon, mon);
                found = TRUE;
            }
        }
    }
    if (!found)
        CreateMonotypeGuardian(mon, species, max(GetMonotypePartyAverageLevel(), GetMonotypeTrialInfo(type, 1, 3)));
    GiveMonotypeGuardianAttack(mon); // in case it has forgotten every one
    HealPokemon(mon);
    SetMonData(mon, MON_DATA_HELD_ITEM, &stone);
}

// Special: TRUE if the practice is still to come.
bool8 IsMonotypeMegaPracticeDue(void)
{
    u32 type = VarGet(VAR_MONOTYPE);

    return type < NUMBER_OF_MON_TYPES && sFoes[type] != SPECIES_NONE && VarGet(VAR_MONOTYPE_TRIALS) >= 2
        && !FlagGet(FLAG_MONOTYPE_MEGA_PRACTICE) && CheckBagHasItem(ITEM_MEGA_RING, 1);
}

// Special: STR_VAR_1 the mentor, STR_VAR_2 the guardian's nickname, STR_VAR_3 its Mega Stone.
void BufferMonotypeMegaPractice(void)
{
    u32 type = VarGet(VAR_MONOTYPE);
    u8 nickname[POKEMON_NAME_BUFFER_SIZE];
    struct Pokemon mon;

    CopyPracticeGuardian(&mon);
    GetMonData(&mon, MON_DATA_NICKNAME, nickname);
    StringGet_Nickname(nickname);
    StringCopy(gStringVar1, GetMonotypeMentorName(type));
    StringCopy(gStringVar2, nickname);
    CopyItemName(GetMonotypeTrialInfo(type, 1, 2), gStringVar3);
}

// Special: the mentor's own words to gStringVar4. VAR_RESULT 0: "try it", 1: after a Mega Evolution.
void BufferMonotypeMegaLine(void)
{
    StringExpandPlaceholders(gStringVar4, GetMonotypeMentorMegaLine(VarGet(VAR_MONOTYPE), gSpecialVar_Result != 0));
}

// Special: the mentor beside the player, in front where the guardian stood, else on another free side. With no
// free side nobody appears and the lines, which carry their name, are heard all the same.
void ShowMonotypePracticeMentor(void)
{
    struct ObjectEvent *player = &gObjectEvents[gPlayerAvatar.objectEventId];
    enum Direction facing = player->facingDirection;
    enum Direction sides[] = {facing, facing == DIR_NORTH || facing == DIR_SOUTH ? DIR_WEST : DIR_NORTH,
                              facing == DIR_NORTH || facing == DIR_SOUTH ? DIR_EAST : DIR_SOUTH, GetOppositeDirection(facing)};

    VarSet(VAR_OBJ_GFX_ID_4, GetMonotypeMentorGfx(VarGet(VAR_MONOTYPE)));
    for (u32 i = 0; i < ARRAY_COUNT(sides); i++)
    {
        s16 x = player->currentCoords.x, y = player->currentCoords.y;

        MoveCoords(sides[i], &x, &y);
        if (MapGridGetCollisionAt(x, y) || GetObjectEventIdByXY(x, y) != OBJECT_EVENTS_COUNT
         || MetatileBehavior_IsSurfableWaterOrUnderwater(MapGridGetMetatileBehaviorAt(x, y)))
            continue;
        SpawnSpecialObjectEventParameterized(OBJ_EVENT_GFX_VAR_4, GetTrainerFacingDirectionMovementType(GetOppositeDirection(sides[i])),
                                             LOCALID_MONOTYPE_PRACTICE_MENTOR, x, y, player->currentElevation);
        ObjectEventTurn(player, sides[i]);
        return;
    }
}

// The party is put away, and the guardian alone takes its place against the foe.
void BorrowMonotypePracticeParty(void)
{
    struct Pokemon guardian;
    u32 type = VarGet(VAR_MONOTYPE), move = MOVE_TACKLE, none = MOVE_NONE, ability = 0, shiny = FALSE, level;

    CopyPracticeGuardian(&guardian);
    memcpy(sParty, gParties[B_TRAINER_PLAYER], sizeof(sParty));
    sMoney = GetMoney(&gSaveBlock1Ptr->money);
    ZeroPlayerPartyMons();
    gParties[B_TRAINER_PLAYER][0] = guardian;
    CalculatePlayerPartyCount();

    level = GetMonData(&guardian, MON_DATA_LEVEL);
    level = level > PRACTICE_LEVELS_UNDER * 2 ? level - PRACTICE_LEVELS_UNDER : level;
    CreateScriptedWildMon(sFoes[type], level, ITEM_NONE);
    SetMonData(&gParties[B_TRAINER_OPPONENT_A][0], MON_DATA_ABILITY_NUM, &ability);
    SetMonData(&gParties[B_TRAINER_OPPONENT_A][0], MON_DATA_IS_SHINY, &shiny); // it can't be caught
    for (u32 i = 0; i < MAX_MON_MOVES; i++)
        SetMonData(&gParties[B_TRAINER_OPPONENT_A][0], MON_DATA_MOVE1 + i, i == 0 ? &move : &none);
    MonRestorePP(&gParties[B_TRAINER_OPPONENT_A][0]);
    sMegaEvolved = FALSE;
    gMonotypePracticeBattle = TRUE;
}

// The party as it was: its order, HP, PP and held items, and the money.
void ReturnMonotypePracticeParty(void)
{
    memcpy(gParties[B_TRAINER_PLAYER], sParty, sizeof(sParty));
    CalculatePlayerPartyCount();
    SetMoney(&gSaveBlock1Ptr->money, sMoney);
    gMonotypePracticeBattle = FALSE;
}

// Where the battle ends: won, lost or run from, the field comes back and the script goes on.
static void CB2_EndMonotypePractice(void)
{
    CpuFill16(0, (void *)(BG_PLTT), BG_PLTT_SIZE);
    ResetOamRange(0, 128);
    ReturnMonotypePracticeParty();
    SetMainCallback2(CB2_ReturnToFieldContinueScriptPlayMapMusic);
}

// Special (with waitstate): the practice fight.
void StartMonotypeMegaPractice(void)
{
    BorrowMonotypePracticeParty();
    BattleSetup_StartMonotypePractice(CB2_EndMonotypePractice);
}

bool32 IsMonotypePracticeBattle(void)
{
    return gMonotypePracticeBattle;
}

static bool32 HasPracticeMegaEvolved(void)
{
    return HasTrainerUsedGimmick(B_BATTLER_0, GIMMICK_MEGA);
}

// The foe stays up through a first turn without a Mega Evolution, so that there is a second turn to take it in.
bool32 MonotypePracticeFoeHoldsOn(enum BattlerId battler)
{
    return IsMonotypePracticeBattle() && !IsOnPlayerSide(battler) && gBattleResults.battleTurnCounter == 0
        && !HasPracticeMegaEvolved();
}

// After the first turn: whether the mentor calls out once more.
bool32 MonotypePracticeNeedsReminder(void)
{
    return IsMonotypePracticeBattle() && gBattleResults.battleTurnCounter == 1 && !HasPracticeMegaEvolved();
}

// Called as the battle ends, while it can still say what happened.
void MonotypeEndPracticeBattle(void)
{
    sMegaEvolved = HasPracticeMegaEvolved();
}

// Special: whether the player did Mega Evolve in the fight just over.
bool8 DidMonotypePracticeMega(void)
{
    return sMegaEvolved;
}
