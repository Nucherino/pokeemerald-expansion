#include "global.h"
#include "battle_main.h"
#include "battle_setup.h"
#include "battle_util.h"
#include "event_data.h"
#include "monotype.h"
#include "string_util.h"
#include "constants/characters.h"
#include "constants/opponents.h"

// What a boss says about the player's type just before the battle (EventScript_MonotypeBossLine).
// The dialogue is generated: dev_scripts/monotype_boss_text.py writes src/data/monotype_boss_text.h.
struct BossLines
{
    u16 trainers[2];
    u8 type;
    const u8 *lines[3]; // the player's type has the edge, neither has, the boss's type has
};

#include "data/monotype_boss_text.h"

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
    u8 *name;

    if (line == NULL)
        return FALSE;
    StringCopy(gStringVar1, gTypesInfo[type].name);
    for (name = gStringVar1; *name != EOS; name++) // "FIRE", as the game's dialogue writes types
    {
        if (*name >= CHAR_a && *name <= CHAR_z)
            *name -= CHAR_a - CHAR_A;
    }
    StringExpandPlaceholders(gStringVar4, line);
    return TRUE;
}
