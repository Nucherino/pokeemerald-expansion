// What a lost fight leaves behind: the mentor's corner after a lost Gym or rival fight (which Pokémon felled the most
// of yours, and what you already have against it), and no money lost to a boss.
#include "global.h"
#include "battle.h"
#include "battle_controllers.h"
#include "battle_setup.h"
#include "battle_util.h"
#include "data.h"
#include "fieldmap.h"
#include "event_data.h"
#include "event_object_movement.h"
#include "item.h"
#include "monotype.h"
#include "move.h"
#include "party_menu.h"
#include "pokemon.h"
#include "pokemon_storage_system.h"
#include "string_util.h"
#include "constants/abilities.h"
#include "constants/characters.h"
#include "constants/event_object_movement.h"
#include "constants/event_objects.h"
#include "constants/trainers.h"

// The mentor's spot in a Pokémon Center, left of where you stand after a whiteout.
#define LOSS_MENTOR_X 6
#define LOSS_MENTOR_Y 4

static EWRAM_DATA u8 sKnockouts[PARTY_SIZE] = {0};  // of yours, by each of the trainer's Pokémon, in this battle
// Kept as they knock yours out: the trainer's party is already empty when a lost battle ends.
static EWRAM_DATA struct { enum Species species; enum Ability ability; u8 level; } sFoes[PARTY_SIZE] = {0};
static EWRAM_DATA u8 sTopLevel = 0;                 // of the trainer's team, in this battle
// The lost fight the mentor still has to talk about: its memory + 1 (a Leader's, or MONOTYPE_MEMORY_RIVAL), 0 if none.
static EWRAM_DATA u8 sTalk = 0;
static EWRAM_DATA u8 sTalkKnockouts = 0;
static EWRAM_DATA u8 sTalkLevel = 0;                // the rival's strongest; a Leader's is read off the team
static EWRAM_DATA enum Species sTalkSpecies = 0;
static EWRAM_DATA enum Ability sTalkAbility = 0;

void MonotypeResetKnockouts(void)
{
    memset(sKnockouts, 0, sizeof(sKnockouts));
    memset(sFoes, 0, sizeof(sFoes));
    sTopLevel = 0;
    MonotypeResetRevenge();
}

// Called as one of your side's Pokémon faints: the trainer's Pokémon that did it gets the knock-out. Recoil, poison
// and the like count for the one in front of it.
void MonotypeCountFaint(enum BattlerId battler)
{
    enum BattlerId foe = gBattlerAttacker;

    if (GetBattlerTrainer(battler) != B_TRAINER_PLAYER)
        return;
    if (foe >= gBattlersCount || IsOnPlayerSide(foe))
    {
        foe = GetOppositeBattler(battler);
        if (gBattlersCount > 2 && !IsBattlerAlive(foe))
            foe = GetPartnerBattler(foe);
    }
    if (GetBattlerTrainer(foe) == B_TRAINER_OPPONENT_A && gBattlerPartyIndexes[foe] < PARTY_SIZE)
    {
        u32 slot = gBattlerPartyIndexes[foe];
        struct Pokemon *mon = GetBattlerMon(foe);

        sKnockouts[slot]++;
        sFoes[slot].species = GetMonData(mon, MON_DATA_SPECIES);
        sFoes[slot].ability = GetMonAbility(mon);
        sFoes[slot].level = GetMonData(mon, MON_DATA_LEVEL);
        for (u32 i = 0; i < PARTY_SIZE; i++)
            sTopLevel = max(sTopLevel, GetMonData(&gParties[B_TRAINER_OPPONENT_A][i], MON_DATA_LEVEL));
    }
}

u32 GetMonotypeKnockouts(u32 partyIndex)
{
    return sKnockouts[partyIndex];
}

u32 GetMonotypeBeatenBy(u32 leader)
{
    return GetMonotypeRemembered(leader);
}

// The level of the Leader's strongest Pokémon against your type, and in `species` what it is.
static u32 GetGymAce(u32 gym, enum Species *species)
{
    return GetMonotypeGymAceLevel(gym, GetTrainerStructFromId(GetMonotypeGymTrainerId(gym)), species);
}

// Called as a trainer battle ends. A lost fight against a Gym Leader, the rival, Maxie, Archie or the League keeps the
// species that felled the most of yours (of equals, the strongest) until that fight is won (revenge.c). After one
// against a Leader or the rival the mentor talks about it.
void MonotypeEndTrainerBattle(bool32 lost)
{
    s32 memory = GetMonotypeMemory(TRAINER_BATTLE_PARAM.opponentA), gym = GetMonotypeGym(TRAINER_BATTLE_PARAM.opponentA);
    bool32 rival = GetMonotypeRivalFight(TRAINER_BATTLE_PARAM.opponentA) >= 0; // Route 103 too, which keeps no memory
    u32 best = 0, bestScore = 0;
    enum Species species;

    if (memory < 0 && !rival)
        return;
    if (rival || gym >= 0)
        sTalk = 0;
    if (!lost)
    {
        if (memory >= 0)
            SetMonotypeRemembered(memory, SPECIES_NONE);
        return;
    }
    for (u32 i = 0; i < PARTY_SIZE; i++)
    {
        u32 score = sKnockouts[i] * (MAX_LEVEL + 1) + sFoes[i].level;

        if (sKnockouts[i] != 0 && score > bestScore)
        {
            best = i;
            bestScore = score;
        }
    }
    species = sFoes[best].species;
    if (gym < 0 && memory >= 0) // nothing to remember if none of theirs felled one
        SetMonotypeRemembered(memory, sKnockouts[best] != 0 ? species : SPECIES_NONE);
    if (!rival && gym < 0)
        return; // no mentor's talk for the others
    sTalkAbility = sFoes[best].ability;
    sTalkKnockouts = sKnockouts[best];
    sTalkLevel = sTopLevel;
    if (rival && sTalkKnockouts == 0)
        return;
    if (sTalkKnockouts == 0) // yours went down some other way: the Leader's strongest
    {
        GetGymAce(gym, &species);
        sTalkAbility = GetSpeciesAbility(species, 0);
    }
    sTalkSpecies = species;
    if (!rival)
        SetMonotypeRemembered(memory, species);
    sTalk = (rival ? MONOTYPE_MEMORY_RIVAL : memory) + 1;
}

// Everyone whose defeat of you costs no money.
bool32 IsMonotypeBossClass(u32 trainerClass)
{
    switch (trainerClass)
    {
    case TRAINER_CLASS_LEADER:
    case TRAINER_CLASS_RIVAL: // May, Brendan, Wally, Steven
    case TRAINER_CLASS_AQUA_ADMIN:
    case TRAINER_CLASS_AQUA_LEADER:
    case TRAINER_CLASS_MAGMA_ADMIN:
    case TRAINER_CLASS_MAGMA_LEADER:
    case TRAINER_CLASS_ELITE_FOUR:
    case TRAINER_CLASS_CHAMPION:
        return TRUE;
    }
    return FALSE;
}

bool32 IsMonotypeBossBattle(void)
{
    if (!(gBattleTypeFlags & BATTLE_TYPE_TRAINER) || (gBattleTypeFlags & (BATTLE_TYPE_LINK | BATTLE_TYPE_FRONTIER | BATTLE_TYPE_TRAINER_HILL | BATTLE_TYPE_SECRET_BASE)))
        return FALSE;
    return IsMonotypeBossClass(GetTrainerClassFromId(TRAINER_BATTLE_PARAM.opponentA))
        || ((gBattleTypeFlags & BATTLE_TYPE_TWO_OPPONENTS) && IsMonotypeBossClass(GetTrainerClassFromId(TRAINER_BATTLE_PARAM.opponentB)));
}

static bool32 HasLossMentor(void)
{
    return GetMonotypeMentorName(VarGet(VAR_MONOTYPE)) != NULL;
}

bool32 IsMonotypeLossTalkWaiting(void)
{
    return sTalk != 0;
}

// Called before the screen fades back in after a whiteout. At home there is no mentor, and nothing is said.
void MonotypeShowLossMentor(bool32 atHome)
{
    if (atHome || !HasLossMentor())
        sTalk = 0;
    if (sTalk == 0)
        return;
    VarSet(VAR_OBJ_GFX_ID_4, GetMonotypeMentorGfx(VarGet(VAR_MONOTYPE)));
    SpawnSpecialObjectEventParameterized(OBJ_EVENT_GFX_VAR_4, MOVEMENT_TYPE_FACE_RIGHT, LOCALID_MONOTYPE_LOSS_MENTOR,
                                         LOSS_MENTOR_X + MAP_OFFSET, LOSS_MENTOR_Y + MAP_OFFSET, 3);
}

// Special: TRUE if the mentor has a lost fight to talk about; VAR_0x8004 the Leader (enum MonotypeMemory), or MONOTYPE_MEMORY_RIVAL.
bool8 SetUpMonotypeLossTalk(void)
{
    if (!IsMonotypeLossTalkWaiting())
        return FALSE;
    gSpecialVar_0x8004 = sTalk - 1;
    return TRUE;
}

void ClearMonotypeLossTalk(void)
{
    sTalk = 0;
}

static void CopyInCapitals(u8 *dest, const u8 *src)
{
    for (dest = StringCopy(dest, src) - StringLength(src); *dest != EOS; dest++)
    {
        if (*dest >= CHAR_a && *dest <= CHAR_z)
            *dest -= CHAR_a - CHAR_A;
    }
}

// Special: STR_VAR_1 the mentor, STR_VAR_2 the Leader, STR_VAR_3 the Gym's type in capitals. For the rival STR_VAR_2
// is the rival's type and STR_VAR_3 yours.
void BufferMonotypeLossBoss(void)
{
    u32 type = VarGet(VAR_MONOTYPE), gym;

    StringCopy(gStringVar1, GetMonotypeMentorName(type));
    if (gSpecialVar_0x8004 == MONOTYPE_MEMORY_RIVAL)
    {
        CopyInCapitals(gStringVar2, gTypesInfo[GetMonotypeRivalType(type)].name);
        CopyInCapitals(gStringVar3, gTypesInfo[type].name);
        return;
    }
    gym = GetMonotypeRoadPlace(gSpecialVar_0x8004);
    StringCopy(gStringVar2, GetMonotypeGymLeaderName(gym));
    CopyInCapitals(gStringVar3, gTypesInfo[gMonotypeGymTypes[gym]].name);
}

// Special (VAR_0x8004: the Leader, enum MonotypeMemory): STR_VAR_1 the level of the Leader's strongest Pokémon.
void BufferMonotypeGymAce(void)
{
    enum Species species = SPECIES_NONE;

    ConvertIntToDecimalStringN(gStringVar1, GetGymAce(GetMonotypeRoadPlace(gSpecialVar_0x8004), &species), STR_CONV_MODE_LEFT_ALIGN, 3);
}

// Special: STR_VAR_1 the level to aim for (the Leader's or the rival's strongest), STR_VAR_2 the Pokémon that felled the most of yours, STR_VAR_3 how many.
// Returns how many: none, if yours went down some other way.
u16 BufferMonotypeLossFoe(void)
{
    static const u8 *const sCounts[PARTY_SIZE] =
    {
        COMPOUND_STRING("one"), COMPOUND_STRING("two"), COMPOUND_STRING("three"),
        COMPOUND_STRING("four"), COMPOUND_STRING("five"), COMPOUND_STRING("six"),
    };
    u32 count = min(sTalkKnockouts, PARTY_SIZE);

    if (gSpecialVar_0x8004 == MONOTYPE_MEMORY_RIVAL)
        ConvertIntToDecimalStringN(gStringVar1, sTalkLevel, STR_CONV_MODE_LEFT_ALIGN, 3);
    else
        BufferMonotypeGymAce();
    StringCopy(gStringVar2, GetSpeciesName(sTalkSpecies));
    if (count != 0)
        StringCopy(gStringVar3, sCounts[count - 1]);
    return count;
}

// How hard a move of `moveType` hits `foe`: UQ_4_12, and 0 if its ability takes the move.
static uq4_12_t GetEffectiveness(enum Type type, enum Species foe, enum Ability ability)
{
    enum Type first = GetSpeciesType(foe, 0), second = GetSpeciesType(foe, 1);
    uq4_12_t modifier;

    switch (ability)
    {
    case ABILITY_LEVITATE:
    case ABILITY_EARTH_EATER:
        if (type == TYPE_GROUND)
            return 0;
        break;
    case ABILITY_WATER_ABSORB:
    case ABILITY_STORM_DRAIN:
    case ABILITY_DRY_SKIN:
        if (type == TYPE_WATER)
            return 0;
        break;
    case ABILITY_VOLT_ABSORB:
    case ABILITY_LIGHTNING_ROD:
    case ABILITY_MOTOR_DRIVE:
        if (type == TYPE_ELECTRIC)
            return 0;
        break;
    case ABILITY_FLASH_FIRE:
    case ABILITY_WELL_BAKED_BODY:
        if (type == TYPE_FIRE)
            return 0;
        break;
    case ABILITY_SAP_SIPPER:
        if (type == TYPE_GRASS)
            return 0;
        break;
    default:
        break;
    }
    modifier = GetTypeModifier(type, first);
    if (second != first)
        modifier = uq4_12_multiply(modifier, GetTypeModifier(type, second));
    return modifier;
}

// How good a move is as an answer to `foe`: the harder hit first, then the power; 0 if it is not super effective.
static u32 ScoreMove(enum Move move, enum Species foe, enum Ability ability)
{
    uq4_12_t modifier;

    if (move == MOVE_NONE || GetMoveCategory(move) == DAMAGE_CATEGORY_STATUS || GetMovePower(move) < 2)
        return 0;
    modifier = GetEffectiveness(GetMoveType(move), foe, ability);
    if (modifier <= UQ_4_12(1.0))
        return 0;
    return (modifier / UQ_4_12(1.0) << 16) + GetMovePower(move);
}

// The best super effective attack this Pokémon knows against `foe`: a score (the higher level first, then the harder
// hit), 0 if it has none.
static u32 FindAnswer(struct BoxPokemon *mon, u32 level, enum Species foe, enum Ability ability, enum Move *move)
{
    u32 best = 0;
    enum Species species = GetBoxMonData(mon, MON_DATA_SPECIES_OR_EGG);

    if (species == SPECIES_NONE || species == SPECIES_EGG)
        return 0;
    for (u32 i = 0; i < MAX_MON_MOVES; i++)
    {
        enum Move known = GetBoxMonData(mon, MON_DATA_MOVE1 + i);
        u32 score = ScoreMove(known, foe, ability);

        if (score == 0)
            continue;
        score += level << 24;
        if (score > best)
        {
            best = score;
            *move = known;
        }
    }
    return best;
}

static void BufferAnswer(struct BoxPokemon *mon, enum Move move)
{
    u8 nickname[POKEMON_NAME_BUFFER_SIZE];

    GetBoxMonData(mon, MON_DATA_NICKNAME, nickname);
    StringGet_Nickname(nickname);
    StringCopy(gStringVar1, nickname);
    StringCopy(gStringVar2, GetMoveName(move));
    gSpecialVar_0x8006 = move;
}

// Against the rival, with no such move on any Pokémon: the best TM in the Bag that someone in the party can learn
// (STR_VAR_1 who, STR_VAR_2 the move). Or the exchange aide, if he would swap now: STR_VAR_1 your type. Or training:
// STR_VAR_1 the level.
static enum MonotypeLossAnswer BufferRivalAnswer(u32 type, enum Species foe, enum Ability ability)
{
    u32 best = 0;
    struct BoxPokemon *learner = NULL;
    enum Move move = MOVE_NONE;

    for (u32 i = 0; i < BAG_TMHM_COUNT; i++)
    {
        enum Move taught = GetItemTMHMMoveId(GetBagItemId(POCKET_TM_HM, i));
        u32 score = ScoreMove(taught, foe, ability);

        for (u32 j = 0; score > best && j < PARTY_SIZE; j++)
        {
            struct Pokemon *mon = &gParties[B_TRAINER_PLAYER][j];
            enum Species species = GetMonData(mon, MON_DATA_SPECIES_OR_EGG);

            if (species != SPECIES_NONE && species != SPECIES_EGG && CanLearnTeachableMove(species, taught))
            {
                best = score;
                learner = &mon->box;
                move = taught;
            }
        }
    }
    if (learner != NULL)
    {
        BufferAnswer(learner, move);
        return MONOTYPE_ANSWER_TM_BAG;
    }
    if (GetMonotypeExchangesLeft() != 0 && StartMonotypeExchange() >= 3)
    {
        CopyInCapitals(gStringVar1, gTypesInfo[type].name);
        return MONOTYPE_ANSWER_TRADE;
    }
    ConvertIntToDecimalStringN(gStringVar1, sTalkLevel, STR_CONV_MODE_LEFT_ALIGN, 3);
    return MONOTYPE_ANSWER_TRAIN;
}

// The mentor's answer to `foe` in the lost fight `memory` (a Leader's, or MONOTYPE_MEMORY_RIVAL). A super effective move in the party, or else in the PC: STR_VAR_1 the
// Pokémon, STR_VAR_2 the move. Or his TM for the Gym: not yet given, VAR_0x8005 is the one to give; or given and
// someone could still learn it (STR_VAR_1 who, STR_VAR_2 the move). Or training: STR_VAR_1 the level.
enum MonotypeLossAnswer BufferMonotypeLossAnswerFor(u32 memory, enum Species foe, enum Ability ability)
{
    u32 type = VarGet(VAR_MONOTYPE), best = 0, score, gym;
    struct BoxPokemon *answerer = NULL;
    enum Move move = MOVE_NONE, found = MOVE_NONE;

    for (u32 i = 0; i < PARTY_SIZE; i++)
    {
        struct Pokemon *mon = &gParties[B_TRAINER_PLAYER][i];

        score = FindAnswer(&mon->box, GetMonData(mon, MON_DATA_LEVEL), foe, ability, &found);
        if (score > best)
        {
            best = score;
            answerer = &mon->box;
            move = found;
        }
    }
    if (answerer != NULL)
    {
        BufferAnswer(answerer, move);
        return MONOTYPE_ANSWER_PARTY;
    }
    for (u32 box = 0; box < TOTAL_BOXES_COUNT; box++)
    {
        for (u32 position = 0; position < IN_BOX_COUNT; position++)
        {
            struct BoxPokemon *mon = GetBoxedMonPtr(box, position);

            if (GetBoxMonData(mon, MON_DATA_SPECIES) == SPECIES_NONE)
                continue;
            score = FindAnswer(mon, GetLevelFromBoxMonExp(mon), foe, ability, &found);
            if (score > best)
            {
                best = score;
                answerer = mon;
                move = found;
            }
        }
    }
    if (answerer != NULL)
    {
        BufferAnswer(answerer, move);
        return MONOTYPE_ANSWER_PC;
    }
    if (memory == MONOTYPE_MEMORY_RIVAL)
        return BufferRivalAnswer(type, foe, ability);

    gym = GetMonotypeRoadPlace(memory);
    if (!GetMonotypeGymTip(memory, FALSE))
    {
        gSpecialVar_0x8005 = GetMonotypeGymTm(type, gym);
        gSpecialVar_0x8006 = GetItemTMHMMoveId(gSpecialVar_0x8005);
        StringCopy(gStringVar2, GetMoveName(gSpecialVar_0x8006));
        return MONOTYPE_ANSWER_TM_GIVE;
    }
    for (u32 i = 0; GetMonotypeGymTmChoice(type, gym, i) != ITEM_NONE; i++)
    {
        u32 item = GetMonotypeGymTmChoice(type, gym, i);

        if (!CheckBagHasItem(item, 1))
            continue;
        move = GetItemTMHMMoveId(item);
        for (u32 j = 0; j < PARTY_SIZE; j++)
        {
            struct Pokemon *mon = &gParties[B_TRAINER_PLAYER][j];
            enum Species species = GetMonData(mon, MON_DATA_SPECIES_OR_EGG);

            if (species != SPECIES_NONE && species != SPECIES_EGG && CanLearnTeachableMove(species, move) && !MonKnowsMove(mon, move))
            {
                BufferAnswer(&mon->box, move);
                return MONOTYPE_ANSWER_TM_TEACH;
            }
        }
    }
    {
        enum Species species = SPECIES_NONE;

        ConvertIntToDecimalStringN(gStringVar1, GetGymAce(gym, &species), STR_CONV_MODE_LEFT_ALIGN, 3);
    }
    return MONOTYPE_ANSWER_TRAIN;
}

// Special: BufferMonotypeLossAnswerFor the fight just lost; returns which answer.
u16 BufferMonotypeLossAnswer(void)
{
    return BufferMonotypeLossAnswerFor(gSpecialVar_0x8004, sTalkSpecies, sTalkAbility);
}
