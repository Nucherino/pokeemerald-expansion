@ The quest log, from QUESTS in the start menu: a list of what is open, and what to do next for the one picked.
EventScript_MonotypeQuestLog::
	lockall
EventScript_MonotypeQuestLog_List:
	specialvar VAR_0x8005, GetMonotypeQuestCount
	setvar VAR_0x8004, 0
EventScript_MonotypeQuestLog_Next:
	specialvar VAR_RESULT, BufferMonotypeQuest
	call_if_ne VAR_RESULT, 0, EventScript_MonotypeQuestLog_Push
	addvar VAR_0x8004, 1
	goto_if_lt VAR_0x8004, VAR_0x8005, EventScript_MonotypeQuestLog_Next
	dynmultistack 0, 0, FALSE, 7, FALSE, 0, DYN_MULTICHOICE_CB_NONE
	goto_if_eq VAR_RESULT, MULTI_B_PRESSED, EventScript_MonotypeQuestLog_Close
	copyvar VAR_0x8004, VAR_RESULT
	special BufferMonotypeQuest
	msgbox gStringVar4, MSGBOX_DEFAULT
	closemessage
	goto EventScript_MonotypeQuestLog_List

EventScript_MonotypeQuestLog_Push:
	dynmultipush EventScript_MonotypeQuestLog_Name, VAR_0x8004
	return

EventScript_MonotypeQuestLog_Close:
	releaseall
	end

EventScript_MonotypeQuestLog_Name:
	.string "{STR_VAR_1}$"
