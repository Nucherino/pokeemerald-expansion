@ The quest log, from QUESTS in the start menu: a list of what is open, then what is done, and for the one picked
@ what to do next. VAR_0x8006 is the part of the list being filled: 1 open, 2 done.
EventScript_MonotypeQuestLog::
	lockall
EventScript_MonotypeQuestLog_List:
	specialvar VAR_0x8005, GetMonotypeQuestCount
	setvar VAR_0x8006, 1
	call EventScript_MonotypeQuestLog_Fill
	setvar VAR_0x8006, 2
	call EventScript_MonotypeQuestLog_Fill
	dynmultistack 0, 0, FALSE, 7, FALSE, 0, DYN_MULTICHOICE_CB_NONE
	goto_if_eq VAR_RESULT, MULTI_B_PRESSED, EventScript_MonotypeQuestLog_Close
	copyvar VAR_0x8004, VAR_RESULT
	setvar VAR_0x8006, 0
	special BufferMonotypeQuest
	msgbox gStringVar4, MSGBOX_DEFAULT
	closemessage
	goto EventScript_MonotypeQuestLog_List

EventScript_MonotypeQuestLog_Fill:
	setvar VAR_0x8004, 0
EventScript_MonotypeQuestLog_Next:
	specialvar VAR_RESULT, BufferMonotypeQuest
	call_if_eq VAR_RESULT, TRUE, EventScript_MonotypeQuestLog_Push
	addvar VAR_0x8004, 1
	goto_if_lt VAR_0x8004, VAR_0x8005, EventScript_MonotypeQuestLog_Next
	return

EventScript_MonotypeQuestLog_Push:
	dynmultipush EventScript_MonotypeQuestLog_Name, VAR_0x8004
	return

EventScript_MonotypeQuestLog_Close:
	releaseall
	end

EventScript_MonotypeQuestLog_Name:
	.string "{STR_VAR_1}$"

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
