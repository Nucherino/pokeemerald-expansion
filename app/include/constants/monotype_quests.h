#ifndef GUARD_CONSTANTS_MONOTYPE_QUESTS_H
#define GUARD_CONSTANTS_MONOTYPE_QUESTS_H

// The quest log's entries (src/monotype/mentor.c). The side quests are the ones `startquest` takes.
#define QUEST_STORY          0
#define QUEST_MENTOR         1
#define QUEST_TRIALS         2
#define QUEST_POKEDEX        3 // rewards from Prof. Birch for every 25 kinds caught
#define QUEST_TYPE_DEX       4 // a Master Ball for catching every pick of the type
#define QUEST_DEN            5 // the daily totem on Route 118
#define QUEST_LEGENDS        6 // after Badge 8: the six legendary spots, three of them open Victory Road
#define QUEST_SIDE           7
#define QUEST_RUSTURF_TUNNEL 7
#define QUEST_LOST_GLASSES   8
#define QUEST_SEASHORE_HOUSE 9
#define QUEST_TRICK_HOUSE    10
#define QUEST_HARBOR_MAIL    11
#define QUEST_METEORITE      12
#define QUEST_NEW_MAUVILLE   13
#define QUEST_WINGULL_LETTER 14
#define QUEST_SCANNER        15
#define QUEST_SHELL_BELL     16
#define QUEST_WINSTRATES     17
// The four type quests, in the order CheckMonotypeTypeQuest takes them.
#define QUEST_KINDS          18
#define QUEST_MOVE           19
#define QUEST_LEVEL          20
#define QUEST_SIX            21
#define QUEST_SIDE_END       22 // the first id after the side quests
#define QUEST_FIELD_MOVES    22 // each field move's Badge, and where its HM is (last: the ids are kept in the save)
#define QUEST_COUNT          23

// The six legendary spots, in the order of sSpotLegendaries (src/monotype/data/legendary_spots.h).
#define MONOTYPE_SPOT_TERRA_CAVE     0
#define MONOTYPE_SPOT_MARINE_CAVE    1
#define MONOTYPE_SPOT_DESERT_RUINS   2
#define MONOTYPE_SPOT_ISLAND_CAVE    3
#define MONOTYPE_SPOT_ANCIENT_TOMB   4
#define MONOTYPE_SPOT_CAVE_OF_ORIGIN 5
#define MONOTYPE_SPOTS               6
#define MONOTYPE_LEAGUE_SPOTS        3 // spots to clear before Victory Road opens
#define MONOTYPE_LEAGUE_REMATCHES    4 // and Gym Leaders to beat again

#endif // GUARD_CONSTANTS_MONOTYPE_QUESTS_H
