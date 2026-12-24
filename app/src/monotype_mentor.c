#include "global.h"
#include "battle_main.h"
#include "event_data.h"
#include "monotype.h"
#include "overworld.h"
#include "region_map.h"
#include "pokemon.h"
#include "party_menu.h"
#include "pokedex.h"
#include "item.h"
#include "constants/weather.h"
#include "constants/opponents.h"
#include "move.h"
#include "string_util.h"
#include "constants/event_objects.h"
#include "constants/flags.h"
#include "constants/items.h"
#include "constants/vars.h"
#include "constants/monotype_quests.h"
#include "constants/characters.h"
#include "script.h"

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

// Special: the mentor's sprite for a scene outside the Centers (Sootopolis, the epilogue).
void SetMonotypeMentorGfx(void)
{
    u32 type = VarGet(VAR_MONOTYPE);

    VarSet(VAR_OBJ_GFX_ID_4, type < NUMBER_OF_MON_TYPES && sMentors[type].name != NULL ? sMentors[type].gfx : OBJ_EVENT_GFX_EXPERT_M);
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

// The mentor's TM before a Gym (user, Dec 18): the first talk in the Gym city's Center, while that Gym is the
// next one. The table is generated by dev_scripts/monotype_gym_tms.py (one rule for every type).
#define MONOTYPE_TM_CHOICES 5
#include "data/monotype_gym_tms.h"

static const u8 sGymTypes[NUM_BADGES] = {TYPE_ROCK, TYPE_FIGHTING, TYPE_ELECTRIC, TYPE_FIRE, TYPE_NORMAL, TYPE_FLYING, TYPE_PSYCHIC, TYPE_WATER};
static const u8 *const sGymLeaders[NUM_BADGES] =
{
    COMPOUND_STRING("ROXANNE"), COMPOUND_STRING("BRAWLY"), COMPOUND_STRING("WATTSON"), COMPOUND_STRING("FLANNERY"),
    COMPOUND_STRING("NORMAN"), COMPOUND_STRING("WINONA"), COMPOUND_STRING("TATE AND LIZA"), COMPOUND_STRING("JUAN"),
};

// The first of the TMs that someone in the party can still learn and that the player doesn't own; then the first
// that isn't owned (agents, Dec 18: a team that could not learn the one TM had no use for the gift; Dec 24: nor had
// a player who had bought it).
static u32 GetTeachableTm(const u16 *tms)
{
    u32 spare = ITEM_NONE;

    for (u32 i = 0; i < MONOTYPE_TM_CHOICES; i++)
    {
        enum Move move = GetItemTMHMMoveId(tms[i]);

        if (CheckBagHasItem(tms[i], 1))
            continue;
        if (spare == ITEM_NONE)
            spare = tms[i];
        for (u32 j = 0; j < PARTY_SIZE; j++)
        {
            u32 species = GetMonData(&gParties[B_TRAINER_PLAYER][j], MON_DATA_SPECIES_OR_EGG);

            if (species != SPECIES_NONE && species != SPECIES_EGG && CanLearnTeachableMove(species, move) && !MonKnowsMove(&gParties[B_TRAINER_PLAYER][j], move))
                return tms[i];
        }
    }
    return spare != ITEM_NONE ? spare : tms[0];
}

u32 GetMonotypeGymTm(u32 type, u32 gym)
{
    return GetTeachableTm(sGymTms[type][gym]);
}

// Special (VAR_0x8004: the Gym, 0 to 7): TRUE if the mentor waits in this city's Center with the TM, sprite set.
bool8 SetUpMonotypeGymTip(void)
{
    u32 type = VarGet(VAR_MONOTYPE), gym = gSpecialVar_0x8004, badges = 0;

    for (u32 i = 0; i < NUM_BADGES; i++)
        badges += FlagGet(FLAG_BADGE01_GET + i);
    if (type >= NUMBER_OF_MON_TYPES || sMentors[type].name == NULL || gym >= NUM_BADGES || badges < gym
     || FlagGet(FLAG_BADGE01_GET + gym) || (VarGet(VAR_MONOTYPE_GYM_TIPS) & (1 << gym)))
        return FALSE;
    VarSet(VAR_OBJ_GFX_ID_4, sMentors[type].gfx);
    return TRUE;
}

// Special: STR_VAR_1 the mentor, STR_VAR_2 the Leader, STR_VAR_3 the Gym's type in capitals, VAR_0x8005 the TM,
// VAR_0x8006 its move.
void BufferMonotypeGymTip(void)
{
    u32 type = VarGet(VAR_MONOTYPE), gym = gSpecialVar_0x8004;

    StringCopy(gStringVar1, sMentors[type].name);
    StringCopy(gStringVar2, sGymLeaders[gym]);
    StringCopy(gStringVar3, gTypesInfo[sGymTypes[gym]].name);
    for (u8 *c = gStringVar3; *c != EOS; c++)
    {
        if (*c >= CHAR_a && *c <= CHAR_z)
            *c -= CHAR_a - CHAR_A;
    }
    gSpecialVar_0x8005 = GetMonotypeGymTm(type, gym);
    gSpecialVar_0x8006 = GetItemTMHMMoveId(gSpecialVar_0x8005); // for the goodbye, which names the move
    // whether it beats the Gym's type: for some types no such TM exists
    gSpecialVar_0x8007 = GetTypeModifier(GetMoveType(gSpecialVar_0x8006), sGymTypes[gym]) > UQ_4_12(1.0);
}

// Special: Steven's thanks for the letter, VAR_0x8005: a TM of the player's own type, picked like the Gym TMs
// (user, Dec 24: Smart Strike was of no use to most types). VAR_0x8006 its move.
void BufferMonotypeStevenTm(void)
{
    u32 type = VarGet(VAR_MONOTYPE);

    gSpecialVar_0x8005 = type < NUMBER_OF_MON_TYPES && sStevenTms[type][0] != ITEM_NONE ? GetTeachableTm(sStevenTms[type]) : ITEM_TM_SMART_STRIKE;
    gSpecialVar_0x8006 = GetItemTMHMMoveId(gSpecialVar_0x8005);
}

// Special: the TM for this Gym is handed over.
void SetMonotypeGymTipGiven(void)
{
    VarSet(VAR_MONOTYPE_GYM_TIPS, VarGet(VAR_MONOTYPE_GYM_TIPS) | (1 << gSpecialVar_0x8004));
}

// For the tests: the mentor's gift in each scene.
u32 GetMonotypeMentorGift(u32 type, u32 scene)
{
    return sMentors[type].gifts[scene];
}

// A place's name, and the Route it is on if the region map doesn't show the place itself: "MT. PYRE (on ROUTE 122)"
// (user, Dec 24: a new player looks for Mt. Pyre on the map and finds none). `line` goes between the two.
static void CopyPlaceName(u8 *dest, u32 map, const u8 *line)
{
    static const mapsec_u16_t sRoutes[][2] =
    {
        {MAPSEC_PETALBURG_WOODS, MAPSEC_ROUTE_104}, {MAPSEC_GRANITE_CAVE, MAPSEC_ROUTE_106},
        {MAPSEC_ABANDONED_SHIP, MAPSEC_ROUTE_108}, {MAPSEC_NEW_MAUVILLE, MAPSEC_ROUTE_110},
        {MAPSEC_FIERY_PATH, MAPSEC_ROUTE_112}, {MAPSEC_MAGMA_HIDEOUT, MAPSEC_ROUTE_112},
        {MAPSEC_METEOR_FALLS, MAPSEC_ROUTE_114}, {MAPSEC_RUSTURF_TUNNEL, MAPSEC_ROUTE_116},
        {MAPSEC_SCORCHED_SLAB, MAPSEC_ROUTE_120}, {MAPSEC_MT_PYRE, MAPSEC_ROUTE_122},
        {MAPSEC_SHOAL_CAVE, MAPSEC_ROUTE_125}, {MAPSEC_SEAFLOOR_CAVERN, MAPSEC_ROUTE_128},
    };
    u32 section = Overworld_GetMapHeaderByGroupAndId(map >> 8, map & 0xFF)->regionMapSectionId;

    dest = GetMapNameGeneric(dest, section);
    for (u32 i = 0; i < ARRAY_COUNT(sRoutes); i++)
    {
        if (sRoutes[i][0] == section)
        {
            dest = StringCopy(dest, line);
            dest = StringCopy(dest, COMPOUND_STRING("(on "));
            dest = GetMapNameGeneric(dest, sRoutes[i][1]);
            StringCopy(dest, COMPOUND_STRING(")"));
            return;
        }
    }
}

// Where on a long road or in a town the guardian stands, for the quest log (user, Dec 24: on ROUTE 119 players
// searched among wild ones of its kind). NULL for caves and the like: there it waits near the way in.
static const u8 *GetTrialSpot(u32 map)
{
    switch (map)
    {
    case MAP_ROUTE110:
        return COMPOUND_STRING("It stands by the CYCLING ROAD's north\ngate, just below MAUVILLE CITY.");
    case MAP_ROUTE111:
        return COMPOUND_STRING("It stands at the south-east end of\nthe desert. Take the GO-GOGGLES.");
    case MAP_ROUTE117:
        return COMPOUND_STRING("It stands on the open road, about\nhalfway along.");
    case MAP_ROUTE119:
        return COMPOUND_STRING("It stands beside the lone house near\nthe ROUTE's south end.");
    case MAP_ROUTE120:
        return COMPOUND_STRING("It stands halfway down the ROUTE, on\nits west side, by a stone tomb.");
    case MAP_MT_CHIMNEY:
        return COMPOUND_STRING("It stands near the CABLE CAR's\nstation.");
    case MAP_MOSSDEEP_CITY:
        return COMPOUND_STRING("It stands on the way from the POKéMON\nCENTER to the SPACE CENTER.");
    case MAP_PACIFIDLOG_TOWN:
        return COMPOUND_STRING("It stands in front of the POKéMON\nCENTER.");
    default:
        return NULL;
    }
}

static void AppendTrialSpot(u32 map)
{
    const u8 *spot = GetTrialSpot(map);

    if (spot == NULL)
        return;
    StringAppend(gStringVar4, COMPOUND_STRING("\p"));
    StringAppend(gStringVar4, spot);
}

// The quest log's next step inside the POKéMON LEAGUE (user, Dec 24: it still said "cross VICTORY ROAD" there).
static bool32 BufferLeagueStep(void)
{
    static const u8 *const sNext[] =
    {
        COMPOUND_STRING("SIDNEY and his DARK types"), COMPOUND_STRING("PHOEBE and her GHOST types"),
        COMPOUND_STRING("GLACIA and her ICE types"), COMPOUND_STRING("DRAKE and his DRAGON types"),
        COMPOUND_STRING("WALLACE, the CHAMPION"),
    };
    u32 beaten = 0;

    switch ((gSaveBlock1Ptr->location.mapGroup << 8) | gSaveBlock1Ptr->location.mapNum)
    {
    case MAP_EVER_GRANDE_CITY_POKEMON_LEAGUE_1F:
        StringCopy(gStringVar4, COMPOUND_STRING("The ELITE FOUR wait behind the door in\nthis hall. Beyond it there is no\lshop: stock up on REVIVES first."));
        return TRUE;
    case MAP_EVER_GRANDE_CITY_SIDNEYS_ROOM:
    case MAP_EVER_GRANDE_CITY_PHOEBES_ROOM:
    case MAP_EVER_GRANDE_CITY_GLACIAS_ROOM:
    case MAP_EVER_GRANDE_CITY_DRAKES_ROOM:
    case MAP_EVER_GRANDE_CITY_CHAMPIONS_ROOM:
    case MAP_EVER_GRANDE_CITY_HALL1:
    case MAP_EVER_GRANDE_CITY_HALL2:
    case MAP_EVER_GRANDE_CITY_HALL3:
    case MAP_EVER_GRANDE_CITY_HALL4:
    case MAP_EVER_GRANDE_CITY_HALL5:
        break;
    default:
        return FALSE;
    }
    while (beaten < 4 && FlagGet(FLAG_DEFEATED_ELITE_4_SIDNEY + beaten))
        beaten++;
    ConvertIntToDecimalStringN(gStringVar2, beaten, STR_CONV_MODE_LEFT_ALIGN, 1);
    StringCopy(gStringVar3, sNext[beaten]);
    StringExpandPlaceholders(gStringVar4, COMPOUND_STRING("Next: {STR_VAR_3}.\nELITE FOUR beaten: {STR_VAR_2} of 4.\pYour team is healed after each win. If\nyou lose, you start again at SIDNEY."));
    return TRUE;
}

// Special, for the mentor's phone call about a trial (after badges 3, 5 and 7, or when one trial ends with the
// next already open): STR_VAR_1 the mentor, STR_VAR_2 the place, STR_VAR_3 the guardian. FALSE if no trial is open.
bool8 BufferMonotypeTrialCall(void)
{
    u32 map, species;

    if (!GetMonotypeOpenTrial(&map, &species))
        return FALSE;
    StringCopy(gStringVar1, sMentors[VarGet(VAR_MONOTYPE)].name);
    CopyPlaceName(gStringVar2, map, COMPOUND_STRING(" "));
    StringCopy(gStringVar3, GetSpeciesName(species));
    return TRUE;
}

// Special, for WALLACE and the quest log while trials are open: STR_VAR_2 how many are passed, STR_VAR_3 the next
// one's guardian and place. FALSE once all are passed.
bool8 BufferMonotypeTrialsLeft(void)
{
    u32 map, species;
    u32 trials = VarGet(VAR_MONOTYPE_TRIALS);

    if (!GetMonotypeOpenTrial(&map, &species))
        return FALSE;
    ConvertIntToDecimalStringN(gStringVar2, trials, STR_CONV_MODE_LEFT_ALIGN, 1);
    u8 *end = StringCopy(gStringVar3, GetSpeciesName(species));
    end = StringCopy(end, COMPOUND_STRING(", waiting at\l"));
    CopyPlaceName(end, map, COMPOUND_STRING(" "));
    end = gStringVar3 + StringLength(gStringVar3);
    StringCopy(end, COMPOUND_STRING("."));
    return TRUE;
}

// For the tests: a scene's text, before {PLAYER} is filled in.
const u8 *GetMonotypeMentorSceneText(u32 type, u32 scene)
{
    return sMentors[type].scenes[scene];
}

// --- The quest log (QUESTS in the start menu; data/scripts/monotype_quests.inc lists the entries) ---
// Story goal, mentor and trials are always there. A side quest is added when its NPC asks (`startquest` in their
// script sets its start flag and says so), and is done when the game's own flag for the reward is set.
// Titles are written like item names; the texts follow the dialogue's style (names in capitals).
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
    COMPOUND_STRING("Cross VICTORY ROAD in EVER GRANDE\nCITY and challenge the POKéMON\lLEAGUE. Its hall has a shop: stock\lup on REVIVES before you go in."),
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
    const u8 *halfway; // shown instead of `open` once the reward can be collected (SideQuestReady)
    const u8 *done;
    u16 startFlag;
    u16 halfwayFlag; // 0: none, or SideQuestReady knows
    u16 doneFlag; // 0: the Trick House, which counts its puzzles
};

// In the order of constants/monotype_quests.h, which is about the order they are met.
static const struct SideQuest sSideQuests[] =
{
    [QUEST_RUSTURF_TUNNEL - QUEST_SIDE] =
    {COMPOUND_STRING("Rusturf Tunnel"),
     COMPOUND_STRING("A rock splits RUSTURF TUNNEL (on\nROUTE 116), with WANDA on one side\land her boyfriend on the other.\lROCK SMASH would do it."),
     NULL,
     COMPOUND_STRING("RUSTURF TUNNEL is open, and WANDA\nand her boyfriend are together."),
     FLAG_QUEST_RUSTURF_TUNNEL, 0, FLAG_RUSTURF_TUNNEL_OPENED},
    [QUEST_LOST_GLASSES - QUEST_SIDE] =
    {COMPOUND_STRING("Lost Glasses"),
     COMPOUND_STRING("A man on ROUTE 116 dropped his\nglasses near the tunnel. Search\lthe ground around him."),
     NULL,
     COMPOUND_STRING("You found a pair of BLACK GLASSES\non ROUTE 116. They were not his,\lso they are yours now."),
     FLAG_QUEST_LOST_GLASSES, 0, FLAG_HIDDEN_ITEM_ROUTE_116_BLACK_GLASSES},
    [QUEST_SEASHORE_HOUSE - QUEST_SIDE] =
    {COMPOUND_STRING("Seashore House"),
     COMPOUND_STRING("The owner of the SEASHORE HOUSE on\nROUTE 109 wants to see hot matches.\lBeat the three TRAINERS inside."),
     COMPOUND_STRING("You beat everyone in the SEASHORE\nHOUSE. Visit its owner on ROUTE 109\lfor your reward."),
     COMPOUND_STRING("The SEASHORE HOUSE's owner paid you\nin SODA POP."),
     FLAG_QUEST_SEASHORE_HOUSE, FLAG_DEFEATED_SEASHORE_HOUSE, FLAG_RECEIVED_6_SODA_POP},
    [QUEST_TRICK_HOUSE - QUEST_SIDE] =
    {COMPOUND_STRING("Trick House"),
     COMPOUND_STRING("The TRICK MASTER on ROUTE 110 has\neight puzzles. Solved so far: {STR_VAR_2}.\lHe builds a new one as you earn BADGES."),
     NULL,
     COMPOUND_STRING("You solved all eight puzzles of\nthe TRICK HOUSE."),
     FLAG_QUEST_TRICK_HOUSE, 0, 0},
    [QUEST_HARBOR_MAIL - QUEST_SIDE] =
    {COMPOUND_STRING("Harbor Mail"),
     COMPOUND_STRING("A woman in MAUVILLE CITY will swap\nher COIN CASE for HARBOR MAIL. The\lSLATEPORT POKé MART sells it."),
     NULL,
     COMPOUND_STRING("You swapped HARBOR MAIL for a COIN\nCASE in MAUVILLE CITY."),
     FLAG_QUEST_HARBOR_MAIL, 0, FLAG_RECEIVED_COIN_CASE},
    [QUEST_METEORITE - QUEST_SIDE] =
    {COMPOUND_STRING("Cozmo's Meteorite"),
     COMPOUND_STRING("TEAM MAGMA took PROF. COZMO's\nMETEORITE to MT. CHIMNEY. Beat them\lthere, then take it out of the\lmachine at the top."),
     COMPOUND_STRING("You have the METEORITE. Visit\nPROF. COZMO in FALLARBOR TOWN for\lyour reward."),
     COMPOUND_STRING("PROF. COZMO has his METEORITE back.\nHe gave you a TM in thanks."),
     FLAG_MET_ARCHIE_METEOR_FALLS, FLAG_RECEIVED_METEORITE, FLAG_RECEIVED_TM_RETURN},
    [QUEST_NEW_MAUVILLE - QUEST_SIDE] =
    {COMPOUND_STRING("Wattson's Favor"),
     COMPOUND_STRING("WATTSON gave you the BASEMENT KEY.\nNEW MAUVILLE is under the city, by\lsea from ROUTE 110. Shut down its\lgenerator, then tell him."),
     COMPOUND_STRING("NEW MAUVILLE's generator is off.\nVisit WATTSON in MAUVILLE CITY for\lyour reward."),
     COMPOUND_STRING("NEW MAUVILLE's generator is off.\nWATTSON gave you a TM in thanks."),
     FLAG_GOT_BASEMENT_KEY_FROM_WATTSON, 0, FLAG_GOT_TM_THUNDERBOLT_FROM_WATTSON},
    [QUEST_WINGULL_LETTER - QUEST_SIDE] =
    {COMPOUND_STRING("Wingull's Letter"),
     COMPOUND_STRING("A boy in FORTREE CITY sent his\nWINGULL to MOSSDEEP CITY with a\lletter. Look for it there."),
     COMPOUND_STRING("WINGULL has flown home. Visit the\nboy in FORTREE CITY for your reward."),
     COMPOUND_STRING("WINGULL delivered the letter. The\nboy gave you a MENTAL HERB."),
     FLAG_WINGULL_SENT_ON_ERRAND, FLAG_WINGULL_DELIVERED_MAIL, FLAG_RECEIVED_MENTAL_HERB},
    [QUEST_SCANNER - QUEST_SIDE] =
    {COMPOUND_STRING("Stern's Scanner"),
     NULL, // finding it starts the quest, and Stern pays for it at once
     COMPOUND_STRING("You found a SCANNER on the\nABANDONED SHIP. Visit CAPT. STERN in\lSLATEPORT's HARBOR for your reward."),
     COMPOUND_STRING("CAPT. STERN has the SCANNER back."),
     FLAG_ITEM_ABANDONED_SHIP_HIDDEN_FLOOR_ROOM_2_SCANNER, 0, FLAG_EXCHANGED_SCANNER},
    [QUEST_SHELL_BELL - QUEST_SIDE] =
    {COMPOUND_STRING("Shell Bell"),
     COMPOUND_STRING("An old man in SHOAL CAVE (on ROUTE\n125) makes a SHELL BELL from four\lSHOAL SALT and four SHOAL SHELLS.\lThe tide decides which you can\lreach."),
     COMPOUND_STRING("You have four SHOAL SALT and four\nSHOAL SHELLS. Visit the old man in\lSHOAL CAVE (on ROUTE 125) for your\lSHELL BELL."),
     COMPOUND_STRING("The old man in SHOAL CAVE made you\na SHELL BELL."),
     FLAG_QUEST_SHELL_BELL, 0, FLAG_QUEST_SHELL_BELL_DONE},
    [QUEST_WINSTRATES - QUEST_SIDE] =
    {COMPOUND_STRING("Winstrate Family"),
     COMPOUND_STRING("The WINSTRATES on ROUTE 111 fight\nfour battles in a row. Beat them\lall, then visit their house."),
     COMPOUND_STRING("You beat all four WINSTRATES. Visit\ntheir house on ROUTE 111 for your\lreward."),
     COMPOUND_STRING("You beat all four WINSTRATES and\nwere given their MACHO BRACE."),
     FLAG_QUEST_WINSTRATES, 0, FLAG_RECEIVED_MACHO_BRACE},
    // Type quests: new people in four Centers who want to see something of the player's type.
    [QUEST_KINDS - QUEST_SIDE] =
    {COMPOUND_STRING("Three of a Kind"),
     COMPOUND_STRING("A fan in RUSTBORO's POKéMON CENTER\nwants to see three different\lPOKéMON of your type in your party."),
     COMPOUND_STRING("You have three different POKéMON.\nVisit the fan in RUSTBORO's POKéMON\lCENTER for your reward."),
     COMPOUND_STRING("You showed the fan in RUSTBORO\nthree different POKéMON of your type."),
     FLAG_QUEST_KINDS, 0, FLAG_QUEST_KINDS_DONE},
    [QUEST_MOVE - QUEST_SIDE] =
    {COMPOUND_STRING("Another Move"),
     COMPOUND_STRING("A man in MAUVILLE's POKéMON CENTER\nwants to see one of your POKéMON\lwith an attack of another type\lthan yours."),
     COMPOUND_STRING("One of your POKéMON knows an attack\nof another type. Visit the man in\lMAUVILLE's POKéMON CENTER for your\lreward."),
     COMPOUND_STRING("You showed the man in MAUVILLE an\nattack of another type."),
     FLAG_QUEST_MOVE, 0, FLAG_QUEST_MOVE_DONE},
    [QUEST_LEVEL - QUEST_SIDE] =
    {COMPOUND_STRING("Strong Partner"),
     COMPOUND_STRING("An old TRAINER in LILYCOVE's POKéMON\nCENTER wants to see one of your\lPOKéMON at Lv. 40 or higher."),
     COMPOUND_STRING("One of your POKéMON is at Lv. 40.\nVisit the old TRAINER in LILYCOVE's\lPOKéMON CENTER for your reward."),
     COMPOUND_STRING("You showed the old TRAINER in\nLILYCOVE a POKéMON at Lv. 40."),
     FLAG_QUEST_LEVEL, 0, FLAG_QUEST_LEVEL_DONE},
    [QUEST_SIX - QUEST_SIDE] =
    {COMPOUND_STRING("Full House"),
     COMPOUND_STRING("A fan in MOSSDEEP's POKéMON CENTER\nwants to see six different POKéMON\lof your type in your party."),
     COMPOUND_STRING("You have six different POKéMON.\nVisit the fan in MOSSDEEP's POKéMON\lCENTER for your reward."),
     COMPOUND_STRING("You showed the fan in MOSSDEEP six\ndifferent POKéMON of your type."),
     FLAG_QUEST_SIX, 0, FLAG_QUEST_SIX_DONE},
};

const u8 *GetMonotypeMentorName(u32 type)
{
    return sMentors[type].name;
}

enum { QUEST_HIDDEN, QUEST_OPEN, QUEST_DONE, QUEST_READY }; // ready: a reward is waiting

// Pokédex rewards: Prof. Birch gives the next one for every 25 kinds caught.
#define DEX_REWARD_STEP 25
static const struct { u16 item; u8 count; } sDexRewards[] =
{
    {ITEM_RARE_CANDY, 1}, {ITEM_ADAMANT_MINT, 1}, {ITEM_RARE_CANDY, 2}, {ITEM_ABILITY_PATCH, 1},   // 25, 50, 75, 100
    {ITEM_MODEST_MINT, 1}, {ITEM_RARE_CANDY, 2}, {ITEM_JOLLY_MINT, 1}, {ITEM_ABILITY_PATCH, 1},    // 125 to 200
    {ITEM_TIMID_MINT, 1}, {ITEM_RARE_CANDY, 3}, {ITEM_PP_MAX, 1}, {ITEM_SHINY_CHARM, 1},           // 225 to 300
};

static bool32 TypeQuestShown(u32 quest);

// TRUE once the quest's person has a reward waiting.
static bool32 SideQuestReady(u32 quest)
{
    switch (quest)
    {
    case QUEST_SCANNER:
        return TRUE;
    case QUEST_NEW_MAUVILLE:
        return VarGet(VAR_NEW_MAUVILLE_STATE) == 2;
    case QUEST_SHELL_BELL:
        return CheckBagHasItem(ITEM_SHOAL_SALT, 4) && CheckBagHasItem(ITEM_SHOAL_SHELL, 4);
    case QUEST_WINSTRATES:
        return FlagGet(TRAINER_FLAGS_START + TRAINER_VICKY); // the last of the four
    case QUEST_KINDS:
    case QUEST_MOVE:
    case QUEST_LEVEL:
    case QUEST_SIX:
        return TypeQuestShown(quest);
    default:
        return sSideQuests[quest - QUEST_SIDE].halfwayFlag != 0 && FlagGet(sSideQuests[quest - QUEST_SIDE].halfwayFlag);
    }
}

// Special: TRUE if Prof. Birch owes a Pokédex reward, with the item in VAR_0x8008, how many in VAR_0x8009
// and the number of kinds it is for in STR_VAR_1.
bool8 BufferMonotypeDexReward(void)
{
    u32 given = VarGet(VAR_MONOTYPE_DEX_REWARDS);

    if (given >= ARRAY_COUNT(sDexRewards) || GetNationalPokedexCount(FLAG_GET_CAUGHT) < (given + 1) * DEX_REWARD_STEP)
        return FALSE;
    gSpecialVar_0x8008 = sDexRewards[given].item;
    gSpecialVar_0x8009 = sDexRewards[given].count;
    ConvertIntToDecimalStringN(gStringVar1, (given + 1) * DEX_REWARD_STEP, STR_CONV_MODE_LEFT_ALIGN, 3);
    return TRUE;
}

// For the tests: a side quest's start (0), halfway (1) and done (2) flags.
u32 GetMonotypeQuestFlag(u32 quest, u32 which)
{
    const struct SideQuest *side = &sSideQuests[quest - QUEST_SIDE];
    return which == 0 ? side->startFlag : which == 1 ? side->halfwayFlag : side->doneFlag;
}

// "LT. SURGE" -> "Lt. Surge", for the list.
static void TitleCase(u8 *text)
{
    bool32 first = TRUE;

    for (; *text != EOS; text++)
    {
        if (!first && *text >= CHAR_A && *text <= CHAR_Z)
            *text += CHAR_a - CHAR_A;
        first = *text == CHAR_SPACE;
    }
}

// The entry's title goes to gStringVar1 and what to do next to gStringVar4.
u32 BufferMonotypeQuestEntry(u32 quest)
{
    u32 type = VarGet(VAR_MONOTYPE), badges = 0, state = QUEST_OPEN;
    u32 scene = VarGet(VAR_MONOTYPE_MENTOR), trials = VarGet(VAR_MONOTYPE_TRIALS), map, species;
    const struct SideQuest *side;
    const u8 *text;
    u8 *end;

    for (u32 i = 0; i < NUM_BADGES; i++)
        badges += FlagGet(FLAG_BADGE01_GET + i);
    switch (quest)
    {
    case QUEST_STORY:
        StringCopy(gStringVar1, COMPOUND_STRING("Next Step"));
        // The first Badge missing, not the count: a player can beat WATTSON before BRAWLY.
        for (badges = 0; badges < NUM_BADGES && FlagGet(FLAG_BADGE01_GET + badges); badges++)
            ;
        text = sStoryGoals[badges];
        // The story steps a Badge goal hides (the playthroughs lost hours at both).
        if (!FlagGet(FLAG_SYS_POKEDEX_GET))
            text = COMPOUND_STRING("Meet PROF. BIRCH's child on ROUTE 103,\nnorth of OLDALE TOWN, then go back\lto the LAB in LITTLEROOT TOWN.");
        else if (badges == 0 && VarGet(VAR_PETALBURG_CITY_STATE) == 0)
            // a boy walks you back from the west exit until you have been in (all seven runs of Dec 23 were lost here)
            text = COMPOUND_STRING("Your father runs PETALBURG's GYM,\nwest of OLDALE TOWN. Go in and see\lhim before you leave for ROUTE 104.");
        else if (badges == 1 && FlagGet(FLAG_DEVON_GOODS_STOLEN) && !FlagGet(FLAG_RECOVERED_DEVON_GOODS))
            // MR. BRINEY sails only after this (user, Dec 17: a run waited at his boat for half an hour)
            text = COMPOUND_STRING("TEAM AQUA stole DEVON's GOODS.\nChase the thief east along ROUTE 116.");
        else if (badges == 1 && FlagGet(FLAG_RECOVERED_DEVON_GOODS) && !FlagGet(FLAG_RECEIVED_POKENAV))
            text = COMPOUND_STRING("Take DEVON's GOODS to RUSTBORO CITY.\nMR. STONE of DEVON CORP. knows a\lsailor who goes to DEWFORD TOWN.");
        // Hints, not a walkthrough (user, Dec 17): agent runs lost hours at Slateport and on the way to Lavaridge.
        else if (badges == 2 && !FlagGet(FLAG_DELIVERED_STEVEN_LETTER))
            // until then MR. BRINEY doesn't sail to SLATEPORT
            text = COMPOUND_STRING("MR. STONE's LETTER is for STEVEN.\nHe is deep in GRANITE CAVE (on\lROUTE 106), near DEWFORD TOWN.");
        // Two steps (15 of 18 games asked for help here, user Dec 24): until DOCK has spoken a line of grunts bars the MUSEUM.
        else if (badges == 2 && !FlagGet(FLAG_DOCK_REJECTED_DEVON_GOODS) && !FlagGet(FLAG_DELIVERED_DEVON_GOODS))
            text = COMPOUND_STRING("DEVON's GOODS are for CAPT. STERN.\nAsk DOCK where he is, in STERN's\lSHIPYARD in SLATEPORT CITY.");
        else if (badges == 2 && !FlagGet(FLAG_DELIVERED_DEVON_GOODS))
            text = COMPOUND_STRING("CAPT. STERN is in SLATEPORT's\nOCEANIC MUSEUM. Bring him DEVON's\lGOODS. TEAM AQUA blocks ROUTE 110\luntil he has them.");
        else if (badges == 3 && !FlagGet(FLAG_MET_ARCHIE_METEOR_FALLS))
            text = COMPOUND_STRING("TEAM MAGMA was seen on the roads\nnorth of MAUVILLE CITY.");
        else if (badges == 3 && !FlagGet(FLAG_DEFEATED_EVIL_TEAM_MT_CHIMNEY))
            text = COMPOUND_STRING("TEAM MAGMA is up to something on\nMT. CHIMNEY. LAVARIDGE TOWN lies\lbelow it.");
        else if (badges == 5 && !FlagGet(FLAG_HIDE_ROUTE_119_TEAM_AQUA))
            // their lookouts hold ROUTE 119's bridge until the INSTITUTE is cleared (a run lost two hours there, Dec 17)
            text = COMPOUND_STRING("TEAM AQUA has taken over the\nWEATHER INSTITUTE on ROUTE 119.");
        else if (badges == 5 && !FlagGet(FLAG_RECEIVED_DEVON_SCOPE))
            text = COMPOUND_STRING("Something unseen blocks the GYM in\nFORTREE CITY. STEVEN, on ROUTE 120\least of the city, can help.");
        else if (badges == 6 && !FlagGet(FLAG_RECEIVED_RED_OR_BLUE_ORB))
            text = COMPOUND_STRING("The sea to MOSSDEEP is blocked.\nClimb MT. PYRE, off ROUTE 122, to\lits summit first.");
        // The hideout before the HARBOR: its last floor starts CAPT. STERN's scene (a run waited at the HARBOR for hours, Dec 17).
        else if (badges == 6 && !FlagGet(FLAG_GROUDON_AWAKENED_MAGMA_HIDEOUT))
            text = COMPOUND_STRING("The sea to MOSSDEEP is blocked.\nTEAM MAGMA hides on JAGGED PASS,\lbelow MT. CHIMNEY. Go there.");
        // FLAG_MET_TEAM_AQUA_HARBOR: the scene itself. (Stern's own flag is set only after the hideout: the log never moved on.)
        else if (badges == 6 && !FlagGet(FLAG_MET_TEAM_AQUA_HARBOR))
            text = COMPOUND_STRING("The sea to MOSSDEEP is blocked.\nCAPT. STERN needs you at the\lHARBOR in SLATEPORT CITY.");
        else if (badges == 6 && !FlagGet(FLAG_TEAM_AQUA_ESCAPED_IN_SUBMARINE))
            text = COMPOUND_STRING("The sea to MOSSDEEP is blocked.\nTEAM AQUA hides in the cove of\lLILYCOVE CITY. SURF to its cave.");
        // A grunt bars the cavern's door until both are done (Dec 23: four runs of four stood there, three for good).
        // The variable, not FLAG_DEFEATED_MAGMA_SPACE_CENTER: the rival's call soon after clears that flag again.
        else if (badges == 7 && VarGet(VAR_MOSSDEEP_CITY_STATE) < 3)
            text = COMPOUND_STRING("TEAM MAGMA is raiding the SPACE\nCENTER in MOSSDEEP CITY. STEVEN is\lupstairs. Join him against MAXIE.");
        else if (badges == 7 && !FlagGet(FLAG_RECEIVED_HM_DIVE))
            text = COMPOUND_STRING("STEVEN has something for you at his\nhouse in MOSSDEEP CITY.");
        else if (badges == 7 && !FlagGet(FLAG_KYOGRE_ESCAPED_SEAFLOOR_CAVERN))
            text = COMPOUND_STRING("TEAM AQUA went under the sea. DIVE\non ROUTE 128, south of MOSSDEEP,\lto reach the SEAFLOOR CAVERN.");
        else if (badges == 7 && !FlagGet(FLAG_WALLACE_GOES_TO_SKY_PILLAR))
            text = COMPOUND_STRING("The weather has gone mad. DIVE on\nROUTE 126 into SOOTOPOLIS CITY and\lfind WALLACE in the CAVE OF ORIGIN.");
        else if (badges == 7 && !FlagGet(FLAG_SOOTOPOLIS_ARCHIE_MAXIE_LEAVE) && VarGet(VAR_SOOTOPOLIS_CITY_STATE) == 5)
            // the GYM's door opens once both have spoken (nothing in the scene says so)
            text = COMPOUND_STRING("The sky over SOOTOPOLIS is calm.\nMAXIE and ARCHIE are still in the\lcity. Hear them both out.");
        else if (badges == 7 && !FlagGet(FLAG_SOOTOPOLIS_ARCHIE_MAXIE_LEAVE) && trials < 3 && type != TYPE_NONE)
            // the summit stays silent until the trials are done (Fire 2, Dec 17: two hours at the Gym door with 2 of 3)
        {
            // where, and how many are done (user, Dec 24: players looked for the trials for hours)
            BufferMonotypeTrialsLeft();
            StringExpandPlaceholders(gStringVar4, COMPOUND_STRING("The SKY PILLAR answers only who has\npassed the THREE TRIALS: {STR_VAR_2} of 3.\pNext: "));
            StringAppend(gStringVar4, gStringVar3);
            if (GetMonotypeOpenTrial(&map, &species))
                AppendTrialSpot(map);
            if (GetMonotypeOpenTrial(&map, &species) && map == MAP_NEW_MAUVILLE_INSIDE && !CheckBagHasItem(ITEM_BASEMENT_KEY, 1))
                StringAppend(gStringVar4, COMPOUND_STRING("\pWATTSON in MAUVILLE CITY has the\nkey to that place."));
            StringCopy(gStringVar1, COMPOUND_STRING("Next Step"));
            return state;
        }
        else if (badges == 7 && !FlagGet(FLAG_SOOTOPOLIS_ARCHIE_MAXIE_LEAVE))
            text = COMPOUND_STRING("Climb the SKY PILLAR on ROUTE 131,\neast of PACIFIDLOG TOWN, to its top.\lThen return to SOOTOPOLIS CITY.");
        if (badges == NUM_BADGES && BufferLeagueStep())
        {
            StringCopy(gStringVar1, COMPOUND_STRING("Next Step"));
            return state;
        }
        // Badge 8 is not the last step: three legendary spots and four rematches open Victory Road (Decided Dec 18).
        if (badges == NUM_BADGES && type != TYPE_NONE && !FlagGet(FLAG_LEAGUE_GATE_OPEN)
         && (CountMonotypeSpots() < MONOTYPE_LEAGUE_SPOTS || CountMonotypeGymRematches() < MONOTYPE_LEAGUE_REMATCHES))
        {
            ConvertIntToDecimalStringN(gStringVar2, CountMonotypeSpots(), STR_CONV_MODE_LEFT_ALIGN, 1);
            ConvertIntToDecimalStringN(gStringVar3, CountMonotypeGymRematches(), STR_CONV_MODE_LEFT_ALIGN, 1);
            // What to do, where to read more, and which Leaders are left (user, Dec 24: players did not know what came next).
            end = StringExpandPlaceholders(gStringVar4, COMPOUND_STRING("VICTORY ROAD opens once you have\nfaced 3 legendary POKéMON and\lbeaten 4 GYM LEADERS again."));
            if (CountMonotypeSpots() < MONOTYPE_LEAGUE_SPOTS)
                end = StringExpandPlaceholders(end, COMPOUND_STRING("\lLegends faced: {STR_VAR_2} of 3. The\lentry LEGENDS in this log says where\lthey are."));
            else
                end = StringExpandPlaceholders(end, COMPOUND_STRING("\lLegends faced: {STR_VAR_2}. That is enough."));
            if (CountMonotypeGymRematches() < MONOTYPE_LEAGUE_REMATCHES)
            {
                static const u8 *const sLeaders[NUM_BADGES] = {COMPOUND_STRING("ROXANNE"), COMPOUND_STRING("BRAWLY"), COMPOUND_STRING("WATTSON"), COMPOUND_STRING("FLANNERY"),
                                                               COMPOUND_STRING("NORMAN"), COMPOUND_STRING("WINONA"), COMPOUND_STRING("TATE and LIZA"), COMPOUND_STRING("JUAN")};
                u32 named = 0;

                end = StringExpandPlaceholders(end, COMPOUND_STRING("\lLEADERS beaten again: {STR_VAR_3} of 4.\lThey wait in their GYMS. Still to\lface:"));
                for (u32 i = 0; i < NUM_BADGES; i++)
                {
                    if (IsMonotypeGymRematchWon(i))
                        continue;
                    end = StringCopy(end, named == 0 ? COMPOUND_STRING(" ") : named % 3 == 0 ? COMPOUND_STRING(",\l") : COMPOUND_STRING(", "));
                    end = StringCopy(end, sLeaders[i]);
                    named++;
                }
                StringCopy(end, COMPOUND_STRING("."));
            }
            else
            {
                StringExpandPlaceholders(end, COMPOUND_STRING("\lLEADERS beaten again: {STR_VAR_3}. That is enough."));
            }
            StringCopy(gStringVar1, COMPOUND_STRING("Next Step"));
            return state;
        }
        if (FlagGet(FLAG_SYS_GAME_CLEAR))
        {
            // After the League the goal is the rematches: the rival (Birch's lab), Wally (Victory Road), the Leaders.
            ConvertIntToDecimalStringN(gStringVar2, CountMonotypeGymRematches(), STR_CONV_MODE_LEFT_ALIGN, 1);
            text = COMPOUND_STRING("You are the CHAMPION! Your rival,\nWALLY and the GYM LEADERS all want\lrematches. GYM LEADERS beaten: {STR_VAR_2}\lof 8. Each win earns a BOTTLE CAP.");
            if (CountMonotypeGymRematches() >= NUM_BADGES)
            {
                state = QUEST_DONE;
                text = COMPOUND_STRING("You are the CHAMPION, and every GYM\nLEADER has lost a rematch to you.\lThey still take challenges daily.");
            }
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
        StringExpandPlaceholders(gStringVar4, text);
        StringCopy(gStringVar1, COMPOUND_STRING("Mentor "));
        StringAppend(gStringVar1, sMentors[type].name);
        TitleCase(gStringVar1);
        return state;
    case QUEST_TRIALS:
        if (type >= NUMBER_OF_MON_TYPES || sMentors[type].name == NULL)
            return QUEST_HIDDEN;
        StringCopy(gStringVar1, COMPOUND_STRING("Three Trials"));
        if (trials >= 3)
        {
            state = QUEST_DONE;
            text = COMPOUND_STRING("You passed all three trials.\nThe SKY PILLAR will answer you.");
            // after the scene it waits behind the cracked floors (no run of the agents' got there, Dec 17)
            if (FlagGet(FLAG_SOOTOPOLIS_ARCHIE_MAXIE_LEAVE) && !FlagGet(FLAG_DEFEATED_RAYQUAZA))
            {
                state = QUEST_OPEN;
                text = COMPOUND_STRING("Your legendary POKéMON waits on\ntop of the SKY PILLAR. The cracked\lfloors there need a MACH BIKE at\lfull speed.");
            }
        }
        else if (GetMonotypeOpenTrial(&map, &species))
        {
            ConvertIntToDecimalStringN(gStringVar2, trials + 1, STR_CONV_MODE_LEFT_ALIGN, 1);
            StringCopy(gStringVar3, GetSpeciesName(species));
            StringExpandPlaceholders(gStringVar4, COMPOUND_STRING("Trial {STR_VAR_2}: a guardian {STR_VAR_3}\nhas appeared at "));
            CopyPlaceName(gStringVar2, map, COMPOUND_STRING("\l"));
            StringAppend(gStringVar4, gStringVar2);
            StringAppend(gStringVar4, COMPOUND_STRING("."));
            AppendTrialSpot(map);
            StringAppend(gStringVar4, COMPOUND_STRING("\pBeat it or catch it, and bring\nback what it guards."));
            // the door is locked and nothing else points to him (two runs waited at it, Dec 17)
            if (map == MAP_NEW_MAUVILLE_INSIDE && !CheckBagHasItem(ITEM_BASEMENT_KEY, 1))
                StringAppend(gStringVar4, COMPOUND_STRING("\pWATTSON in MAUVILLE CITY has the\nkey to that place."));
            return state;
        }
        else
        {
            ConvertIntToDecimalStringN(gStringVar2, GetMonotypeTrialBadges(trials), STR_CONV_MODE_LEFT_ALIGN, 1);
            text = COMPOUND_STRING("Your next trial opens after\nBADGE number {STR_VAR_2}.");
        }
        break;
    case QUEST_POKEDEX:
        if (!FlagGet(FLAG_SYS_POKEDEX_GET))
            return QUEST_HIDDEN;
        map = VarGet(VAR_MONOTYPE_DEX_REWARDS); // how many he has given
        ConvertIntToDecimalStringN(gStringVar2, GetNationalPokedexCount(FLAG_GET_CAUGHT), STR_CONV_MODE_LEFT_ALIGN, 4);
        if (map >= ARRAY_COUNT(sDexRewards))
        {
            state = QUEST_DONE;
            text = COMPOUND_STRING("Caught: {STR_VAR_2} kinds of POKéMON.\nPROF. BIRCH has given you every\lreward he had.");
        }
        else if (BufferMonotypeDexReward())
        {
            // Where he is today, as ProfBirch_EventScript_UpdateLocation decides it.
            species = VarGet(VAR_PETALBURG_GYM_STATE) == 0 || FlagGet(FLAG_SYS_GAME_CLEAR) ? 0 : VarGet(VAR_BIRCH_STATE);
            StringCopy(gStringVar3, species == 2 || species == 3 ? COMPOUND_STRING("on ROUTE 101")
                                  : species == 4 || species == 5 ? COMPOUND_STRING("on ROUTE 103") : COMPOUND_STRING("at the back of his LAB"));
            state = QUEST_READY;
            text = COMPOUND_STRING("Caught: {STR_VAR_2} kinds of POKéMON.\nVisit PROF. BIRCH for your reward.\lToday he is {STR_VAR_3}.");
        }
        else
        {
            ConvertIntToDecimalStringN(gStringVar1, (map + 1) * DEX_REWARD_STEP, STR_CONV_MODE_LEFT_ALIGN, 3);
            end = ConvertIntToDecimalStringN(gStringVar3, sDexRewards[map].count, STR_CONV_MODE_LEFT_ALIGN, 1);
            *end++ = CHAR_SPACE;
            CopyItemNameHandlePlural(sDexRewards[map].item, end, sDexRewards[map].count);
            text = COMPOUND_STRING("Caught: {STR_VAR_2} kinds of POKéMON.\nNext reward, at {STR_VAR_1} kinds:\l{STR_VAR_3} from PROF. BIRCH.");
        }
        StringExpandPlaceholders(gStringVar4, text);
        StringCopy(gStringVar1, COMPOUND_STRING("Pokédex"));
        return state;
    case QUEST_TYPE_DEX:
        if (!FlagGet(FLAG_SYS_POKEDEX_GET) || type >= NUMBER_OF_MON_TYPES)
            return QUEST_HIDDEN;
        ConvertIntToDecimalStringN(gStringVar3, GetMonotypeTypeDex(type, &species), STR_CONV_MODE_LEFT_ALIGN, 2);
        ConvertIntToDecimalStringN(gStringVar2, species, STR_CONV_MODE_LEFT_ALIGN, 2); // how many are caught
        StringCopy(gStringVar1, gTypesInfo[type].name);
        for (end = gStringVar1; *end != EOS; end++) // "FIRE", as the dialogue writes types
        {
            if (*end >= CHAR_a && *end <= CHAR_z)
                *end -= CHAR_a - CHAR_A;
        }
        if (FlagGet(FLAG_MONOTYPE_TYPE_DEX_REWARD))
        {
            state = QUEST_DONE;
            text = COMPOUND_STRING("You caught all {STR_VAR_3} kinds of {STR_VAR_1}\nPOKéMON that Hoenn has for you.\lPROF. BIRCH gave you a MASTER BALL.");
        }
        else if (CheckMonotypeTypeDex())
        {
            state = QUEST_READY;
            text = COMPOUND_STRING("You caught all {STR_VAR_3} kinds of {STR_VAR_1}\nPOKéMON that Hoenn has for you.\lVisit PROF. BIRCH for your reward.");
        }
        else
        {
            text = COMPOUND_STRING("Caught: {STR_VAR_2} of the {STR_VAR_3} kinds of\n{STR_VAR_1} POKéMON that Hoenn has for\lyou. PROF. BIRCH has a MASTER BALL\lfor the full set.");
        }
        StringExpandPlaceholders(gStringVar4, text);
        StringCopy(gStringVar1, gTypesInfo[type].name);
        StringAppend(gStringVar1, COMPOUND_STRING(" Pokédex"));
        return state;
    case QUEST_LEGENDS:
        if (badges < NUM_BADGES || type == TYPE_NONE)
            return QUEST_HIDDEN;
        StringCopy(gStringVar1, COMPOUND_STRING("Legends"));
        if (CountMonotypeSpots() >= MONOTYPE_SPOTS)
        {
            state = QUEST_DONE;
            text = COMPOUND_STRING("You have faced all six of HOENN's\nlegendary POKéMON.");
            break;
        }
        // Hints, not a walkthrough (user, Dec 17), and only for the spots still open.
        ConvertIntToDecimalStringN(gStringVar2, CountMonotypeSpots(), STR_CONV_MODE_LEFT_ALIGN, 1);
        StringExpandPlaceholders(gStringVar4, COMPOUND_STRING("Legends faced: {STR_VAR_2} of 6. The\nLEAGUE asks for three."));
        if (!IsMonotypeSpotCleared(MONOTYPE_SPOT_CAVE_OF_ORIGIN))
            StringAppend(gStringVar4, COMPOUND_STRING("\lOne rests in the CAVE OF ORIGIN in\lSOOTOPOLIS CITY."));
        if (!IsMonotypeSpotCleared(MONOTYPE_SPOT_TERRA_CAVE) || !IsMonotypeSpotCleared(MONOTYPE_SPOT_MARINE_CAVE))
            StringAppend(gStringVar4, COMPOUND_STRING("\lCaves that only storms reveal hide\ltwo. Ask the scientist upstairs in\lthe WEATHER INSTITUTE on ROUTE 119\lwhere the storm is. At sea, DIVE at\lthe dark patch."));
        if (VarGet(VAR_ABNORMAL_WEATHER_LOCATION) == ABNORMAL_WEATHER_ROUTE_115_EAST && !IsMonotypeSpotCleared(MONOTYPE_SPOT_TERRA_CAVE))
            StringAppend(gStringVar4, COMPOUND_STRING("\lThe one on ROUTE 115 lies above a\lmuddy slope: take the MACH BIKE."));
        if (!IsMonotypeSpotCleared(MONOTYPE_SPOT_DESERT_RUINS) || !IsMonotypeSpotCleared(MONOTYPE_SPOT_ISLAND_CAVE)
         || !IsMonotypeSpotCleared(MONOTYPE_SPOT_ANCIENT_TOMB))
            StringAppend(gStringVar4, COMPOUND_STRING("\lSealed ruins hide others."));
        if (!IsMonotypeSpotCleared(MONOTYPE_SPOT_DESERT_RUINS))
            StringAppend(gStringVar4, COMPOUND_STRING("\lOne sleeps in the DESERT RUINS on\lROUTE 111."));
        if (!IsMonotypeSpotCleared(MONOTYPE_SPOT_ISLAND_CAVE))
            StringAppend(gStringVar4, COMPOUND_STRING("\lOne sleeps in the ISLAND CAVE on\lROUTE 105."));
        if (!IsMonotypeSpotCleared(MONOTYPE_SPOT_ANCIENT_TOMB))
            StringAppend(gStringVar4, COMPOUND_STRING("\lOne sleeps in the ANCIENT TOMB on\lROUTE 120."));
        if (!FlagGet(FLAG_REGI_DOORS_OPENED))
            StringAppend(gStringVar4, COMPOUND_STRING("\lWhat opens the ruins is under the\lsea: DIVE on ROUTE 134."));
        return state;
    case QUEST_DEN:
        if (GetMonotypeDenState() == 0)
            return QUEST_HIDDEN;
        StringCopy(gStringVar1, COMPOUND_STRING("Totem Den"));
        if (GetMonotypeDenState() == 2)
        {
            state = QUEST_DONE;
            text = COMPOUND_STRING("You met today's totem POKéMON at\nthe TOTEM DEN on ROUTE 118. Another\lcomes tomorrow. Your mentor there\ltrains a stat for a BOTTLE CAP.");
        }
        else
        {
            text = COMPOUND_STRING("A totem POKéMON of your type waits\nat the TOTEM DEN, a cave on ROUTE\l118 just east of MAUVILLE CITY.\lBeat it or catch it for a reward.\lYour mentor there trains a stat\lfor a BOTTLE CAP.");
        }
        break;
    default:
        if (quest >= QUEST_COUNT)
            return QUEST_HIDDEN;
        side = &sSideQuests[quest - QUEST_SIDE];
        if (!FlagGet(side->startFlag))
            return QUEST_HIDDEN;
        StringCopy(gStringVar1, side->name);
        ConvertIntToDecimalStringN(gStringVar2, VarGet(VAR_TRICK_HOUSE_LEVEL), STR_CONV_MODE_LEFT_ALIGN, 1);
        if (side->doneFlag ? FlagGet(side->doneFlag) : VarGet(VAR_TRICK_HOUSE_LEVEL) >= 8)
            state = QUEST_DONE;
        else if (side->halfway != NULL && SideQuestReady(quest))
            state = QUEST_READY;
        text = state == QUEST_DONE ? side->done : state == QUEST_READY ? side->halfway : side->open;
        break;
    }
    StringExpandPlaceholders(gStringVar4, text);
    return state;
}

// `startquest QUEST`: the first time, adds the side quest to the log and tells the player.
void ScrCmd_startquest(struct ScriptContext *ctx)
{
    u32 quest = ScriptReadByte(ctx);
    u32 flag = sSideQuests[quest - QUEST_SIDE].startFlag;

    Script_RequestEffects(SCREFF_V1 | SCREFF_SAVE | SCREFF_HARDWARE);
    if (FlagGet(flag))
        return;
    FlagSet(flag);
    StringCopy(gStringVar1, sSideQuests[quest - QUEST_SIDE].name);
    ScriptCall(ctx, EventScript_MonotypeQuestAdded);
}

// TRUE if the party shows what the type quest's person asked for.
static bool32 TypeQuestShown(u32 quest)
{
    u32 type = VarGet(VAR_MONOTYPE), kinds = 0, topLevel = 0, seen[PARTY_SIZE];
    bool32 otherMove = FALSE;

    for (u32 i = 0; i < PARTY_SIZE; i++)
    {
        u32 species = GetMonData(&gParties[B_TRAINER_PLAYER][i], MON_DATA_SPECIES_OR_EGG), j;

        if (species == SPECIES_NONE || species == SPECIES_EGG)
            continue;
        for (j = 0; j < kinds && seen[j] != species; j++)
            ;
        if (j == kinds)
            seen[kinds++] = species;
        topLevel = max(topLevel, GetMonData(&gParties[B_TRAINER_PLAYER][i], MON_DATA_LEVEL));
        for (j = 0; j < MAX_MON_MOVES; j++)
        {
            u32 move = GetMonData(&gParties[B_TRAINER_PLAYER][i], MON_DATA_MOVE1 + j);

            if (move != MOVE_NONE && GetMovePower(move) > 1 && GetMoveType(move) != type)
                otherMove = TRUE;
        }
    }
    switch (quest)
    {
    case QUEST_KINDS:
        return kinds >= 3;
    case QUEST_MOVE:
        return otherMove;
    case QUEST_LEVEL:
        return topLevel >= 40;
    default:
        return kinds >= PARTY_SIZE;
    }
}

// Special, VAR_0x8004: a type quest.
bool8 CheckMonotypeTypeQuest(void)
{
    return TypeQuestShown(gSpecialVar_0x8004);
}

// Special: TRUE once the player has caught every pick of their type (the Master Ball's goal).
bool8 CheckMonotypeTypeDex(void)
{
    u32 type = VarGet(VAR_MONOTYPE), caught;

    return type < NUMBER_OF_MON_TYPES && GetMonotypeTypeDex(type, &caught) == caught;
}

// For the Bag: "Pow 65 Acc 100", and only the accuracy for a move that does no damage.
const u8 *BufferMonotypeMoveNumbers(u8 *dest, enum Move move)
{
    u8 *end = dest;

    *end = EOS;
    if (GetMovePower(move) > 1)
    {
        end = StringCopy(end, COMPOUND_STRING("Pow "));
        end = ConvertIntToDecimalStringN(end, GetMovePower(move), STR_CONV_MODE_LEFT_ALIGN, 3);
        *end++ = CHAR_SPACE;
    }
    end = StringCopy(end, COMPOUND_STRING("Acc "));
    if (GetMoveAccuracy(move) == 0)
        StringCopy(end, COMPOUND_STRING("-"));
    else
        ConvertIntToDecimalStringN(end, GetMoveAccuracy(move), STR_CONV_MODE_LEFT_ALIGN, 3);
    return dest;
}
