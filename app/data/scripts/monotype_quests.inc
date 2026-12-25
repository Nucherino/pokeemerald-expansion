@ The quest log, from QUESTS in the start menu: a page of its own (src/monotype/quest_log.c).
EventScript_MonotypeQuestLog::
	lockall
	fadescreen FADE_TO_BLACK
	special OpenMonotypeQuestLog
	waitstate
	releaseall
	end

@ Called by `startquest` the first time an NPC gives the quest. STR_VAR_1: its title.
EventScript_MonotypeQuestAdded::
	playse SE_SUCCESS
	message EventScript_MonotypeQuestAdded_Text
	waitmessage
	waitse
	waitbuttonpress
	return

EventScript_MonotypeQuestAdded_Text:
	.string "Added to QUESTS:\n"
	.string "{STR_VAR_1}$"

@ Pokédex rewards: Prof. Birch, wherever he is, hands over every reward the player has caught enough for.
EventScript_MonotypeDexRewards::
	specialvar VAR_RESULT, BufferMonotypeDexReward
	goto_if_eq VAR_RESULT, FALSE, EventScript_MonotypeTypeDexReward
	msgbox EventScript_MonotypeDexRewards_Text, MSGBOX_DEFAULT
	giveitem VAR_0x8008, VAR_0x8009
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	addvar VAR_MONOTYPE_DEX_REWARDS, 1
	goto EventScript_MonotypeDexRewards

@ The Master Ball for catching every pick of the player's type.
EventScript_MonotypeTypeDexReward:
	goto_if_set FLAG_MONOTYPE_TYPE_DEX_REWARD, Common_EventScript_NopReturn
	specialvar VAR_RESULT, CheckMonotypeTypeDex
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_NopReturn
	msgbox EventScript_MonotypeTypeDexReward_Text, MSGBOX_DEFAULT
	giveitem ITEM_MASTER_BALL
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	setflag FLAG_MONOTYPE_TYPE_DEX_REWARD
	return

EventScript_MonotypeTypeDexReward_Text:
	.string "PROF. BIRCH: You've caught every one\n"
	.string "of your type that Hoenn has for you!\p"
	.string "My study could not ask for more.\n"
	.string "This is the best I can give you.$"

EventScript_MonotypeDexRewards_Text::
	.string "PROF. BIRCH: A reward for {STR_VAR_1} kinds!\n"
	.string "You have caught {STR_VAR_2} by now.\p"
	.string "That is real fieldwork.\n"
	.string "Here, {PLAYER}{KUN}. You earned this.$"

@ Type quests: four people in Pokémon Centers who want to see something of the player's type.
@ Each asks (and the quest is added), then rewards the first time the party shows it (CheckMonotypeTypeQuest).
EventScript_TypeQuest_KINDS::
	lock
	faceplayer
	goto_if_set FLAG_QUEST_KINDS_DONE, EventScript_TypeQuest_KINDS_Thanks
	call_if_unset FLAG_QUEST_KINDS, EventScript_TypeQuest_KINDS_Ask
	setvar VAR_0x8004, QUEST_KINDS
	specialvar VAR_RESULT, CheckMonotypeTypeQuest
	goto_if_eq VAR_RESULT, FALSE, EventScript_TypeQuest_KINDS_NotYet
	typeline LINE_QUEST_KINDS_DONE
	giveitem ITEM_GREAT_BALL, 5
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	setflag FLAG_QUEST_KINDS_DONE
	release
	end

EventScript_TypeQuest_KINDS_Ask:
	typeline LINE_QUEST_KINDS_ASK
	startquest QUEST_KINDS
	return

EventScript_TypeQuest_KINDS_NotYet:
	typeline LINE_QUEST_KINDS_WAIT
	release
	end

EventScript_TypeQuest_KINDS_Thanks:
	typeline LINE_QUEST_KINDS_THANKS
	release
	end

EventScript_TypeQuest_MOVE::
	lock
	faceplayer
	goto_if_set FLAG_QUEST_MOVE_DONE, EventScript_TypeQuest_MOVE_Thanks
	call_if_unset FLAG_QUEST_MOVE, EventScript_TypeQuest_MOVE_Ask
	setvar VAR_0x8004, QUEST_MOVE
	specialvar VAR_RESULT, CheckMonotypeTypeQuest
	goto_if_eq VAR_RESULT, FALSE, EventScript_TypeQuest_MOVE_NotYet
	typeline LINE_QUEST_MOVE_DONE
	giveitem ITEM_SITRUS_BERRY, 5
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	setflag FLAG_QUEST_MOVE_DONE
	release
	end

EventScript_TypeQuest_MOVE_Ask:
	typeline LINE_QUEST_MOVE_ASK
	startquest QUEST_MOVE
	return

EventScript_TypeQuest_MOVE_NotYet:
	typeline LINE_QUEST_MOVE_WAIT
	release
	end

EventScript_TypeQuest_MOVE_Thanks:
	typeline LINE_QUEST_MOVE_THANKS
	release
	end

EventScript_TypeQuest_LEVEL::
	lock
	faceplayer
	goto_if_set FLAG_QUEST_LEVEL_DONE, EventScript_TypeQuest_LEVEL_Thanks
	call_if_unset FLAG_QUEST_LEVEL, EventScript_TypeQuest_LEVEL_Ask
	setvar VAR_0x8004, QUEST_LEVEL
	specialvar VAR_RESULT, CheckMonotypeTypeQuest
	goto_if_eq VAR_RESULT, FALSE, EventScript_TypeQuest_LEVEL_NotYet
	typeline LINE_QUEST_LEVEL_DONE
	giveitem ITEM_LUM_BERRY, 5
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	setflag FLAG_QUEST_LEVEL_DONE
	release
	end

EventScript_TypeQuest_LEVEL_Ask:
	typeline LINE_QUEST_LEVEL_ASK
	startquest QUEST_LEVEL
	return

EventScript_TypeQuest_LEVEL_NotYet:
	typeline LINE_QUEST_LEVEL_WAIT
	release
	end

EventScript_TypeQuest_LEVEL_Thanks:
	typeline LINE_QUEST_LEVEL_THANKS
	release
	end

EventScript_TypeQuest_SIX::
	lock
	faceplayer
	goto_if_set FLAG_QUEST_SIX_DONE, EventScript_TypeQuest_SIX_Thanks
	call_if_unset FLAG_QUEST_SIX, EventScript_TypeQuest_SIX_Ask
	setvar VAR_0x8004, QUEST_SIX
	specialvar VAR_RESULT, CheckMonotypeTypeQuest
	goto_if_eq VAR_RESULT, FALSE, EventScript_TypeQuest_SIX_NotYet
	typeline LINE_QUEST_SIX_DONE
	giveitem ITEM_NUGGET, 1
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	setflag FLAG_QUEST_SIX_DONE
	release
	end

EventScript_TypeQuest_SIX_Ask:
	typeline LINE_QUEST_SIX_ASK
	startquest QUEST_SIX
	return

EventScript_TypeQuest_SIX_NotYet:
	typeline LINE_QUEST_SIX_WAIT
	release
	end

EventScript_TypeQuest_SIX_Thanks:
	typeline LINE_QUEST_SIX_THANKS
	release
	end

