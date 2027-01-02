// The quest log's texts: the story's steps, the field moves' HMs, the mentor's town by the scene, and the side quests
// with their flags (indexed by QUEST_* - QUEST_SIDE, constants/monotype_quests.h).
// No script reads or writes this file (the players' tools read the story's steps in the built ROM).

// --- The quest log (QUESTS in the start menu; data/scripts/monotype_quests.inc lists the entries) ---
// Story, mentor and field moves are always there, the trials from the first one on. A side quest is added when its NPC asks (`startquest` in their
// script sets its start flag and says so), and is done when the game's own flag for the reward is set.
// Titles are written like item names; the texts follow the dialogue's style (names in capitals).

// The story, step by step: Next Step shows the first row of the first Badge missing (STEP_AFTER_CREDITS: the League is
// won) that is not done. A row is done when its flag is set or its variable has reached the value; `when` says what else
// hides it or fills its text (StoryStepDone, mentor.c). One row for each thing the player has to do, with the place and
// the way there. The last row is never done. The players' tools read the table from the ROM (agents/mcp/play/story.py).
enum
{
    STEP_ALWAYS,
    STEP_GIFT_WAITING, // only while Petalburg's aide has a gift (IsMonotypeGiftWaiting)
    STEP_IN_CAVERN,    // only inside the Seafloor Cavern
    STEP_TRIALS,       // where the next trial is
    STEP_REMATCHES,    // done with eight Gym rematches won; {STR_VAR_2} counts them
    STEP_SPOTS,        // done with all six legendary spots faced; {STR_VAR_2} counts them
};

#define STEP_AFTER_CREDITS (NUM_BADGES + 1)

static const struct StoryStep
{
    u8 badges; // the first Badge missing, by its place on the road (enum BadgePlace); NUM_BADGES: none is
    u8 when;
    u16 done; // a flag, or a variable that has to reach `value`; 0: `when` knows, or never
    u16 value;
    const u8 *text;
} sStorySteps[] =
{
    {BADGE_STONE, STEP_ALWAYS, FLAG_DEFEATED_RIVAL_ROUTE103, 0,
     COMPOUND_STRING("Meet PROF. BIRCH's child on ROUTE\n103. Go north from LITTLEROOT TOWN:\lROUTE 101, OLDALE TOWN, then ROUTE\l103.")},
    {BADGE_STONE, STEP_ALWAYS, FLAG_SYS_POKEDEX_GET, 0,
     COMPOUND_STRING("Go back to PROF. BIRCH in his LAB\nin LITTLEROOT TOWN, south of OLDALE\lTOWN. He has something for you.")},
    // a boy walks you back from the west exit until you have been in (all seven runs of Dec 23 were lost here)
    {BADGE_STONE, STEP_ALWAYS, VAR_PETALBURG_CITY_STATE, 1,
     COMPOUND_STRING("Your father runs PETALBURG's GYM.\nFrom OLDALE TOWN take ROUTE 102\lwest. Go in and see him before you\lleave for ROUTE 104.")},
    {BADGE_STONE, STEP_GIFT_WAITING, FLAG_VISITED_RUSTBORO_CITY, 0,
     COMPOUND_STRING("PROF. BIRCH's aide in PETALBURG's\nPOKéMON CENTER has a free POKéMON\lfor you. Then go west to ROUTE 104\land north through PETALBURG WOODS\lto RUSTBORO CITY.")},
    {BADGE_STONE, STEP_ALWAYS, FLAG_VISITED_RUSTBORO_CITY, 0,
     COMPOUND_STRING("Go to RUSTBORO CITY: west from\nPETALBURG CITY to ROUTE 104, then\lnorth through PETALBURG WOODS.")},
    {BADGE_STONE, STEP_GIFT_WAITING, FLAG_BADGE01_GET, 0,
     COMPOUND_STRING("Earn your first BADGE.\nROXANNE's GYM is in RUSTBORO CITY.\lBefore that, see the PROFESSOR's aide\lin PETALBURG's POKéMON CENTER. He\lhas a free POKéMON for you.")},
    {BADGE_STONE, STEP_ALWAYS, FLAG_BADGE01_GET, 0,
     COMPOUND_STRING("Earn your first BADGE.\nROXANNE's GYM is in RUSTBORO CITY.")},

    // MR. BRINEY is at home only after DEVON's errand, which starts on the street just west of ROXANNE's GYM (players
    // went to his empty cottage). "Walk by the GYM", not "walk east": the way to ROUTE 116 need not cross that street.
    {BADGE_KNUCKLE, STEP_ALWAYS, VAR_RUSTBORO_CITY_STATE, 2,
     COMPOUND_STRING("There is trouble in RUSTBORO CITY.\nWalk by ROXANNE's GYM before you\lset off for DEWFORD TOWN.")},
    // MR. BRINEY sails only after this (a run waited at his boat for half an hour)
    {BADGE_KNUCKLE, STEP_ALWAYS, FLAG_RECOVERED_DEVON_GOODS, 0,
     COMPOUND_STRING("TEAM AQUA stole DEVON's GOODS.\nThe thief ran east along ROUTE 116,\linto RUSTURF TUNNEL.")},
    {BADGE_KNUCKLE, STEP_ALWAYS, FLAG_RECEIVED_POKENAV, 0,
     COMPOUND_STRING("Take DEVON's GOODS back to their\nworker, outside in RUSTBORO's\lnorth-east. MR. STONE of DEVON\lCORP. knows a sailor who goes to\lDEWFORD TOWN.")},
    {BADGE_KNUCKLE, STEP_ALWAYS, FLAG_VISITED_DEWFORD_TOWN, 0,
     COMPOUND_STRING("MR. BRINEY will sail you to DEWFORD\nTOWN, where BRAWLY's GYM is. His\lcottage is by the sea on ROUTE 104,\lsouth of PETALBURG WOODS.")},
    {BADGE_KNUCKLE, STEP_ALWAYS, FLAG_BADGE02_GET, 0,
     COMPOUND_STRING("Earn your second BADGE.\nBRAWLY's GYM is in DEWFORD TOWN.")},

    // Hints, not a walkthrough: agent runs lost hours at Slateport and on the way to Lavaridge.
    // until then MR. BRINEY doesn't sail to SLATEPORT
    {BADGE_DYNAMO, STEP_ALWAYS, FLAG_DELIVERED_STEVEN_LETTER, 0,
     COMPOUND_STRING("MR. STONE's LETTER is for STEVEN.\nHe is deep in GRANITE CAVE, on\lROUTE 106 north of DEWFORD TOWN.")},
    {BADGE_DYNAMO, STEP_ALWAYS, FLAG_VISITED_SLATEPORT_CITY, 0,
     COMPOUND_STRING("MR. BRINEY sails to SLATEPORT CITY\nnow. Ask him at DEWFORD's pier,\lthen walk north from the beach\lwhere you land.")},
    // Two steps (15 of 18 games asked for help here): until DOCK has spoken a line of grunts bars the MUSEUM.
    {BADGE_DYNAMO, STEP_ALWAYS, FLAG_DOCK_REJECTED_DEVON_GOODS, 0,
     COMPOUND_STRING("DEVON's GOODS are for CAPT. STERN.\nAsk DOCK where he is, in STERN's\lSHIPYARD in SLATEPORT CITY.")},
    {BADGE_DYNAMO, STEP_ALWAYS, FLAG_DELIVERED_DEVON_GOODS, 0,
     COMPOUND_STRING("CAPT. STERN is upstairs in\nSLATEPORT's OCEANIC MUSEUM. Bring\lhim DEVON's GOODS. TEAM AQUA blocks\lROUTE 110 until he has them.")},
    {BADGE_DYNAMO, STEP_ALWAYS, FLAG_VISITED_MAUVILLE_CITY, 0,
     COMPOUND_STRING("The way north is free. Follow ROUTE\n110 from SLATEPORT CITY to MAUVILLE\lCITY.")},
    // he and his uncle bar the door until he has had his battle
    {BADGE_DYNAMO, STEP_ALWAYS, FLAG_DEFEATED_WALLY_MAUVILLE, 0,
     COMPOUND_STRING("WALLY stands before the GYM's door\nin MAUVILLE CITY. Talk to him: he\lwants a battle before you go in.")},
    {BADGE_DYNAMO, STEP_ALWAYS, FLAG_BADGE03_GET, 0,
     COMPOUND_STRING("Earn your third BADGE.\nWATTSON's GYM is in MAUVILLE CITY.")},

    {BADGE_HEAT, STEP_ALWAYS, FLAG_VISITED_FALLARBOR_TOWN, 0,
     COMPOUND_STRING("TEAM MAGMA shuts the road to\nLAVARIDGE. Go round: ROUTE 111\lnorth of MAUVILLE (smash the\lrocks), ROUTE 112, FIERY PATH, then\lROUTE 113 west to FALLARBOR TOWN.")},
    {BADGE_HEAT, STEP_ALWAYS, FLAG_MET_ARCHIE_METEOR_FALLS, 0,
     COMPOUND_STRING("TEAM MAGMA went to METEOR FALLS.\nFollow them: west from FALLARBOR\lTOWN, then south down ROUTE 114.")},
    {BADGE_HEAT, STEP_ALWAYS, FLAG_DEFEATED_EVIL_TEAM_MT_CHIMNEY, 0,
     COMPOUND_STRING("TEAM MAGMA is on MT. CHIMNEY. Ride\nthe CABLE CAR on ROUTE 112 and stop\lthem. LAVARIDGE TOWN lies below.")},
    {BADGE_HEAT, STEP_ALWAYS, FLAG_VISITED_LAVARIDGE_TOWN, 0,
     COMPOUND_STRING("The way down MT. CHIMNEY is free.\nFollow JAGGED PASS from its top to\lROUTE 112, then go west to\lLAVARIDGE TOWN.")},
    {BADGE_HEAT, STEP_ALWAYS, FLAG_BADGE04_GET, 0,
     COMPOUND_STRING("Earn your fourth BADGE.\nFLANNERY's GYM is in LAVARIDGE.")},

    {BADGE_BALANCE, STEP_ALWAYS, FLAG_BADGE05_GET, 0,
     COMPOUND_STRING("Earn your fifth BADGE. Your father\nbattles you now. FLY back to\lPETALBURG CITY: any POKéMON can,\lwith your third BADGE.")},

    // their lookouts hold ROUTE 119's bridge until the INSTITUTE is cleared (a run lost two hours there)
    {BADGE_FEATHER, STEP_ALWAYS, FLAG_HIDE_ROUTE_119_TEAM_AQUA, 0,
     COMPOUND_STRING("TEAM AQUA holds the WEATHER\nINSTITUTE on ROUTE 119. SURF east\lover ROUTE 118 from MAUVILLE, then\lgo north. Their ADMIN SHELLY is on\lits top floor.")},
    {BADGE_FEATHER, STEP_ALWAYS, FLAG_VISITED_FORTREE_CITY, 0,
     COMPOUND_STRING("The bridge by the INSTITUTE is\nfree. Follow ROUTE 119 on north,\lthen east to FORTREE CITY.")},
    {BADGE_FEATHER, STEP_ALWAYS, FLAG_RECEIVED_DEVON_SCOPE, 0,
     COMPOUND_STRING("Something unseen blocks the GYM in\nFORTREE CITY. STEVEN, on ROUTE 120\least of the city, can help.")},
    {BADGE_FEATHER, STEP_ALWAYS, FLAG_KECLEON_FLED_FORTREE, 0,
     COMPOUND_STRING("Go back to FORTREE CITY. Walk up to\nthe unseen thing before the GYM and\luse STEVEN's DEVON SCOPE on it.")},
    {BADGE_FEATHER, STEP_ALWAYS, FLAG_BADGE06_GET, 0,
     COMPOUND_STRING("Earn your sixth BADGE.\nWINONA's GYM is in FORTREE CITY.")},

    {BADGE_MIND, STEP_ALWAYS, FLAG_RECEIVED_RED_OR_BLUE_ORB, 0,
     COMPOUND_STRING("The sea to MOSSDEEP is blocked.\nFirst climb MT. PYRE to its summit:\lROUTE 120 and ROUTE 121 from\lFORTREE CITY, then SURF south on\lROUTE 122.")},
    // The hideout before the HARBOR: its last floor starts CAPT. STERN's scene (a run waited at the HARBOR for hours).
    // "on its lowest floor": a run left after the first one (TXT-013)
    {BADGE_MIND, STEP_ALWAYS, FLAG_GROUDON_AWAKENED_MAGMA_HIDEOUT, 0,
     COMPOUND_STRING("The sea to MOSSDEEP is blocked.\nRide the CABLE CAR up MT. CHIMNEY\land walk down JAGGED PASS. Your\lMAGMA EMBLEM opens the hideout:\lstop MAXIE on its lowest floor.")},
    // the scene itself. (Stern's own flag is set only after the hideout: the log never moved on.)
    {BADGE_MIND, STEP_ALWAYS, FLAG_MET_TEAM_AQUA_HARBOR, 0,
     COMPOUND_STRING("The sea to MOSSDEEP is blocked.\nCAPT. STERN needs you at the\lHARBOR, the big building in the\lnorth-east of SLATEPORT CITY.")},
    {BADGE_MIND, STEP_ALWAYS, FLAG_TEAM_AQUA_ESCAPED_IN_SUBMARINE, 0,
     COMPOUND_STRING("TEAM AQUA's WAILMER bars the sea to\nMOSSDEEP until you beat their\lhideout, a cave in the north-east\lof LILYCOVE CITY. SURF there.")},
    {BADGE_MIND, STEP_ALWAYS, FLAG_VISITED_MOSSDEEP_CITY, 0,
     COMPOUND_STRING("The sea is open. SURF east from\nLILYCOVE CITY over ROUTE 124 to\lMOSSDEEP CITY.")},
    {BADGE_MIND, STEP_ALWAYS, FLAG_BADGE07_GET, 0,
     COMPOUND_STRING("Earn your seventh BADGE.\nThe twins' GYM is in MOSSDEEP CITY.")},

    // A grunt bars the cavern's door until both are done (Dec 23: four runs of four stood there, three for good).
    // The variable, not FLAG_DEFEATED_MAGMA_SPACE_CENTER: the rival's call soon after clears that flag again.
    {BADGE_RAIN, STEP_ALWAYS, VAR_MOSSDEEP_CITY_STATE, 3,
     COMPOUND_STRING("TEAM MAGMA is raiding the SPACE\nCENTER in MOSSDEEP CITY. STEVEN is\lupstairs. Join him against MAXIE.")},
    {BADGE_RAIN, STEP_ALWAYS, FLAG_RECEIVED_HM_DIVE, 0,
     COMPOUND_STRING("STEVEN has something for you at his\nhouse, in the north-west of\lMOSSDEEP CITY.")},
    {BADGE_RAIN, STEP_IN_CAVERN, FLAG_KYOGRE_ESCAPED_SEAFLOOR_CAVERN, 0,
     COMPOUND_STRING("ARCHIE is deep in this cave. Go on\nto its farthest room.")},
    // The dive ends in a small room with the stolen submarine and nothing else: nothing there says to come up.
    {BADGE_RAIN, STEP_ALWAYS, FLAG_KYOGRE_ESCAPED_SEAFLOOR_CAVERN, 0,
     COMPOUND_STRING("TEAM AQUA went under the sea. DIVE\non ROUTE 128, south of MOSSDEEP,\land come up beside the sunken sub:\lthe SEAFLOOR CAVERN is there.")},
    {BADGE_RAIN, STEP_ALWAYS, FLAG_VISITED_SOOTOPOLIS_CITY, 0,
     COMPOUND_STRING("The weather has gone mad over\nSOOTOPOLIS CITY. SURF to ROUTE 126,\lwest of ROUTE 127, and DIVE there:\lcome up inside the city.")},
    // The CAVE OF ORIGIN can't be entered until STEVEN has walked the player there.
    {BADGE_RAIN, STEP_ALWAYS, FLAG_STEVEN_GUIDES_TO_CAVE_OF_ORIGIN, 0,
     COMPOUND_STRING("Talk to STEVEN in SOOTOPOLIS CITY.\nHe takes you to the CAVE OF ORIGIN,\lwhere WALLACE is.")},
    {BADGE_RAIN, STEP_ALWAYS, FLAG_WALLACE_GOES_TO_SKY_PILLAR, 0,
     COMPOUND_STRING("Find WALLACE at the bottom of the\nCAVE OF ORIGIN, in the north of\lSOOTOPOLIS CITY.")},
    // the summit stays silent until the trials are done (Fire 2, Dec 17: two hours at the Gym door with 2 of 3), so where
    // the next one is, and how many are done (players looked for the trials for hours)
    {BADGE_RAIN, STEP_TRIALS, VAR_MONOTYPE_TRIALS, 3,
     COMPOUND_STRING("The SKY PILLAR answers only who has\npassed the THREE TRIALS: {STR_VAR_2} of 3.\pNext: {STR_VAR_3}")},
    {BADGE_RAIN, STEP_ALWAYS, VAR_SOOTOPOLIS_CITY_STATE, 4,
     COMPOUND_STRING("WALLACE waits at the SKY PILLAR.\nSURF south from ROUTE 128 to ROUTE\l129, then west over ROUTE 130 to\lROUTE 131: it stands in the north.")},
    {BADGE_RAIN, STEP_ALWAYS, VAR_SKY_PILLAR_STATE, 1,
     COMPOUND_STRING("Climb the SKY PILLAR on ROUTE 131,\neast of PACIFIDLOG TOWN, to its top.\lThen return to SOOTOPOLIS CITY.")},
    // The summit's scene ends the climb, but the clash goes on until the player is back in the city.
    {BADGE_RAIN, STEP_ALWAYS, VAR_SKY_PILLAR_STATE, 2,
     COMPOUND_STRING("The storm is not over. Go back to\nSOOTOPOLIS CITY.")},
    // the GYM's door opens once both have spoken (nothing in the scene says so)
    {BADGE_RAIN, STEP_ALWAYS, FLAG_SOOTOPOLIS_ARCHIE_MAXIE_LEAVE, 0,
     COMPOUND_STRING("The sky over SOOTOPOLIS is calm.\nMAXIE and ARCHIE stand by the GYM's\ldoor. Talk to them both.")},
    // he bars it until he has been spoken to
    {BADGE_RAIN, STEP_ALWAYS, FLAG_RECEIVED_HM_WATERFALL, 0,
     COMPOUND_STRING("WALLACE stands before the GYM's\ndoor in SOOTOPOLIS CITY. Talk to\lhim: he has something for you and\llets you in.")},
    {BADGE_RAIN, STEP_ALWAYS, FLAG_BADGE08_GET, 0,
     COMPOUND_STRING("Earn your last BADGE.\nJUAN's GYM is in SOOTOPOLIS CITY.")},

    // (before this one: BufferGateStep, the three legendary spots and four rematches)
    {NUM_BADGES, STEP_ALWAYS, FLAG_LEAGUE_GATE_OPEN, 0,
     COMPOUND_STRING("The official at VICTORY ROAD lets\nyou in now. SURF east on ROUTE 128,\lclimb the WATERFALL to EVER GRANDE\lCITY and talk to him.")},
    {NUM_BADGES, STEP_ALWAYS, FLAG_HIDE_EVER_GRANDE_CITY_RIVAL, 0,
     COMPOUND_STRING("Cross VICTORY ROAD in EVER GRANDE\nCITY. WALLY waits inside, and your\lrival at the far end, before the\lPOKéMON LEAGUE's door.")},
    {NUM_BADGES, STEP_ALWAYS, FLAG_SYS_GAME_CLEAR, 0,
     COMPOUND_STRING("Challenge the POKéMON LEAGUE in\nEVER GRANDE CITY. Its hall has a\lshop: stock up on REVIVES before\lyou go in.")},

    {STEP_AFTER_CREDITS, STEP_ALWAYS, FLAG_RECEIVED_SS_TICKET, 0,
     COMPOUND_STRING("You are the CHAMPION! Your father\nhas something for you at home in\lLITTLEROOT TOWN.")},
    {STEP_AFTER_CREDITS, STEP_ALWAYS, FLAG_MENTOR_SAID_GOODBYE, 0,
     COMPOUND_STRING("Your mentor has come to LITTLEROOT\nTOWN and stands between the two\lhouses. Say goodbye.")},
    {STEP_AFTER_CREDITS, STEP_ALWAYS, FLAG_BIRCH_CLOSED_STUDY, 0,
     COMPOUND_STRING("PROF. BIRCH's study is finished.\nTalk to him in his LAB in\lLITTLEROOT TOWN. Your rival is\lthere too and wants a rematch.")},
    {STEP_AFTER_CREDITS, STEP_ALWAYS, TRAINER_FLAGS_START + TRAINER_WALLY_VR_2, 0,
     COMPOUND_STRING("WALLY wants a rematch. He stands in\nVICTORY ROAD, just inside its exit\lto the POKéMON LEAGUE.")},
    {STEP_AFTER_CREDITS, STEP_REMATCHES, 0, 0,
     COMPOUND_STRING("The GYM LEADERS want rematches in\ntheir GYMS, each of them once a\lday. Beaten: {STR_VAR_2} of 8. Each win earns\la BOTTLE CAP.")},
    {STEP_AFTER_CREDITS, STEP_SPOTS, 0, 0,
     COMPOUND_STRING("Legendary POKéMON still wait.\nFaced: {STR_VAR_2} of 6. Press DOWN for\lLEGENDS: it says where.")},
    // as the trials' entry has it
    {STEP_AFTER_CREDITS, STEP_ALWAYS, FLAG_DEFEATED_RAYQUAZA, 0,
     COMPOUND_STRING("Your legendary POKéMON waits on\ntop of the SKY PILLAR. The cracked\lfloors there need a MACH BIKE at\lfull speed.")},
    {STEP_AFTER_CREDITS, STEP_ALWAYS, FLAG_DEFEATED_METEOR_FALLS_STEVEN, 0,
     COMPOUND_STRING("STEVEN trains in METEOR FALLS on\nROUTE 114. Climb the WATERFALL\lthere: a new cave has opened at its\ltop. He waits inside.")},
    // until he has spoken, neither HARBOR offers the BATTLE FRONTIER
    {STEP_AFTER_CREDITS, STEP_ALWAYS, FLAG_MET_SCOTT_ON_SS_TIDAL, 0,
     COMPOUND_STRING("Your S.S. TICKET is good for the\nferry. Board it at the HARBOR in\lSLATEPORT CITY and look for SCOTT\laboard.")},
    {STEP_AFTER_CREDITS, STEP_ALWAYS, FLAG_LANDMARK_BATTLE_FRONTIER, 0,
     COMPOUND_STRING("SCOTT invites you to the BATTLE\nFRONTIER. The ferry from SLATEPORT\lCITY or LILYCOVE CITY goes there.")},
    {STEP_AFTER_CREDITS, STEP_ALWAYS, 0, 0,
     COMPOUND_STRING("You have done it all, CHAMPION! The\nLEAGUE takes you on again, the GYM\lLEADERS and the TOTEM DEN once a\lday. PROF. BIRCH can start a new\lstudy with another type.")},
};

// Field Moves: in the order of the Badges that unlock them (gFieldMoveInfo), with who hands the HM over. The HM is only
// for teaching the move: the Badge alone lets any Pokémon use it in the field.
static const struct
{
    u8 fieldMove;
    u16 received;
    const u8 *where;
} sFieldMoveHms[] =
{
    {FIELD_MOVE_CUT, FLAG_RECEIVED_HM_CUT,
     COMPOUND_STRING("\pCUT: in the CUTTER's house in\nRUSTBORO CITY, just west of the\lPOKéMON CENTER.")},
    {FIELD_MOVE_FLASH, FLAG_RECEIVED_HM_FLASH,
     COMPOUND_STRING("\pFLASH: from the HIKER just inside\nGRANITE CAVE, near DEWFORD TOWN.")},
    {FIELD_MOVE_ROCK_SMASH, FLAG_RECEIVED_HM_ROCK_SMASH,
     COMPOUND_STRING("\pROCK SMASH: in the house east of the\nPOKéMON MART in MAUVILLE CITY.")},
    {FIELD_MOVE_FLY, FLAG_RECEIVED_HM_FLY,
     COMPOUND_STRING("\pFLY: from your rival, on ROUTE 119\npast the WEATHER INSTITUTE.")},
    {FIELD_MOVE_STRENGTH, FLAG_RECEIVED_HM_STRENGTH,
     COMPOUND_STRING("\pSTRENGTH: from WANDA's boyfriend, if\nyou smash the rock between them in\lRUSTURF TUNNEL.")},
    {FIELD_MOVE_SURF, FLAG_RECEIVED_HM_SURF,
     COMPOUND_STRING("\pSURF: from WALLY's father in\nPETALBURG CITY, after its GYM.")},
    {FIELD_MOVE_DIVE, FLAG_RECEIVED_HM_DIVE,
     COMPOUND_STRING("\pDIVE: in STEVEN's house, in the\nnorth-west of MOSSDEEP CITY.")},
    {FIELD_MOVE_WATERFALL, FLAG_RECEIVED_HM_WATERFALL,
     COMPOUND_STRING("\pWATERFALL: from WALLACE, before the\nGYM's door in SOOTOPOLIS CITY.")},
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
