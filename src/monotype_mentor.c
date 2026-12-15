#include "global.h"
#include "battle_main.h"
#include "event_data.h"
#include "monotype.h"
#include "overworld.h"
#include "region_map.h"
#include "pokemon.h"
#include "string_util.h"
#include "constants/event_objects.h"
#include "constants/flags.h"
#include "constants/items.h"
#include "constants/vars.h"

// The type mentor: a specialist of the player's type who waits in a Pokémon Center before each rival fight with
// advice and a gift. VAR_MONOTYPE_MENTOR counts the scenes already seen, so each plays once and in order.
// The dialogue is generated: dev_scripts/monotype_mentor_text.py writes src/data/monotype_mentor_text.h.

#define MENTOR_SCENES 6

#include "data/monotype_mentor_text.h"

struct Mentor
{
    const u8 *name;
    const u8 *const *scenes; // MENTOR_SCENES texts, each ending just before the gift
    u16 gfx;
    // Scene 1: the early STAB TM. 2: the type's held item. 3: the 75+ power STAB TM, a badge early.
    // 4 and 5: TMs that are super effective against the rival's type (test/monotype.c checks that). Ground is the
    // exception: none of its Pokémon learn a TM that beats Water, so it gets Rock Slide and Swords Dance.
    u16 gifts[MENTOR_SCENES - 1];
};

// The badges each scene needs: it plays in the Center before that rival fight, not earlier.
// Oldale, Rustboro, Slateport, Mauville (for Route 119), Lilycove, Ever Grande.
static const u8 sSceneBadges[MENTOR_SCENES] = {0, 1, 2, 5, 6, 8};

#define MENTOR(type, mentorGfx, ...) {.name = COMPOUND_STRING(MENTOR_NAME_##type), .scenes = sMentorScenes_##type, .gfx = mentorGfx, .gifts = {__VA_ARGS__}}
static const struct Mentor sMentors[NUMBER_OF_MON_TYPES] =
{
    [TYPE_NORMAL] = MENTOR(NORMAL, OBJ_EVENT_GFX_LASS,
        ITEM_TM_SWIFT, ITEM_SILK_SCARF, ITEM_TM_BODY_SLAM, ITEM_TM_ZEN_HEADBUTT, ITEM_TM_PLAY_ROUGH),
    [TYPE_FIGHTING] = MENTOR(FIGHTING, OBJ_EVENT_GFX_BLACK_BELT,
        ITEM_TM_LOW_SWEEP, ITEM_BLACK_BELT, ITEM_TM_DRAIN_PUNCH, ITEM_TM_POISON_JAB, ITEM_TM_IRON_HEAD),
    [TYPE_FLYING] = MENTOR(FLYING, OBJ_EVENT_GFX_MAN_3,
        ITEM_TM_AERIAL_ACE, ITEM_SHARP_BEAK, ITEM_TM_DUAL_WINGBEAT, ITEM_TM_DIG, ITEM_TM_EARTH_POWER),
    [TYPE_POISON] = MENTOR(POISON, OBJ_EVENT_GFX_NINJA_BOY,
        ITEM_TM_VENOSHOCK, ITEM_POISON_BARB, ITEM_TM_SLUDGE_BOMB, ITEM_TM_SHADOW_BALL, ITEM_TM_DARK_PULSE),
    [TYPE_GROUND] = MENTOR(GROUND, OBJ_EVENT_GFX_GENTLEMAN,
        ITEM_TM_MUD_SHOT, ITEM_SOFT_SAND, ITEM_TM_DIG, ITEM_TM_ROCK_SLIDE, ITEM_TM_SWORDS_DANCE),
    [TYPE_ROCK] = MENTOR(ROCK, OBJ_EVENT_GFX_HIKER,
        ITEM_TM_ROCK_TOMB, ITEM_HARD_STONE, ITEM_TM_ROCK_SLIDE, ITEM_TM_DIG, ITEM_TM_EARTH_POWER),
    [TYPE_BUG] = MENTOR(BUG, OBJ_EVENT_GFX_BUG_CATCHER,
        ITEM_TM_BUG_BITE, ITEM_SILVER_POWDER, ITEM_TM_SIGNAL_BEAM, ITEM_TM_ROCK_SLIDE, ITEM_TM_VOLT_SWITCH),
    [TYPE_GHOST] = MENTOR(GHOST, OBJ_EVENT_GFX_PSYCHIC_M,
        ITEM_TM_HEX, ITEM_SPELL_TAG, ITEM_TM_SHADOW_BALL, ITEM_TM_DAZZLING_GLEAM, ITEM_TM_BRICK_BREAK),
    [TYPE_STEEL] = MENTOR(STEEL, OBJ_EVENT_GFX_WOMAN_5,
        ITEM_TM_METAL_CLAW, ITEM_METAL_COAT, ITEM_TM_FLASH_CANNON, ITEM_TM_ROCK_SLIDE, ITEM_TM_DIG),
    [TYPE_FIRE] = MENTOR(FIRE, OBJ_EVENT_GFX_SCIENTIST_1,
        ITEM_TM_FLAME_CHARGE, ITEM_CHARCOAL, ITEM_TM_FLAMETHROWER, ITEM_TM_DIG, ITEM_TM_BRICK_BREAK),
    [TYPE_WATER] = MENTOR(WATER, OBJ_EVENT_GFX_SWIMMER_F,
        ITEM_TM_WATER_PULSE, ITEM_MYSTIC_WATER, ITEM_TM_SCALD, ITEM_TM_ICE_BEAM, ITEM_TM_SIGNAL_BEAM),
    [TYPE_GRASS] = MENTOR(GRASS, OBJ_EVENT_GFX_BEAUTY,
        ITEM_TM_MAGICAL_LEAF, ITEM_MIRACLE_SEED, ITEM_TM_ENERGY_BALL, ITEM_TM_AERIAL_ACE, ITEM_TM_ROCK_SLIDE),
    [TYPE_ELECTRIC] = MENTOR(ELECTRIC, OBJ_EVENT_GFX_SAILOR,
        ITEM_TM_SHOCK_WAVE, ITEM_MAGNET, ITEM_TM_THUNDERBOLT, ITEM_TM_ICE_FANG, ITEM_TM_SCALD),
    [TYPE_PSYCHIC] = MENTOR(PSYCHIC, OBJ_EVENT_GFX_HEX_MANIAC,
        ITEM_TM_PSYBEAM, ITEM_TWISTED_SPOON, ITEM_TM_PSYSHOCK, ITEM_TM_SHADOW_BALL, ITEM_TM_DARK_PULSE),
    [TYPE_ICE] = MENTOR(ICE, OBJ_EVENT_GFX_OLD_MAN,
        ITEM_TM_ICY_WIND, ITEM_NEVER_MELT_ICE, ITEM_TM_ICE_BEAM, ITEM_TM_DIG, ITEM_TM_BRICK_BREAK),
    [TYPE_DRAGON] = MENTOR(DRAGON, OBJ_EVENT_GFX_WOMAN_2,
        ITEM_TM_BREAKING_SWIPE, ITEM_DRAGON_FANG, ITEM_TM_DRAGON_CLAW, ITEM_TM_ROCK_SLIDE, ITEM_TM_IRON_HEAD),
    [TYPE_DARK] = MENTOR(DARK, OBJ_EVENT_GFX_EXPERT_F,
        ITEM_TM_SNARL, ITEM_BLACK_GLASSES, ITEM_TM_DARK_PULSE, ITEM_TM_AERIAL_ACE, ITEM_TM_PLAY_ROUGH),
    [TYPE_FAIRY] = MENTOR(FAIRY, OBJ_EVENT_GFX_GIRL_3,
        ITEM_TM_DRAINING_KISS, ITEM_FAIRY_FEATHER, ITEM_TM_DAZZLING_GLEAM, ITEM_TM_PSYCHIC, ITEM_TM_DIG),
};

// The scene the mentor has for the player in Center `site` right now, or MENTOR_SCENES if none.
static u32 GetMentorScene(u32 site)
{
    u32 type = VarGet(VAR_MONOTYPE), scene = VarGet(VAR_MONOTYPE_MENTOR), badges = 0;

    for (u32 i = 0; i < NUM_BADGES; i++)
        badges += FlagGet(FLAG_BADGE01_GET + i);
    if (type >= NUMBER_OF_MON_TYPES || sMentors[type].name == NULL || scene != site || scene >= MENTOR_SCENES
     || badges < sSceneBadges[scene])
        return MENTOR_SCENES;
    return scene;
}

// Special, on entering a Center (VAR_0x8004: which one): TRUE if the mentor is waiting there, with their sprite set.
bool8 SetUpMonotypeMentor(void)
{
    if (GetMentorScene(gSpecialVar_0x8004) == MENTOR_SCENES)
        return FALSE;
    VarSet(VAR_OBJ_GFX_ID_4, sMentors[VarGet(VAR_MONOTYPE)].gfx);
    return TRUE;
}

// Special, on talking to the mentor: the scene's text goes to gStringVar4 and its gift to VAR_0x8005
// (the send-off has none: the script gives Full Restores).
void BufferMonotypeMentorScene(void)
{
    u32 type = VarGet(VAR_MONOTYPE), scene = GetMentorScene(gSpecialVar_0x8004);
    const struct Mentor *mentor = &sMentors[type];

    StringCopy(gStringVar1, mentor->name);
    StringExpandPlaceholders(gStringVar4, mentor->scenes[scene]);
    gSpecialVar_0x8005 = scene < MENTOR_SCENES - 1 ? mentor->gifts[scene] : ITEM_NONE;
}

// For the tests: the mentor's gift in each scene.
u32 GetMonotypeMentorGift(u32 type, u32 scene)
{
    return sMentors[type].gifts[scene];
}

// Special, for the mentor's phone call about a trial (after badges 3, 5 and 7, or when one trial ends with the
// next already open): STR_VAR_1 the mentor, STR_VAR_2 the place, STR_VAR_3 the guardian. FALSE if no trial is open.
bool8 BufferMonotypeTrialCall(void)
{
    u32 map, species;

    if (!GetMonotypeOpenTrial(&map, &species))
        return FALSE;
    StringCopy(gStringVar1, sMentors[VarGet(VAR_MONOTYPE)].name);
    GetMapNameGeneric(gStringVar2, Overworld_GetMapHeaderByGroupAndId(map >> 8, map & 0xFF)->regionMapSectionId);
    StringCopy(gStringVar3, GetSpeciesName(species));
    return TRUE;
}

// For the tests: a scene's text, before {PLAYER} is filled in.
const u8 *GetMonotypeMentorSceneText(u32 type, u32 scene)
{
    return sMentors[type].scenes[scene];
}

// --- The quest log (QUESTS in the start menu; data/scripts/monotype_quests.inc lists the entries) ---
// Story goal, mentor, trials, then a few of Hoenn's side quests.
// shortcut: the side quests are a fixed handful picked from flags the game already has; a longer list wants a table
// with its own "seen" flags.
static const u8 *const sStoryGoals[NUM_BADGES + 1] =
{
    COMPOUND_STRING("Earn your first BADGE.\nROXANNE's GYM is in RUSTBORO CITY."),
    COMPOUND_STRING("Earn your second BADGE.\nBRAWLY's GYM is in DEWFORD TOWN."),
    COMPOUND_STRING("Earn your third BADGE.\nWATTSON's GYM is in MAUVILLE CITY."),
    COMPOUND_STRING("Earn your fourth BADGE.\nFLANNERY's GYM is in LAVARIDGE."),
    COMPOUND_STRING("Earn your fifth BADGE.\nYour father's GYM is in PETALBURG."),
    COMPOUND_STRING("Earn your sixth BADGE.\nWINONA's GYM is in FORTREE CITY."),
    COMPOUND_STRING("Earn your seventh BADGE.\nThe twins' GYM is in MOSSDEEP CITY."),
    COMPOUND_STRING("Earn your last BADGE.\nJUAN's GYM is in SOOTOPOLIS CITY."),
    COMPOUND_STRING("Cross VICTORY ROAD and challenge\nthe POKéMON LEAGUE."),
};

static const u8 *const sMentorTowns[MENTOR_SCENES] =
{
    COMPOUND_STRING("OLDALE TOWN"), COMPOUND_STRING("RUSTBORO CITY"), COMPOUND_STRING("SLATEPORT CITY"),
    COMPOUND_STRING("MAUVILLE CITY"), COMPOUND_STRING("LILYCOVE CITY"), COMPOUND_STRING("EVER GRANDE CITY"),
};

struct SideQuest
{
    const u8 *name;
    const u8 *open;
    const u8 *done;
    u16 shownFlag; // 0: shown from `badges` on
    u16 doneFlag;  // 0: the Trick House, which counts its puzzles
    u8 badges;
};

static const struct SideQuest sSideQuests[] =
{
    {COMPOUND_STRING("COZMO's METEORITE"),
     COMPOUND_STRING("You took the METEORITE from MT.\nCHIMNEY. PROF. COZMO in FALLARBOR\lTOWN would want to see it."),
     COMPOUND_STRING("PROF. COZMO has the METEORITE.\nHe gave you a TM in thanks."),
     FLAG_RECEIVED_METEORITE, FLAG_RECEIVED_TM_RETURN, 0},
    {COMPOUND_STRING("TRICK HOUSE"),
     COMPOUND_STRING("The TRICK MASTER on ROUTE 110 has\neight puzzles. Solved so far: {STR_VAR_2}."),
     COMPOUND_STRING("You solved all eight puzzles of\nthe TRICK HOUSE."),
     0, 0, 1},
    {COMPOUND_STRING("WINSTRATE family"),
     COMPOUND_STRING("The WINSTRATE family on ROUTE 111\nchallenges TRAINERS to four\lbattles in a row."),
     COMPOUND_STRING("You beat all four WINSTRATES and\nwon their MACHO BRACE."),
     0, FLAG_RECEIVED_MACHO_BRACE, 3},
    {COMPOUND_STRING("STERN's SCANNER"),
     COMPOUND_STRING("CAPT. STERN in SLATEPORT wants the\nSCANNER lost on the ABANDONED\lSHIP on ROUTE 108."),
     COMPOUND_STRING("CAPT. STERN has the SCANNER back."),
     0, FLAG_EXCHANGED_SCANNER, 5},
};

#define QUEST_STORY  0
#define QUEST_MENTOR 1
#define QUEST_TRIALS 2
#define QUEST_SIDE   3

enum { QUEST_HIDDEN, QUEST_OPEN, QUEST_DONE };

u32 GetMonotypeQuestCount(void)
{
    return QUEST_SIDE + ARRAY_COUNT(sSideQuests);
}

// The entry's name goes to gStringVar1 and what to do next to gStringVar4.
u32 BufferMonotypeQuestEntry(u32 quest)
{
    u32 type = VarGet(VAR_MONOTYPE), badges = 0, state = QUEST_OPEN;
    u32 scene = VarGet(VAR_MONOTYPE_MENTOR), trials = VarGet(VAR_MONOTYPE_TRIALS), map, species;
    const struct SideQuest *side;
    const u8 *text;

    for (u32 i = 0; i < NUM_BADGES; i++)
        badges += FlagGet(FLAG_BADGE01_GET + i);
    switch (quest)
    {
    case QUEST_STORY:
        StringCopy(gStringVar1, COMPOUND_STRING("Next step"));
        text = sStoryGoals[badges];
        if (FlagGet(FLAG_SYS_GAME_CLEAR))
        {
            state = QUEST_DONE;
            text = COMPOUND_STRING("You are the CHAMPION!\nHoenn is yours to explore.");
        }
        break;
    case QUEST_MENTOR:
        if (type >= NUMBER_OF_MON_TYPES || sMentors[type].name == NULL)
            return QUEST_HIDDEN;
        StringCopy(gStringVar1, sMentors[type].name);
        if (scene >= MENTOR_SCENES)
        {
            state = QUEST_DONE;
            text = COMPOUND_STRING("{STR_VAR_1} has taught you\neverything. The rest is up to you.");
        }
        else if (badges >= sSceneBadges[scene])
        {
            StringCopy(gStringVar2, sMentorTowns[scene]);
            text = COMPOUND_STRING("{STR_VAR_1} is waiting for you.\nPOKéMON CENTER, {STR_VAR_2}.");
        }
        else
        {
            ConvertIntToDecimalStringN(gStringVar2, sSceneBadges[scene], STR_CONV_MODE_LEFT_ALIGN, 1);
            text = COMPOUND_STRING("{STR_VAR_1} will look for you\nagain after BADGE number {STR_VAR_2}.");
        }
        break;
    case QUEST_TRIALS:
        if (type >= NUMBER_OF_MON_TYPES || sMentors[type].name == NULL)
            return QUEST_HIDDEN;
        StringCopy(gStringVar1, COMPOUND_STRING("Trials"));
        if (trials >= 3)
        {
            state = QUEST_DONE;
            text = COMPOUND_STRING("You passed all three trials.\nThe SKY PILLAR will answer you.");
        }
        else if (GetMonotypeOpenTrial(&map, &species))
        {
            ConvertIntToDecimalStringN(gStringVar2, trials + 1, STR_CONV_MODE_LEFT_ALIGN, 1);
            StringCopy(gStringVar3, GetSpeciesName(species));
            StringExpandPlaceholders(gStringVar4, COMPOUND_STRING("Trial {STR_VAR_2}: a guardian {STR_VAR_3}\nhas appeared at "));
            GetMapNameGeneric(gStringVar2, Overworld_GetMapHeaderByGroupAndId(map >> 8, map & 0xFF)->regionMapSectionId);
            StringAppend(gStringVar4, gStringVar2);
            StringAppend(gStringVar4, COMPOUND_STRING(".\pBeat it or catch it, and bring\nback what it guards."));
            return state;
        }
        else
        {
            ConvertIntToDecimalStringN(gStringVar2, GetMonotypeTrialBadges(trials), STR_CONV_MODE_LEFT_ALIGN, 1);
            text = COMPOUND_STRING("Your next trial opens after\nBADGE number {STR_VAR_2}.");
        }
        break;
    default:
        if (quest >= GetMonotypeQuestCount())
            return QUEST_HIDDEN;
        side = &sSideQuests[quest - QUEST_SIDE];
        if (side->shownFlag ? !FlagGet(side->shownFlag) : badges < side->badges)
            return QUEST_HIDDEN;
        StringCopy(gStringVar1, side->name);
        ConvertIntToDecimalStringN(gStringVar2, VarGet(VAR_TRICK_HOUSE_LEVEL), STR_CONV_MODE_LEFT_ALIGN, 1);
        if (side->doneFlag ? FlagGet(side->doneFlag) : VarGet(VAR_TRICK_HOUSE_LEVEL) >= 8)
            state = QUEST_DONE;
        text = state == QUEST_DONE ? side->done : side->open;
        break;
    }
    StringExpandPlaceholders(gStringVar4, text);
    return state;
}

// Special, VAR_0x8004: the entry. Finished entries say so in the list.
u16 BufferMonotypeQuest(void)
{
    u32 state = BufferMonotypeQuestEntry(gSpecialVar_0x8004);

    if (state == QUEST_DONE)
        StringAppend(gStringVar1, COMPOUND_STRING(" - done"));
    return state;
}
