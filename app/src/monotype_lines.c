#include "global.h"
#include "battle_main.h"
#include "battle_setup.h"
#include "battle_util.h"
#include "event_data.h"
#include "malloc.h"
#include "monotype.h"
#include "string_util.h"
#include "constants/characters.h"
#include "constants/opponents.h"
#include "constants/monotype_lines.h"
#include "script.h"

// What a boss says about the player's type just before the battle (EventScript_MonotypeBossLine).
// The dialogue is generated: dev_scripts/monotype_boss_text.py writes src/data/monotype_boss_text.h.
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

#include "data/monotype_boss_text.h"

// "FIRE", as the game's dialogue writes types.
static void BufferUpperCase(u8 *dest, const u8 *name)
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
    BufferUpperCase(dest, gTypesInfo[type].name);
}

// Special: {STR_VAR_1} becomes the Pokémon Wally caught, for his lines that name it: as it is in his team at Mauville
// (players, Dec 24: he named BUDEW and sent out what it had evolved into). His first Pokémon comes out last.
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
    BufferUpperCase(gStringVar1, GetSpeciesName(species));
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
        {
            s32 edge = (GetTypeModifier(type, boss->type) > UQ_4_12(1.0)) - (GetTypeModifier(boss->type, type) > UQ_4_12(1.0));
            return boss->lines[1 - edge];
        }
    }
    return NULL;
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
        line = story->lines[1 - (GetTypeModifier(type, story->type) > UQ_4_12(1.0)) + (GetTypeModifier(story->type, type) > UQ_4_12(1.0))];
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
