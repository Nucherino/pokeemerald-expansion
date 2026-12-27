#include "global.h"
#include "battle.h"
#include "battle_main.h"
#include "battle_setup.h"
#include "battle_transition.h"
#include "battle_util.h"
#include "event_data.h"
#include "malloc.h"
#include "monotype.h"
#include "monotype_sim.h"
#include "string_util.h"
#include "constants/characters.h"
#include "constants/opponents.h"
#include "constants/monotype_lines.h"
#include "script.h"

// What a boss says about the player's type just before the battle (EventScript_MonotypeBossLine) and, sliding in,
// during it (GetMonotypeSlideLine), and who gets the VS screen (GetMonotypeVsColor).
// The dialogue is generated: dev_scripts/monotype_boss_text.py writes src/monotype/data/boss_text.h.
struct BossLines
{
    u16 trainers[2];
    u8 type;
    const u8 *lines[3]; // the player's type has the edge, neither has, the boss's type has
};

// What an ordinary person says about the player's type (`typeline`): one line, or by matchup against `type`
// (TYPE_NONE: lines[0] for everyone), or one per player type.
struct StoryLine
{
    u8 type;
    const u8 *lines[3];
    const u8 *const *byType;
};

// When a boss speaks in the fight.
enum
{
    SLIDE_HIT,  // the player's first super effective hit on them
    SLIDE_LAST, // their last Pokémon comes out
    SLIDE_MEGA, // before their Mega Evolution
    SLIDE_MOMENTS,
};

struct BossSlides
{
    u16 trainer;
    u8 type;
    const u8 *lines[SLIDE_MOMENTS][3]; // as in BossLines; NULL: the middle one (a rematch has only that)
};

#include "data/boss_text.h"

// The VS screen (the mugshot transition) beside the League's, whose colors are in trainers.party: these are here
// because the rival alone is 32 trainers there. The rival's fights are all green.
static const struct
{
    u16 trainers[2]; // the second: a Leader's rematch
    u8 color;
} sVsColors[] =
{
    {{TRAINER_ROXANNE_1, TRAINER_ROXANNE_5}, MUGSHOT_COLOR_PINK},
    {{TRAINER_BRAWLY_1, TRAINER_BRAWLY_5}, MUGSHOT_COLOR_BLUE},
    {{TRAINER_WATTSON_1, TRAINER_WATTSON_5}, MUGSHOT_COLOR_YELLOW},
    {{TRAINER_FLANNERY_1, TRAINER_FLANNERY_5}, MUGSHOT_COLOR_PINK},
    {{TRAINER_NORMAN_1, TRAINER_NORMAN_5}, MUGSHOT_COLOR_PURPLE},
    {{TRAINER_WINONA_1, TRAINER_WINONA_5}, MUGSHOT_COLOR_BLUE},
    {{TRAINER_TATE_AND_LIZA_1, TRAINER_TATE_AND_LIZA_5}, MUGSHOT_COLOR_PURPLE},
    {{TRAINER_JUAN_1, TRAINER_JUAN_5}, MUGSHOT_COLOR_BLUE},
    {{TRAINER_MAXIE_MOSSDEEP}, MUGSHOT_COLOR_PINK},
    {{TRAINER_ARCHIE}, MUGSHOT_COLOR_BLUE},
};

// "FIRE", as the game's dialogue writes types.
void BufferMonotypeCapitals(u8 *dest, const u8 *name)
{
    StringCopy(dest, name);
    for (; *dest != EOS; dest++)
    {
        if (*dest >= CHAR_a && *dest <= CHAR_z)
            *dest -= CHAR_a - CHAR_A;
    }
}

static void BufferTypeName(u8 *dest, u32 type)
{
    BufferMonotypeCapitals(dest, gTypesInfo[type].name);
}

// Special: {STR_VAR_1} becomes the Pokémon Wally caught, for his lines that name it: as it is in his team at Mauville
// (players: he named BUDEW and sent out what it had evolved into). His first Pokémon comes out last.
void BufferMonotypeWallyMon(void)
{
    enum Species species = GetMonotypeWallyMon();
    struct Pokemon *party = AllocZeroed(sizeof(*party) * PARTY_SIZE);

    if (party != NULL)
    {
        u32 count = MonotypeBuildGeneratedBoss(party, GetTrainerStructFromId(TRAINER_WALLY_MAUVILLE));

        if (count != 0)
            species = GetMonData(&party[count - 1], MON_DATA_SPECIES);
        Free(party);
    }
    BufferMonotypeCapitals(gStringVar1, GetSpeciesName(species));
}

// Which of a boss's three lines: 0 if the player's type beats theirs, 1 if neither beats the other or both do, 2 if theirs beats it.
static u32 GetMatchup(u32 type, u32 bossType)
{
    return 1 - (GetTypeModifier(type, bossType) > UQ_4_12(1.0)) + (GetTypeModifier(bossType, type) > UQ_4_12(1.0));
}

// The line with {STR_VAR_1} (the player's type) still in it, or NULL for a trainer with nothing to say.
const u8 *GetMonotypeBossLine(u32 trainerId, u32 type)
{
    if (trainerId == TRAINER_NONE || type >= NUMBER_OF_MON_TYPES)
        return NULL;
    if (trainerId == TRAINER_WALLACE)
        return sChampionLines[type];
    if (GetMonotypeRivalFight(trainerId) == 1) // Rustboro: the first team built against the player's type
        return sRivalLines[type];
    if (trainerId == TRAINER_WALLY_VR_1)
        return sWallyLines[type];
    for (u32 i = 0; i < ARRAY_COUNT(sBossLines); i++)
    {
        const struct BossLines *boss = &sBossLines[i];

        if (boss->trainers[0] == trainerId || boss->trainers[1] == trainerId)
            return boss->lines[GetMatchup(type, boss->type)];
    }
    return NULL;
}

// The VS screen's color for this trainer, MUGSHOT_COLOR_NONE for one without it.
u32 GetMonotypeVsColor(u32 trainerId)
{
    if (DoesTrainerHaveMugshot(trainerId))
        return GetTrainerMugshotColorFromId(trainerId);
    if (trainerId == TRAINER_NONE)
        return MUGSHOT_COLOR_NONE;
    for (u32 i = 0; i < ARRAY_COUNT(sVsColors); i++)
    {
        if (sVsColors[i].trainers[0] == trainerId || sVsColors[i].trainers[1] == trainerId)
            return sVsColors[i].color;
    }
    return GetMonotypeRivalFight(trainerId) >= 0 ? MUGSHOT_COLOR_GREEN : MUGSHOT_COLOR_NONE;
}

// The simulator's bosses keep quiet, and so do those of the facilities and of link and recorded battles.
bool32 IsMonotypeBossQuiet(void)
{
    return gMonotypeSim.state == MONOTYPE_SIM_RUNNING
        || HasAnyBattleFlags(BATTLE_TYPE_FRONTIER | BATTLE_TYPE_TRAINER_HILL | BATTLE_TYPE_EREADER_TRAINER | BATTLE_TYPE_LINK | BATTLE_TYPE_RECORDED);
}

// The boss's words when the Pokémon that beat you last time falls (revenge.c).
const u8 *GetMonotypeRevengeLine(u32 memory)
{
    return sRevengeLines[memory];
}

// What this trainer says at this moment of the fight to a player of `type`, or NULL. {STR_VAR_1} and {STR_VAR_2} are
// still in it: BufferMonotypeSlideTypes fills them as it is printed.
const u8 *GetMonotypeSlideLine(u32 trainerId, enum TrainerSlideType slideId, u32 type)
{
    u32 moment;
    s32 fight;

    switch (slideId)
    {
    case TRAINER_SLIDE_DEFENDER_TAKES_FIRST_SUPER_EFFECTIVE_HIT:
        moment = SLIDE_HIT;
        break;
    case TRAINER_SLIDE_SELF_LAST_SWITCHIN:
        moment = SLIDE_LAST;
        break;
    case TRAINER_SLIDE_SELF_MEGA_EVOLUTION:
        moment = SLIDE_MEGA;
        break;
    default:
        return NULL;
    }
    if (trainerId == TRAINER_NONE || type == TYPE_NONE || type >= NUMBER_OF_MON_TYPES || IsMonotypeBossQuiet())
        return NULL;
    for (u32 i = 0; i < ARRAY_COUNT(sBossSlides); i++)
    {
        const struct BossSlides *boss = &sBossSlides[i];

        if (boss->trainer == trainerId)
        {
            const u8 *line = boss->lines[moment][GetMatchup(type, boss->type)];
            return line != NULL ? line : boss->lines[moment][1];
        }
    }
    fight = GetMonotypeRivalFight(trainerId);
    return fight >= 1 ? sRivalSlides[moment][fight - 1] : NULL; // 0 is Route 103
}

// For the line above: the player's type, and the rival's.
void BufferMonotypeSlideTypes(void)
{
    u32 type = VarGet(VAR_MONOTYPE);

    if (type == TYPE_NONE || type >= NUMBER_OF_MON_TYPES)
        return;
    BufferTypeName(gStringVar1, type);
    BufferTypeName(gStringVar2, GetMonotypeRivalType(type));
}

// Special: the line for the trainer about to be fought goes to gStringVar4. FALSE if there is none.
bool8 BufferMonotypeBossLine(void)
{
    u32 type = VarGet(VAR_MONOTYPE);
    const u8 *line = type != TYPE_NONE ? GetMonotypeBossLine(TRAINER_BATTLE_PARAM.opponentA, type) : NULL;

    if (line == NULL)
        return FALSE;
    BufferTypeName(gStringVar1, type);
    StringExpandPlaceholders(gStringVar4, line);
    return TRUE;
}

// The line goes to gStringVar4 with the player's type, their mentor and a type that beats theirs filled in.
// FALSE if the run has no type.
bool32 BufferMonotypeStoryLine(u32 id)
{
    u32 type = VarGet(VAR_MONOTYPE);
    const struct StoryLine *story = &sStoryLines[id];
    const u8 *line;

    if (id >= LINE_COUNT || type == TYPE_NONE || type >= NUMBER_OF_MON_TYPES || GetMonotypeMentorName(type) == NULL)
        return FALSE;
    if (story->byType != NULL)
        line = story->byType[type];
    else if (story->type == TYPE_NONE)
        line = story->lines[0];
    else
        line = story->lines[GetMatchup(type, story->type)];
    BufferTypeName(gStringVar1, type);
    StringCopy(gStringVar2, GetMonotypeMentorName(type));
    for (u32 foe = NUMBER_OF_MON_TYPES - 1; foe > TYPE_NONE; foe--) // from the end: the well-known ones come first (FIRE: WATER)
    {
        if (foe != TYPE_MYSTERY && foe != TYPE_STELLAR && GetTypeModifier(foe, type) > UQ_4_12(1.0))
        {
            BufferTypeName(gStringVar3, foe);
            break;
        }
    }
    StringExpandPlaceholders(gStringVar4, line);
    return TRUE;
}

// `typeline LINE`: the person says it, if the run has a type.
void ScrCmd_typeline(struct ScriptContext *ctx)
{
    u32 id = ScriptReadByte(ctx);

    Script_RequestEffects(SCREFF_V1 | SCREFF_HARDWARE);
    if (BufferMonotypeStoryLine(id))
        ScriptCall(ctx, EventScript_MonotypeSay);
}
