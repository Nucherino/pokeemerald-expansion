@ The type mentor (src/monotype_mentor.c) waits in a Pokemon Center before each rival fight.
@ Each Center's OnTransition calls its Setup script, and its mentor object runs its Mentor script.
.macro mentor_site name:req, site:req
	.global Common_EventScript_SetUpMentor_\name
Common_EventScript_SetUpMentor_\name\():
	setvar VAR_0x8004, \site
	goto Common_EventScript_SetUpMentor
	.global Common_EventScript_Mentor_\name
Common_EventScript_Mentor_\name\():
	setvar VAR_0x8004, \site
	goto Common_EventScript_Mentor
.endm

	mentor_site Oldale, 0
	mentor_site Rustboro, 1
	mentor_site Slateport, 2
	mentor_site Mauville, 3
	mentor_site Lilycove, 4
	mentor_site EverGrande, 5

Common_EventScript_SetUpMentor:
	specialvar VAR_RESULT, SetUpMonotypeMentor
	goto_if_eq VAR_RESULT, TRUE, Common_EventScript_MentorReturn
	setflag FLAG_TEMP_1E
Common_EventScript_MentorReturn:
	return

Common_EventScript_Mentor:
	lock
	faceplayer
	special BufferMonotypeMentorScene
	msgbox gStringVar4, MSGBOX_DEFAULT
	call_if_ne VAR_0x8005, ITEM_NONE, Common_EventScript_MentorGivesGift
	call_if_eq VAR_0x8005, ITEM_NONE, Common_EventScript_MentorGivesSendOff
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_MentorBagFull
	special BufferMonotypeMentorScene @ the gift's text used STR_VAR_1: the mentor's name again
	addvar VAR_MONOTYPE_MENTOR, 1
	msgbox Common_Text_MentorGoodbye, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	removeobject VAR_LAST_TALKED
	setflag FLAG_TEMP_1E
	fadescreen FADE_FROM_BLACK
	release
	end

Common_EventScript_MentorGivesGift:
	giveitem VAR_0x8005
	return

Common_EventScript_MentorGivesSendOff:
	giveitem ITEM_FULL_RESTORE, 3
	return

@ The mentor stays, and the scene plays again when there is room.
Common_EventScript_MentorBagFull:
	release
	end

Common_Text_MentorGoodbye:
	.string "{STR_VAR_1}: I'll see you down the\n"
	.string "road, {PLAYER}.$"
