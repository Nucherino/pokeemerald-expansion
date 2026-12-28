// The quest log's texts: the story goal by Badges held, the mentor's town by the scene, and the side quests with
// their flags (indexed by QUEST_* - QUEST_SIDE, constants/monotype_quests.h).
// No script reads or writes this file (the players' tools find the story goals in the built ROM).

// --- The quest log (QUESTS in the start menu; data/scripts/monotype_quests.inc lists the entries) ---
// Story goal and mentor are always there, the trials from the first one on. A side quest is added when its NPC asks (`startquest` in their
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
