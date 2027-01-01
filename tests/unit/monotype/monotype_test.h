#ifndef GUARD_TEST_MONOTYPE_H
#define GUARD_TEST_MONOTYPE_H

// What the files of tests/unit/monotype/ share: the includes, and the helpers that more than one of them uses.
// A helper of one area stays in that area's file.

#include "global.h"
#include "battle.h"
#include "battle_anim.h"
#include "event_data.h"
#include "field_move.h"
#include "field_player_avatar.h"
#include "item.h"
#include "item_use.h"
#include "move_relearner.h"
#include "pokemon_storage_system.h"
#include "pokedex.h"
#include "string_util.h"
#include "constants/monotype_quests.h"
#include "constants/monotype_lines.h"
#include "text.h"
#include "constants/event_objects.h"
#include "shop_criteria.h"
#include "monotype.h"
#include "monotype_sim.h"
#include "party_menu.h"
#include "monotype_party_grid.h"
#include "monotype_marks.h"
#include "constants/map_types.h"
#include "constants/trade.h"
#include "battle_gimmick.h"
#include "field_effect.h"
#include "battle_setup.h"
#include "battle_transition.h"
#include "trainer_slide.h"
#include "battle_ai_main.h"
#include "constants/battle_ai.h"
#include "data.h"
#include "trainer_util.h"
#include "constants/opponents.h"
#include "money.h"
#include "test/overworld_script.h"
#include "wild_encounter.h"
#include "wild_encounter_ow.h"
#include "overworld.h"
#include "region_map.h"
#include "fieldmap.h"
#include "script.h"
#include "constants/trainer_types.h"
#include "constants/regions.h"
#include "test/test.h"
#include "battle_gfx_sfx_util.h"
#include "decompress.h"
#include "malloc.h"
#include "palette.h"
#include "constants/rgb.h"
#include "util.h"

static inline bool32 HasType(enum Species species, enum Type type)
{
    return GetSpeciesType(species, 0) == type || GetSpeciesType(species, 1) == type;
}

// Region-locked evolutions (e.g. Cubone into Alolan Marowak) can't happen in Hoenn.
static inline bool32 IsRegionLocked(const struct Evolution *evolution)
{
    for (u32 i = 0; evolution->params != NULL && evolution->params[i].condition != CONDITIONS_END; i++)
    {
        if (evolution->params[i].condition == IF_REGION && evolution->params[i].arg1 != REGION_HOENN)
            return TRUE;
    }
    return FALSE;
}

// CreateMon leaves HP at 0, so this also calculates stats.
static inline void CreatePartyMon(u32 slot, enum Species species)
{
    CreateMon(&gParties[B_TRAINER_PLAYER][slot], species, 20, 0, OTID_STRUCT_PLAYER_ID);
    CalculateMonStats(&gParties[B_TRAINER_PLAYER][slot]);
    CalculatePlayerPartyCount();
}

static inline bool32 IsValidMonotype(enum Type type)
{
    return type != TYPE_NONE && type != TYPE_MYSTERY && type != TYPE_STELLAR;
}

// Multi-hit moves count as 3 hits (S6).
static inline u32 EffectivePower(enum Move move)
{
    if (IsMultiHitMove(move))
        return GetMovePower(move) * 3;
    return GetMovePower(move) * max(1, GetMoveStrikeCount(move));
}

static inline void SetMap(u32 map)
{
    gSaveBlock1Ptr->location.mapGroup = MAP_GROUP(map);
    gSaveBlock1Ptr->location.mapNum = MAP_NUM(map);
}

static inline bool32 PickOfMap(u32 map, const struct WildEncounterTypes *table, enum Species species)
{
    return IsMonotypePickOfMap(MAP_GROUP(map), MAP_NUM(map), table, species);
}

// The same with the map's own table, at any time of day.
static inline bool32 IsPickOf(u32 map, enum Species species)
{
    for (u32 i = 0; gWildMonHeaders[i].mapGroup != MAP_GROUP(MAP_UNDEFINED); i++)
    {
        if (gWildMonHeaders[i].mapGroup == MAP_GROUP(map) && gWildMonHeaders[i].mapNum == MAP_NUM(map))
            return PickOfMap(map, &gWildMonHeaders[i].encounterTypes[0], species);
    }
    return FALSE;
}

// A request for the simulator: a team shaped as asked (BAL-024), here the starter and ordinary catches, every place alike.
static inline void ShapedSim(struct MonotypeSim *sim, u32 type, u32 badges, u32 size, u32 seed)
{
    memset(sim, 0, sizeof(*sim));
    sim->team = MONOTYPE_SIM_TEAM_SHAPED;
    sim->type = type;
    sim->badges = badges;
    sim->seed = seed;
    for (u32 i = 0; i < size; i++)
    {
        sim->slots[i].kind = i == 0 ? MONOTYPE_SIM_SLOT_STARTER : MONOTYPE_SIM_SLOT_CATCH;
        sim->slots[i].hp = 100;
    }
    VarSet(VAR_MONOTYPE, type);
}

// Whether every line of a text fits the message box (208 pixels), once its placeholders are filled in.
static inline bool32 TextFits(const u8 *source)
{
    u8 line[128];
    const u8 *text;
    u32 length = 0;

    StringExpandPlaceholders(gStringVar4, source);
    for (text = gStringVar4; ; text++)
    {
        if (*text == CHAR_NEWLINE || *text == CHAR_PROMPT_CLEAR || *text == CHAR_PROMPT_SCROLL || *text == EOS)
        {
            line[length] = EOS;
            if (GetStringWidth(FONT_NORMAL, line, 0) > 208)
                return FALSE;
            length = 0;
            if (*text == EOS)
                return TRUE;
        }
        else
        {
            line[length++] = *text;
        }
    }
}

static inline bool32 TextContains(const u8 *text, const u8 *part)
{
    for (; *text != EOS; text++)
    {
        if (StringCompareN(text, part, StringLength(part)) == 0)
            return TRUE;
    }
    return FALSE;
}

static inline void SetBadges(u32 count)
{
    for (u32 i = 0; i < NUM_BADGES; i++)
    {
        if (i < count)
            FlagSet(FLAG_BADGE01_GET + i);
        else
            FlagClear(FLAG_BADGE01_GET + i);
    }
}

static inline bool32 EvolvesInto(enum Species species, enum Species target) // BaseForm is too slow for a loop
{
    const struct Evolution *evolutions = GetSpeciesEvolutions(species);

    if (species == target)
        return TRUE;
    for (u32 i = 0; evolutions != NULL && evolutions[i].method != EVOLUTIONS_END; i++)
    {
        if (EvolvesInto(evolutions[i].targetSpecies, target))
            return TRUE;
    }
    return FALSE;
}

// The game's own teams (bosses.c has the table).
extern const struct Trainer sGameTrainers[DIFFICULTY_COUNT][TRAINERS_COUNT];

#endif // GUARD_TEST_MONOTYPE_H
