#include "global.h"
#include "battle_main.h"
#include "event_data.h"
#include "field_move.h"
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
#include "shop_criteria.h"
#include "line_break.h"
#include "malloc.h"
#include "text.h"

// The type mentor: a specialist of the player's type who waits in a Pokémon Center before each rival fight with
// advice and a gift. VAR_MONOTYPE_MENTOR counts the scenes already behind the player, so each plays once and in order.
// Visits the player walked past are skipped (their gifts come with the next one), and a visit whose fight is already
// won says less: the mentor never tells old news.
// The dialogue is generated: dev_scripts/monotype_mentor_text.py writes src/monotype/data/mentor_text.h.

#define MENTOR_SCENES 6

#include "data/mentor_text.h"

struct Mentor
{
    const u8 *name;
    const u8 *const *scenes; // MENTOR_SCENES texts, each ending just before the gift
    const u8 *const *mega;   // the practice fight (practice.c): "try it", and after the Mega Evolution
    u16 gfx;
    // Scene 1: the early STAB TM. 2: the type's held item. 3: the 75+ power STAB TM, a badge early. Dragon and Fairy get
    // 3's TM at 2, before BRAWLY, and the item at 3 (the owner, Dec 26: they lost the most there).
    // 4 and 5: TMs that are super effective against the rival's type (test/monotype/mentor.c checks that). Ground is the
    // exception: none of its Pokémon learn a TM that beats Water, so it gets Rock Slide and Swords Dance.
    u16 gifts[MENTOR_SCENES - 1];
};

// The Leader each scene comes after, 1 ROXANNE to 8 JUAN (enum MonotypeMemory + 1), 0 from the start: it plays in the
// Center before that rival fight, not earlier. Today that is also how many badges it takes, and two scripts read it so
// (dev_scripts/monotype_gym_advice.py, agents/mcp/play/story.py); the game asks GetSceneBadges.
// Oldale, Rustboro, Slateport, Mauville (for Route 119), Lilycove, Ever Grande.
static const u8 sSceneBadges[MENTOR_SCENES] = {0, 1, 2, 5, 6, 8};

static u32 GetSceneBadges(u32 scene)
{
    return sSceneBadges[scene] == 0 ? 0 : GetMonotypeBadgesWith(sSceneBadges[scene] - 1);
}

#define MENTOR(type, mentorGfx, ...) {.name = COMPOUND_STRING(MENTOR_NAME_##type), .scenes = sMentorScenes_##type, .mega = sMentorMega_##type, .gfx = mentorGfx, .gifts = {__VA_ARGS__}}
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
        ITEM_TM_BREAKING_SWIPE, ITEM_TM_DRAGON_CLAW, ITEM_DRAGON_FANG, ITEM_TM_ROCK_SLIDE, ITEM_TM_IRON_HEAD),
    [TYPE_DARK] = MENTOR(DARK, OBJ_EVENT_GFX_EXPERT_F,
        ITEM_TM_SNARL, ITEM_BLACK_GLASSES, ITEM_TM_DARK_PULSE, ITEM_TM_AERIAL_ACE, ITEM_TM_PLAY_ROUGH),
    [TYPE_FAIRY] = MENTOR(FAIRY, OBJ_EVENT_GFX_GIRL_3,
        ITEM_TM_DRAINING_KISS, ITEM_TM_DAZZLING_GLEAM, ITEM_FAIRY_FEATHER, ITEM_TM_PSYCHIC, ITEM_TM_DIG),
};

// The visit the mentor waits to make: the next one, or the latest the Badges have opened (seen in games: with eight
// Badges they still gave the talk for the first one).
static u32 GetNextMentorScene(u32 badges)
{
    u32 scene = VarGet(VAR_MONOTYPE_MENTOR);

    while (scene + 1 < MENTOR_SCENES && badges >= GetSceneBadges(scene + 1))
        scene++;
    return scene;
}

// The scene the mentor has for the player in Center `site` right now, or MENTOR_SCENES if none.
static u32 GetMentorScene(u32 site)
{
    u32 type = VarGet(VAR_MONOTYPE), badges = CountBadges(), scene = GetNextMentorScene(badges);

    if (type >= NUMBER_OF_MON_TYPES || sMentors[type].name == NULL || scene != site || scene >= MENTOR_SCENES
     || badges < GetSceneBadges(scene))
        return MENTOR_SCENES;
    return scene;
}

// Special, on entering a Center (VAR_0x8004: which one): TRUE if the mentor is waiting there, with their sprite set.
bool8 SetUpMonotypeMentor(void)
{
    if (GetMentorScene(gSpecialVar_0x8004) == MENTOR_SCENES || IsMonotypeLossTalkWaiting())
        return FALSE; // after a lost Gym fight he comes to the player instead (loss.c)
    VarSet(VAR_OBJ_GFX_ID_4, sMentors[VarGet(VAR_MONOTYPE)].gfx);
    return TRUE;
}

// Special: the mentor's sprite for a scene outside the Centers (Sootopolis, the epilogue).
void SetMonotypeMentorGfx(void)
{
    u32 type = VarGet(VAR_MONOTYPE);

    VarSet(VAR_OBJ_GFX_ID_4, type < NUMBER_OF_MON_TYPES && sMentors[type].name != NULL ? sMentors[type].gfx : OBJ_EVENT_GFX_EXPERT_M);
}

// TRUE once the rival fight a scene sends the player to is won.
static bool32 IsMentorFightWon(u32 scene)
{
    switch (scene)
    {
    case 0:
        return FlagGet(FLAG_DEFEATED_RIVAL_ROUTE103);
    case 2:
        return VarGet(VAR_ROUTE110_STATE) != 0;
    case 3:
        return VarGet(VAR_ROUTE119_STATE) != 0;
    case 4:
        return FlagGet(FLAG_MET_RIVAL_LILYCOVE);
    default:
        return FALSE;
    }
}

// Where text box `box` (0 is the first) of a text starts.
static u8 *FindBox(u8 *text, u32 box)
{
    for (; box != 0 && *text != EOS; text++)
        box -= *text == CHAR_PROMPT_CLEAR;
    return text;
}

// Leaves out of a scene what a won fight makes old news. Oldale's keeps ROXANNE's advice and drops only the box
// about ROUTE 103 (its fourth: the dialogue's script checks that); the others keep the greeting and the gift.
static void ShortenMentorScene(u8 *text, u32 scene)
{
    u8 *gift = text;

    for (u8 *c = text; *c != EOS; c++)
    {
        if (*c == CHAR_PROMPT_CLEAR)
            gift = c + 1;
    }
    if (scene == 0)
        StringCopy(FindBox(text, 3), FindBox(text, 4));
    else
        StringCopy(FindBox(text, 1), gift);
}

// Special, before the scene: TRUE if a visit the player walked past still owes its gift (to VAR_0x8005). The script
// gives it and counts that visit as behind the player.
bool8 BufferMonotypeMentorOwedGift(void)
{
    u32 passed = VarGet(VAR_MONOTYPE_MENTOR);

    if (passed >= gSpecialVar_0x8004)
        return FALSE;
    gSpecialVar_0x8005 = sMentors[VarGet(VAR_MONOTYPE)].gifts[passed];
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
    if (IsMentorFightWon(scene))
        ShortenMentorScene(gStringVar4, scene);
    gSpecialVar_0x8005 = scene < MENTOR_SCENES - 1 ? mentor->gifts[scene] : ITEM_NONE;
}

// The mentor's TM after a lost Gym fight (loss.c). The table is generated by dev_scripts/monotype_gym_tms.py (one rule
// for every type).
#define MONOTYPE_TM_CHOICES 5
#include "data/gym_tms.h"

// What the mentor advises before a Gym, by dev_scripts/monotype_gym_advice.py.
#include "data/gym_advice.h"

const u8 gMonotypeGymTypes[] = {TYPE_ROCK, TYPE_FIGHTING, TYPE_ELECTRIC, TYPE_FIRE, TYPE_NORMAL, TYPE_FLYING, TYPE_PSYCHIC, TYPE_WATER};
STATIC_ASSERT(ARRAY_COUNT(gMonotypeGymTypes) == NUM_BADGES, EveryGymHasAType);
static const u8 *const sGymLeaders[] =
{
    COMPOUND_STRING("ROXANNE"), COMPOUND_STRING("BRAWLY"), COMPOUND_STRING("WATTSON"), COMPOUND_STRING("FLANNERY"),
    COMPOUND_STRING("NORMAN"), COMPOUND_STRING("WINONA"), COMPOUND_STRING("TATE AND LIZA"), COMPOUND_STRING("JUAN"),
};
STATIC_ASSERT(ARRAY_COUNT(sGymLeaders) == NUM_BADGES, EveryGymHasALeader);

// For the mentor's corner after a loss (loss.c).
const u8 *GetMonotypeGymLeaderName(u32 gym)
{
    return sGymLeaders[gym];
}

u32 GetMonotypeMentorGfx(u32 type)
{
    return sMentors[type].gfx;
}

// The `i`th of the TMs the mentor has for this Gym: the one handed over is among them.
u32 GetMonotypeGymTmChoice(u32 type, u32 gym, u32 i)
{
    return i < MONOTYPE_TM_CHOICES ? sGymTms[type][gym][i] : ITEM_NONE;
}

// The first of the TMs that someone in the party can still learn and that the player doesn't own; then the first
// that isn't owned (agents: a team that could not learn the one TM had no use for the gift; Dec 24: nor had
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

const struct MonotypeGymAdvice *GetMonotypeGymAdvice(u32 type, u32 gym)
{
    return sGymAdvice[type][gym];
}

// The advice for the next Gym that the player has yet to hear, or NUM_BADGES. Roxanne's is part of Oldale's scene.
static u32 GetWaitingGymAdvice(void)
{
    u32 gym = GetFirstMissingBadge();

    if (gym == 0 || gym >= NUM_BADGES || GetMonotypeGymTip(GetMonotypeRoadLeader(gym), TRUE))
        return NUM_BADGES;
    return gym;
}

// Special (VAR_0x8004: the Leader, enum MonotypeMemory): TRUE if the mentor waits in this city's Center with advice, sprite set.
bool8 SetUpMonotypeGymTip(void)
{
    u32 type = VarGet(VAR_MONOTYPE), gym = GetMonotypeRoadPlace(gSpecialVar_0x8004);

    if (type >= NUMBER_OF_MON_TYPES || sMentors[type].name == NULL || gym >= NUM_BADGES
     || GetWaitingGymAdvice() != gym || IsMonotypeLossTalkWaiting())
        return FALSE;
    VarSet(VAR_OBJ_GFX_ID_4, sMentors[type].gfx);
    return TRUE;
}

// One more text box in gStringVar4, its lines broken to fit.
static void AppendBox(const u8 *text)
{
    u8 *box = Alloc(200);

    if (box == NULL)
        return;
    StringExpandPlaceholders(box, text);
    BreakStringAutomatic(box, 208, 2, FONT_NORMAL, SHOW_SCROLL_PROMPT);
    if (gStringVar4[0] != EOS)
        StringAppend(gStringVar4, COMPOUND_STRING("\p"));
    StringAppend(gStringVar4, box);
    Free(box);
}

static bool32 IsStrongAgainstGym(u32 moveType, u32 gym)
{
    return GetTypeModifier(moveType, gMonotypeGymTypes[gym]) > UQ_4_12(1.0);
}

// "HISUIAN QWILFISH": the name in capitals, told apart from its other region's kind.
static u8 *CopyAdvisedName(u8 *dest, enum Species species)
{
    const struct SpeciesInfo *info = &gSpeciesInfo[species];

    if (info->isAlolanForm)
        dest = StringCopy(dest, COMPOUND_STRING("ALOLAN "));
    else if (info->isGalarianForm)
        dest = StringCopy(dest, COMPOUND_STRING("GALARIAN "));
    else if (info->isHisuianForm)
        dest = StringCopy(dest, COMPOUND_STRING("HISUIAN "));
    else if (info->isPaldeanForm)
        dest = StringCopy(dest, COMPOUND_STRING("PALDEAN "));
    BufferMonotypeCapitals(dest, GetSpeciesName(species));
    return dest + StringLength(dest);
}

// The battle item the Mart's TM counter first sells at this Badge count (shop_criteria.c), if there is one.
static void AppendNewBattleItem(u32 badges)
{
    u8 *end = gStringVar1;

    for (u32 item = ITEM_NONE + 1; item < ITEMS_COUNT; item++)
    {
        u32 needed = GetBattleItemShopBadges(item);

        if (needed == 0 || needed != badges)
            continue;
        if (end != gStringVar1)
            end = StringCopy(end, COMPOUND_STRING(" and the "));
        BufferMonotypeCapitals(end, GetItemName(item));
        end += StringLength(end);
    }
    if (end != gStringVar1)
        AppendBox(COMPOUND_STRING("Oh, and one more thing: the POKé MART sells the {STR_VAR_1} now."));
}

// Special (VAR_0x8004: the Leader): the mentor's advice to gStringVar4, made from the generated table: the Leader's type, then
// a box for each Pokémon (the form the grass shows now) and its TM, and where the TMs are sold.
void BufferMonotypeGymTip(void)
{
    u32 type = VarGet(VAR_MONOTYPE), gym = GetMonotypeRoadPlace(gSpecialVar_0x8004), tms = 0, strong = 0;
    const struct MonotypeGymAdvice *advice = sGymAdvice[type][gym];
    const u8 *count;

    gStringVar4[0] = EOS;
    StringCopy(gStringVar1, sMentors[type].name);
    AppendBox(COMPOUND_STRING("{STR_VAR_1}: {PLAYER}! Good, I caught you before the GYM."));
    StringCopy(gStringVar2, sGymLeaders[gym]);
    BufferMonotypeCapitals(gStringVar3, gTypesInfo[gMonotypeGymTypes[gym]].name);
    AppendBox(COMPOUND_STRING("{STR_VAR_2}'s team is all {STR_VAR_3}-type POKéMON."));

    for (u32 i = 0; i < MONOTYPE_ADVICE_PICKS && advice[i].species != SPECIES_NONE; i++)
        strong += IsStrongAgainstGym(GetMoveType(GetItemTMHMMoveId(advice[i].tm)), gym);
    if (strong == 0) // said once for all of them; where the type's own moves do it, that first
    {
        BufferMonotypeCapitals(gStringVar1, gTypesInfo[type].name);
        AppendBox(IsStrongAgainstGym(type, gym)
            ? COMPOUND_STRING("Your {STR_VAR_1} moves are super effective already. These TMs aren't, but they hit well.")
            : COMPOUND_STRING("These TMs aren't super effective, but they hit well."));
    }
    for (u32 i = 0; i < MONOTYPE_ADVICE_PICKS && advice[i].species != SPECIES_NONE; i++)
    {
        enum Move move = GetItemTMHMMoveId(advice[i].tm);
        enum Species species = GetMonotypeWildForm(advice[i].species);
        bool32 named = FALSE;

        if (!CanLearnTeachableMove(species, move))
            species = advice[i].species; // a team far above the Gym meets a form the table did not reckon with
        CopyAdvisedName(gStringVar1, species);
        GetMapNameGeneric(gStringVar2, Overworld_GetMapHeaderByGroupAndId(advice[i].map >> 8, advice[i].map & 0xFF)->regionMapSectionId);
        BufferMonotypeCapitals(gStringVar3, GetMoveName(move));
        AppendBox(advice[i].water
            ? COMPOUND_STRING("{STR_VAR_1} from {STR_VAR_2}'s water can learn {STR_VAR_3}.")
            : COMPOUND_STRING("{STR_VAR_1} from {STR_VAR_2} can learn {STR_VAR_3}."));
        if (strong != 0 && !IsStrongAgainstGym(GetMoveType(move), gym))
            AppendBox(COMPOUND_STRING("This one isn't super effective, but it hits well."));
        for (u32 j = 0; j < i; j++)
            named |= advice[j].tm == advice[i].tm;
        tms += !named;
    }
    count = tms == 1 ? COMPOUND_STRING("that TM") : tms == 2 ? COMPOUND_STRING("both TMs") : COMPOUND_STRING("all three TMs");
    StringCopy(gStringVar1, count);
    AppendBox(gSpecialVar_0x8004 == MONOTYPE_MEMORY_BRAWLY // Dewford has no Mart; Petalburg's is the nearest to MR. BRINEY's cottage
        ? COMPOUND_STRING("DEWFORD has no POKé MART. The one in PETALBURG sells {STR_VAR_1}.")
        : COMPOUND_STRING("The POKé MART sells {STR_VAR_1}."));
    AppendBox(COMPOUND_STRING("It won't win the BADGE for you, but it evens the odds. Good luck!"));
    AppendNewBattleItem(CountBadges());
}

// Special (VAR_0x8004: the Leader): the advice for this Gym is heard.
void SetMonotypeGymAdviceHeard(void)
{
    SetMonotypeGymTip(gSpecialVar_0x8004, TRUE);
}

// Special: Steven's thanks for the letter, VAR_0x8005: a TM of the player's own type, picked like the Gym TMs
// (Smart Strike was of no use to most types). VAR_0x8006 its move.
void BufferMonotypeStevenTm(void)
{
    u32 type = VarGet(VAR_MONOTYPE);

    gSpecialVar_0x8005 = type < NUMBER_OF_MON_TYPES && sStevenTms[type][0] != ITEM_NONE ? GetTeachableTm(sStevenTms[type]) : ITEM_TM_SMART_STRIKE;
    gSpecialVar_0x8006 = GetItemTMHMMoveId(gSpecialVar_0x8005);
}

// Special (VAR_0x8004: the Leader): the TM for this Gym is handed over (after a loss).
void SetMonotypeGymTipGiven(void)
{
    SetMonotypeGymTip(gSpecialVar_0x8004, FALSE);
}

// For the tests: the mentor's gift in each scene.
u32 GetMonotypeMentorGift(u32 type, u32 scene)
{
    return sMentors[type].gifts[scene];
}

// A place's name, and the Route it is on if the region map doesn't show the place itself: "MT. PYRE (on ROUTE 122)"
// (a new player looks for Mt. Pyre on the map and finds none). `line` goes between the two.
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

// Where on a long road or in a town the guardian stands, for the quest log (on ROUTE 119 players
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

// The quest log's next step inside the POKéMON LEAGUE (it still said "cross VICTORY ROAD" there).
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

// Special, for the mentor's phone call about a trial (as the badges open one, GetMonotypeTrialBadges, or when one trial ends with the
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

#include "data/quests.h"

const u8 *GetMonotypeMentorName(u32 type)
{
    return sMentors[type].name;
}

const u8 *GetMonotypeMentorMegaLine(u32 type, bool32 after)
{
    return sMentors[type].mega[after != FALSE];
}

enum { QUEST_HIDDEN, QUEST_OPEN, QUEST_DONE, QUEST_READY }; // ready: a reward is waiting

// The quest log's Mentor entry: the next meeting, always with who, where, when and what for (the owner, Dec 28: "he will
// look for you again" said nothing). In the order they come: a talk that waits now (a scene, then the advice before the
// next Gym), then the one the next Badge, trial or story step brings. Fills STR_VAR_1 to 3. `visit` stays NULL if no
// talk waits that hands over a Mega Stone; else it gets what to add while one is owed ("": the text says "gift" already).
static const u8 *GetMentorMeeting(u32 type, u32 badges, u32 *state, const u8 **visit)
{
    static const u8 *const sReasons[MENTOR_SCENES] =
    {
        NULL, COMPOUND_STRING("They have news of your rival, and a\lgift."),
        COMPOUND_STRING("Your rival is on ROUTE 110: advice\land a gift."), COMPOUND_STRING("Your rival is on ROUTE 119: advice\land a gift."),
        COMPOUND_STRING("Your rival is in town: advice and a\lgift."), COMPOUND_STRING("A send-off before the LEAGUE, and a\lgift."),
    };
    static const u8 *const sGymTowns[] =
    {
        COMPOUND_STRING("RUSTBORO CITY"), COMPOUND_STRING("DEWFORD TOWN"), COMPOUND_STRING("MAUVILLE CITY"), COMPOUND_STRING("LAVARIDGE TOWN"),
        COMPOUND_STRING("PETALBURG CITY"), COMPOUND_STRING("FORTREE CITY"), COMPOUND_STRING("MOSSDEEP CITY"), COMPOUND_STRING("SOOTOPOLIS CITY"),
    };
    _Static_assert(ARRAY_COUNT(sGymTowns) == NUM_BADGES, "a row for every Gym"); // in a function STATIC_ASSERT warns
    u32 scene = GetNextMentorScene(badges), gym = GetWaitingGymAdvice(), trials = VarGet(VAR_MONOTYPE_TRIALS);
    bool32 beforeJuan = badges == GetMonotypeBadgesWith(MONOTYPE_MEMORY_TATE_AND_LIZA), callsNext = FALSE;

    *visit = NULL;
    *state = QUEST_OPEN;
    StringCopy(gStringVar1, sMentors[type].name);
    if (FlagGet(FLAG_SYS_GAME_CLEAR) && !FlagGet(FLAG_MENTOR_SAID_GOODBYE))
        return COMPOUND_STRING("{STR_VAR_1} waits in LITTLEROOT\nTOWN, between the two houses, to\lsay goodbye to the CHAMPION.");
    // A talk that waits now.
    if (scene < MENTOR_SCENES && badges >= GetSceneBadges(scene))
    {
        StringCopy(gStringVar2, sMentorTowns[scene]);
        *visit = COMPOUND_STRING(""); // every reason below says "gift"
        if (VarGet(VAR_MONOTYPE_MENTOR) == 0) // not met yet: who they are, as PROF. BIRCH told it in the LAB
        {
            *visit = COMPOUND_STRING("\pAdvice waits there, and a gift.");
            BufferMonotypeCapitals(gStringVar3, gTypesInfo[type].name);
            return COMPOUND_STRING("{STR_VAR_1} has trained {STR_VAR_3}\nPOKéMON for a lifetime.\lPROF. BIRCH's friend waits in\l{STR_VAR_2}'s\lPOKéMON CENTER.");
        }
        StringCopy(gStringVar3, IsMentorFightWon(scene) ? COMPOUND_STRING("A gift.") : sReasons[scene]);
        return COMPOUND_STRING("{STR_VAR_1} is waiting for you.\nPOKéMON CENTER, {STR_VAR_2}.\l{STR_VAR_3}");
    }
    // The shore, while the two legendary Pokémon clash over the city; before it, what leads there.
    if (beforeJuan && !FlagGet(FLAG_KYOGRE_ESCAPED_SEAFLOOR_CAVERN))
        return COMPOUND_STRING("{STR_VAR_1} will be on SOOTOPOLIS\nCITY's east shore, to help you there.\lFirst follow TEAM AQUA into the\lSEAFLOOR CAVERN.");
    if (beforeJuan && !FlagGet(FLAG_HIDE_SOOTOPOLIS_CITY_LEADERS))
        return COMPOUND_STRING("{STR_VAR_1} is on SOOTOPOLIS CITY's\neast shore with four GYM LEADERS.\lHear what they make of the storm.");
    if (gym < NUM_BADGES)
    {
        StringCopy(gStringVar2, sGymTowns[gym]);
        StringCopy(gStringVar3, sGymLeaders[gym]);
        *visit = COMPOUND_STRING("\pAnd a gift.");
        return COMPOUND_STRING("{STR_VAR_1} is waiting for you.\nPOKéMON CENTER, {STR_VAR_2}.\lAdvice before {STR_VAR_3}:\lwhat to catch, and which TMs to buy.");
    }
    if (IsMonotypeMegaPracticeDue()) // declined after the second trial
    {
        *visit = COMPOUND_STRING("\pAnd a gift.");
        return COMPOUND_STRING("{STR_VAR_1} still has a practice fight\nfor you, with MEGA EVOLUTION. Talk\lto them in the TOTEM DEN, in the\lwoods on ROUTE 118.");
    }
    if (badges >= GetMonotypeTrialBadges(1) && trials < 2)
        return COMPOUND_STRING("{STR_VAR_1} comes to you right after\nyour second trial, for a practice\lfight with MEGA EVOLUTION.");
    // What the next Badge brings.
    if (badges < NUM_BADGES && scene < MENTOR_SCENES)
    {
        StringCopy(gStringVar3, sGymLeaders[GetFirstMissingBadge()]); // not by the count: WATTSON can fall before BRAWLY
        for (u32 i = 0; i < MONOTYPE_TRIALS; i++)
            callsNext |= badges + 1 == GetMonotypeTrialBadges(i);
        if (callsNext)
            return COMPOUND_STRING("{STR_VAR_1} will phone you once you\nhave {STR_VAR_3}'s BADGE,\lto say where your next trial waits.");
        if (badges + 1 < GetSceneBadges(scene)) // that Badge brings no scene: the advice before the Gym after it
        {
            StringCopy(gStringVar2, sGymTowns[badges + 1]);
            StringAppend(gStringVar2, COMPOUND_STRING("'s\lPOKéMON CENTER, with advice\lbefore "));
            StringAppend(gStringVar2, sGymLeaders[badges + 1]);
            return COMPOUND_STRING("Next, once you have {STR_VAR_3}'s\nBADGE: {STR_VAR_1} in {STR_VAR_2}.");
        }
        StringCopy(gStringVar2, sMentorTowns[scene]);
        return COMPOUND_STRING("Next, once you have {STR_VAR_3}'s\nBADGE: {STR_VAR_1} in\l{STR_VAR_2}'s\lPOKéMON CENTER, with advice for\lyour rival's fight and a gift.");
    }
    if (!FlagGet(FLAG_MENTOR_SAID_GOODBYE))
        return COMPOUND_STRING("{STR_VAR_1} will be in LITTLEROOT\nTOWN, between the two houses, once\lyou are the CHAMPION: to say goodbye.");
    *state = QUEST_DONE;
    return COMPOUND_STRING("{STR_VAR_1} has taught you\neverything. The rest is up to you.");
}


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

// Special: TRUE if Prof. Birch owes a Pokédex reward, with the item in VAR_0x8008, how many in VAR_0x8009,
// the number of kinds it is for in STR_VAR_1 and the number caught, as the quest log counts it, in STR_VAR_2.
bool8 BufferMonotypeDexReward(void)
{
    u32 given = VarGet(VAR_MONOTYPE_DEX_REWARDS), caught = GetNationalPokedexCount(FLAG_GET_CAUGHT);

    if (given >= ARRAY_COUNT(sDexRewards) || caught < (given + 1) * DEX_REWARD_STEP)
        return FALSE;
    gSpecialVar_0x8008 = sDexRewards[given].item;
    gSpecialVar_0x8009 = sDexRewards[given].count;
    ConvertIntToDecimalStringN(gStringVar1, (given + 1) * DEX_REWARD_STEP, STR_CONV_MODE_LEFT_ALIGN, 3);
    ConvertIntToDecimalStringN(gStringVar2, caught, STR_CONV_MODE_LEFT_ALIGN, 4);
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

// Its rooms, not the underwater one with the submarine.
static bool32 IsInSeafloorCavern(void)
{
    return gMapHeader.regionMapSectionId == MAPSEC_SEAFLOOR_CAVERN;
}

// Badge 8 is not the last step: three legendary spots and four rematches open Victory Road. FALSE once both are done.
static bool32 BufferGateStep(void)
{
    u8 *end;

    if (FlagGet(FLAG_LEAGUE_GATE_OPEN)
     || (CountMonotypeSpots() >= MONOTYPE_LEAGUE_SPOTS && CountMonotypeGymRematches() >= MONOTYPE_LEAGUE_REMATCHES))
        return FALSE;
    ConvertIntToDecimalStringN(gStringVar2, CountMonotypeSpots(), STR_CONV_MODE_LEFT_ALIGN, 1);
    ConvertIntToDecimalStringN(gStringVar3, CountMonotypeGymRematches(), STR_CONV_MODE_LEFT_ALIGN, 1);
    // What to do, where to read more, and which Leaders are left (players did not know what came next).
    end = StringExpandPlaceholders(gStringVar4, COMPOUND_STRING("VICTORY ROAD opens once you have\nfaced 3 legendary POKéMON and\lbeaten 4 GYM LEADERS again."));
    if (CountMonotypeSpots() < MONOTYPE_LEAGUE_SPOTS)
        end = StringExpandPlaceholders(end, COMPOUND_STRING("\lLegends faced: {STR_VAR_2} of 3. Press\lDOWN for LEGENDS: it says where\lthey wait."));
    else
        end = StringExpandPlaceholders(end, COMPOUND_STRING("\lLegends faced: {STR_VAR_2}. That is enough."));
    if (CountMonotypeGymRematches() < MONOTYPE_LEAGUE_REMATCHES)
    {
        static const u8 *const sLeaders[] = {COMPOUND_STRING("ROXANNE"), COMPOUND_STRING("BRAWLY"), COMPOUND_STRING("WATTSON"), COMPOUND_STRING("FLANNERY"),
                                             COMPOUND_STRING("NORMAN"), COMPOUND_STRING("WINONA"), COMPOUND_STRING("TATE and LIZA"), COMPOUND_STRING("JUAN")};
        _Static_assert(ARRAY_COUNT(sLeaders) == NUM_BADGES, "a row for every Gym"); // in a function STATIC_ASSERT warns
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
    return TRUE;
}

static bool32 StoryStepDone(const struct StoryStep *step)
{
    switch (step->when)
    {
    case STEP_GIFT_WAITING:
        if (!IsMonotypeGiftWaiting())
            return TRUE;
        break;
    case STEP_IN_CAVERN:
        if (!IsInSeafloorCavern())
            return TRUE;
        break;
    case STEP_TRIALS:
        if (VarGet(VAR_MONOTYPE) == TYPE_NONE)
            return TRUE;
        break;
    case STEP_REMATCHES:
        return CountMonotypeGymRematches() >= NUM_BADGES;
    case STEP_SPOTS:
        return CountMonotypeSpots() >= MONOTYPE_SPOTS;
    }
    return step->done >= VARS_START ? VarGet(step->done) >= step->value : FlagGet(step->done);
}

// The first step of these Badges that is not done, into gStringVar4 (data/quests.h, sStorySteps). Returns the entry's state.
static u32 BufferStoryStep(u32 badges)
{
    const struct StoryStep *step = sStorySteps;
    u32 map, species;

    // Every group of rows ends on one that holds as long as the group is asked for: its Badge, or nothing at all.
    while (step->badges != badges || StoryStepDone(step))
        step++;
    if (step->when == STEP_TRIALS)
        BufferMonotypeTrialsLeft();
    else if (step->when == STEP_REMATCHES || step->when == STEP_SPOTS)
        ConvertIntToDecimalStringN(gStringVar2, step->when == STEP_SPOTS ? CountMonotypeSpots() : CountMonotypeGymRematches(), STR_CONV_MODE_LEFT_ALIGN, 1);
    StringExpandPlaceholders(gStringVar4, step->text);
    if (step->when == STEP_TRIALS && GetMonotypeOpenTrial(&map, &species))
    {
        AppendTrialSpot(map);
        if (map == MAP_NEW_MAUVILLE_INSIDE && !CheckBagHasItem(ITEM_BASEMENT_KEY, 1))
            StringAppend(gStringVar4, COMPOUND_STRING("\pWATTSON in MAUVILLE CITY has the\nkey to that place."));
    }
    return step->when == STEP_ALWAYS && step->done == 0 ? QUEST_DONE : QUEST_OPEN;
}

enum { MOVE_WORKS, MOVE_NEXT, MOVE_LATER };

// Which Badge unlocks a field move, from 1: its number on the road.
static u32 FieldMoveBadge(u32 i)
{
    return gFieldMoveInfo[sFieldMoveHms[i].fieldMove].arg + 1;
}

static u32 FieldMoveStatus(u32 i, u32 nextBadge)
{
    if (IsFieldMoveUnlocked(sFieldMoveHms[i].fieldMove))
        return MOVE_WORKS;
    return FieldMoveBadge(i) == nextBadge ? MOVE_NEXT : MOVE_LATER;
}

// "CUT, FLASH", or "SURF (BADGE 5), DIVE (7)" for the later ones; `perLine` to a line.
static u8 *AppendFieldMoves(u8 *end, u32 status, u32 nextBadge, u32 perLine)
{
    u32 named = 0;

    for (u32 i = 0; i < ARRAY_COUNT(sFieldMoveHms); i++)
    {
        if (FieldMoveStatus(i, nextBadge) != status)
            continue;
        if (named != 0)
            end = StringCopy(end, named % perLine == 0 ? COMPOUND_STRING(",\l") : COMPOUND_STRING(", "));
        BufferMonotypeCapitals(end, GetMoveName(FieldMove_GetMoveId(sFieldMoveHms[i].fieldMove)));
        end += StringLength(end);
        if (status == MOVE_LATER)
        {
            end = StringCopy(end, named == 0 ? COMPOUND_STRING(" (BADGE ") : COMPOUND_STRING(" ("));
            end = ConvertIntToDecimalStringN(end, FieldMoveBadge(i), STR_CONV_MODE_LEFT_ALIGN, 1);
            end = StringCopy(end, COMPOUND_STRING(")"));
        }
        named++;
    }
    return StringCopy(end, COMPOUND_STRING("."));
}

// The next Badge's field moves, what works already, where the HMs within reach are handed over, and what comes later.
static u32 BufferFieldMovesEntry(void)
{
    u32 nextBadge = 0, count[3] = {0}, toCollect = 0, i;
    u8 *end = gStringVar4;

    for (i = ARRAY_COUNT(sFieldMoveHms); i-- > 0;)
    {
        if (!IsFieldMoveUnlocked(sFieldMoveHms[i].fieldMove))
            nextBadge = FieldMoveBadge(i);
    }
    for (i = 0; i < ARRAY_COUNT(sFieldMoveHms); i++)
        count[FieldMoveStatus(i, nextBadge)]++;
    if (count[MOVE_NEXT] != 0)
    {
        ConvertIntToDecimalStringN(gStringVar2, nextBadge, STR_CONV_MODE_LEFT_ALIGN, 1);
        end = StringExpandPlaceholders(end, COMPOUND_STRING("Next, with BADGE {STR_VAR_2}: "));
        end = AppendFieldMoves(end, MOVE_NEXT, nextBadge, 4);
        end = StringCopy(end, COMPOUND_STRING("\nThe BADGE alone is enough: any of\lyour POKéMON can do it, and none has\lto learn it."));
        if (count[MOVE_WORKS] != 0)
            end = AppendFieldMoves(StringCopy(end, COMPOUND_STRING("\pWorking now:\n")), MOVE_WORKS, nextBadge, 4);
    }
    else
    {
        end = StringCopy(end, COMPOUND_STRING("Your BADGES unlock every field move.\nThey alone are enough: any of your\lPOKéMON can do them, and none has to\llearn them. DIG works like that too\lnow."));
    }
    for (i = 0; i < ARRAY_COUNT(sFieldMoveHms); i++)
    {
        if (FieldMoveStatus(i, nextBadge) == MOVE_LATER || FlagGet(sFieldMoveHms[i].received))
            continue;
        if (toCollect++ == 0)
            end = StringCopy(end, COMPOUND_STRING("\pHMs to collect, for use in battle\nonly:"));
        end = StringCopy(end, sFieldMoveHms[i].where);
    }
    if (count[MOVE_LATER] != 0)
        end = AppendFieldMoves(StringCopy(end, COMPOUND_STRING("\pLater:\n")), MOVE_LATER, nextBadge, 2);
    return count[MOVE_WORKS] == ARRAY_COUNT(sFieldMoveHms) && toCollect == 0 ? QUEST_DONE : QUEST_OPEN;
}

// The entry's title goes to gStringVar1 and what to do next to gStringVar4.
u32 BufferMonotypeQuestEntry(u32 quest)
{
    u32 type = VarGet(VAR_MONOTYPE), badges = CountBadges(), state = QUEST_OPEN;
    u32 trials = VarGet(VAR_MONOTYPE_TRIALS), map, species;
    const struct SideQuest *side;
    const u8 *text, *visit;
    u8 *end;
    bool32 owed;

    switch (quest)
    {
    case QUEST_STORY:
        // The first Badge missing, not the count: a player can beat WATTSON before BRAWLY.
        badges = GetFirstMissingBadge();
        if (FlagGet(FLAG_SYS_GAME_CLEAR))
            badges = STEP_AFTER_CREDITS;
        // The LEAGUE's rooms, and before VICTORY ROAD the three legendary spots and four rematches, write their own text.
        if (badges < NUM_BADGES || !(BufferLeagueStep() || (badges == NUM_BADGES && type != TYPE_NONE && BufferGateStep())))
            state = BufferStoryStep(badges);
        StringCopy(gStringVar1, COMPOUND_STRING("Next Step"));
        return state;
    case QUEST_FIELD_MOVES:
        StringCopy(gStringVar1, COMPOUND_STRING("Field Moves"));
        return BufferFieldMovesEntry();
    case QUEST_MENTOR:
        if (type >= NUMBER_OF_MON_TYPES || sMentors[type].name == NULL)
            return QUEST_HIDDEN;
        text = GetMentorMeeting(type, badges, &state, &visit);
        owed = IsMonotypePowerUpOwed();
        end = gStringVar4;
        *end = EOS;
        if (owed && visit == NULL) // the mentor in the Den hands it over at any time: said first, on the first page
            end = StringExpandPlaceholders(end, COMPOUND_STRING("A gift waits: see {STR_VAR_1} in\nthe TOTEM DEN, on ROUTE 118.\p"));
        StringExpandPlaceholders(end, text);
        if (owed && visit != NULL)
            StringAppend(gStringVar4, visit);
        StringCopy(gStringVar1, COMPOUND_STRING("Mentor "));
        StringAppend(gStringVar1, sMentors[type].name);
        TitleCase(gStringVar1);
        return state;
    case QUEST_TRIALS:
        // Not listed until the first trial opens: the mentor phones then, and nobody speaks of trials before (TXT-031).
        if (type >= NUMBER_OF_MON_TYPES || sMentors[type].name == NULL
         || (trials == 0 && !GetMonotypeOpenTrial(&map, &species)))
            return QUEST_HIDDEN;
        StringCopy(gStringVar1, COMPOUND_STRING("Three Trials"));
        if (trials >= 3)
        {
            state = QUEST_DONE;
            text = COMPOUND_STRING("You passed all three trials.\nThe SKY PILLAR will answer you.");
            // after the scene it waits behind the cracked floors (no run of the agents' got there)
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
            // the door is locked and nothing else points to him (two runs waited at it)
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
        // Hints, not a walkthrough, and only for the spots still open.
        ConvertIntToDecimalStringN(gStringVar2, CountMonotypeSpots(), STR_CONV_MODE_LEFT_ALIGN, 1);
        // The same count as Next Step's: three of the six are needed (two "of" counts side by side read like a mistake).
        if (CountMonotypeSpots() < MONOTYPE_LEAGUE_SPOTS)
            StringExpandPlaceholders(gStringVar4, COMPOUND_STRING("Legends faced: {STR_VAR_2} of 3. There are\nsix, and any three will do. Those\lstill waiting:"));
        else
            StringExpandPlaceholders(gStringVar4, COMPOUND_STRING("Legends faced: {STR_VAR_2}. That is enough.\nThose still waiting:"));
        if (!IsMonotypeSpotCleared(MONOTYPE_SPOT_CAVE_OF_ORIGIN))
            StringAppend(gStringVar4, COMPOUND_STRING("\lOne rests in the CAVE OF ORIGIN in\lSOOTOPOLIS CITY."));
        if (!IsMonotypeSpotCleared(MONOTYPE_SPOT_TERRA_CAVE) || !IsMonotypeSpotCleared(MONOTYPE_SPOT_MARINE_CAVE))
            StringAppend(gStringVar4, COMPOUND_STRING("\lCaves that only storms reveal hide\ltwo. Ask the scientist upstairs in\lthe WEATHER INSTITUTE on ROUTE 119\lwhere the storm is. At sea, DIVE at\lthe dark patch."));
        if (VarGet(VAR_ABNORMAL_WEATHER_LOCATION) == ABNORMAL_WEATHER_ROUTE_115_EAST && !IsMonotypeSpotCleared(MONOTYPE_SPOT_TERRA_CAVE))
            StringAppend(gStringVar4, COMPOUND_STRING("\lThe one on ROUTE 115 lies above a\lmuddy slope: take the MACH BIKE."));
        if (!IsMonotypeSpotCleared(MONOTYPE_SPOT_DESERT_RUINS) || !IsMonotypeSpotCleared(MONOTYPE_SPOT_ISLAND_CAVE)
         || !IsMonotypeSpotCleared(MONOTYPE_SPOT_ANCIENT_TOMB))
        {
            StringAppend(gStringVar4, COMPOUND_STRING("\lSealed ruins hide others."));
            // Their doors are shut rock with no message, and the way to open them is a long one.
            if (!FlagGet(FLAG_REGI_DOORS_OPENED))
                StringAppend(gStringVar4, COMPOUND_STRING(" Their\ldoors stay shut until you DIVE in\lthe calm water amid the currents\lin ROUTE 134's south-east, swim to\lthe far end and come up by the\ldots. Use DIG at the far wall,\lthen, with two POKéMON, read the\lback wall of the room beyond."));
        }
        if (!IsMonotypeSpotCleared(MONOTYPE_SPOT_DESERT_RUINS))
            StringAppend(gStringVar4, COMPOUND_STRING("\lOne sleeps in the DESERT RUINS on\lROUTE 111."));
        if (!IsMonotypeSpotCleared(MONOTYPE_SPOT_ISLAND_CAVE))
            StringAppend(gStringVar4, COMPOUND_STRING("\lOne sleeps in the ISLAND CAVE on\lROUTE 105."));
        if (!IsMonotypeSpotCleared(MONOTYPE_SPOT_ANCIENT_TOMB))
            StringAppend(gStringVar4, COMPOUND_STRING("\lOne sleeps in the ANCIENT TOMB on\lROUTE 120."));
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
            text = COMPOUND_STRING("A totem POKéMON of your type waits\nat the TOTEM DEN, in the woods on\lROUTE 118, just east of MAUVILLE\lCITY. Beat it or catch it for a\lreward. Your mentor there trains a\lstat for a BOTTLE CAP.");
        }
        break;
    default:
        if (quest >= QUEST_SIDE_END)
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

            if (move != MOVE_NONE && GetMovePower(move) > 1 && MonotypeShownMoveType(&gParties[B_TRAINER_PLAYER][i], move) != type)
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
