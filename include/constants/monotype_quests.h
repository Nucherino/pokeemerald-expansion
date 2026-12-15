#ifndef GUARD_CONSTANTS_MONOTYPE_QUESTS_H
#define GUARD_CONSTANTS_MONOTYPE_QUESTS_H

// The quest log's entries (src/monotype_mentor.c). The side quests are the ones `startquest` takes.
#define QUEST_STORY          0
#define QUEST_MENTOR         1
#define QUEST_TRIALS         2
#define QUEST_POKEDEX        3 // rewards from Prof. Birch for every 25 kinds caught
#define QUEST_TYPE_DEX       4 // a Master Ball for catching every pick of the type
#define QUEST_DEN            5 // the daily totem on Route 118
#define QUEST_SIDE           6
#define QUEST_RUSTURF_TUNNEL 6
#define QUEST_LOST_GLASSES   7
#define QUEST_SEASHORE_HOUSE 8
#define QUEST_TRICK_HOUSE    9
#define QUEST_HARBOR_MAIL    10
#define QUEST_METEORITE      11
#define QUEST_NEW_MAUVILLE   12
#define QUEST_WINGULL_LETTER 13
#define QUEST_SCANNER        14
#define QUEST_SHELL_BELL     15
#define QUEST_WINSTRATES     16
// The four type quests, in the order CheckMonotypeTypeQuest takes them.
#define QUEST_KINDS          17
#define QUEST_MOVE           18
#define QUEST_LEVEL          19
#define QUEST_SIX            20
#define QUEST_COUNT          21

#endif // GUARD_CONSTANTS_MONOTYPE_QUESTS_H
