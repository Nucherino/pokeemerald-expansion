@ The type mentor (src/monotype/mentor.c) waits in a Pokemon Center before each rival fight.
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

@ The mentor's TM before a Gym: in the Gym city's Center while that Gym is the next one.
@ `site` is the Center's rival-fight scene above, if it has one: the same object plays both.
.macro mentor_gym name:req, gym:req, site
	.global Common_EventScript_SetUpGymTip_\name
Common_EventScript_SetUpGymTip_\name\():
	setvar VAR_0x8004, \gym
	specialvar VAR_RESULT, SetUpMonotypeGymTip
	goto_if_eq VAR_RESULT, TRUE, Common_EventScript_MentorReturn
	.ifnb \site
	goto Common_EventScript_SetUpMentor_\site
	.else
	setflag FLAG_TEMP_1E
	return
	.endif
	.global Common_EventScript_GymTip_\name
Common_EventScript_GymTip_\name\():
	setvar VAR_0x8004, \gym
	specialvar VAR_RESULT, SetUpMonotypeGymTip
	goto_if_eq VAR_RESULT, TRUE, Common_EventScript_GymTip
	.ifnb \site
	goto Common_EventScript_Mentor_\site
	.else
	end
	.endif
.endm

	mentor_gym Rustboro, 0, Rustboro
	mentor_gym Dewford, 1
	mentor_gym Mauville, 2, Mauville
	mentor_gym Lavaridge, 3
	mentor_gym Petalburg, 4
	mentor_gym Fortree, 5
	mentor_gym Mossdeep, 6
	mentor_gym Sootopolis, 7

Common_EventScript_GymTip:
	lock
	faceplayer
	special BufferMonotypeGymTip
	msgbox Common_Text_GymTip, MSGBOX_DEFAULT
	call_if_eq VAR_0x8007, TRUE, Common_EventScript_GymTipStrong
	call_if_eq VAR_0x8007, FALSE, Common_EventScript_GymTipPlain
	copyvar VAR_0x8009, VAR_0x8006 @ the move given: asked again, the TM is owned and another one's turn (20 players)
	giveitem VAR_0x8005
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_MentorBagFull
	special BufferMonotypeGymTip @ the gift's text used STR_VAR_1: the mentor's name again
	buffermovename STR_VAR_2, VAR_0x8009
	special SetMonotypeGymTipGiven
	msgbox Common_Text_GymTipGoodbye, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	removeobject VAR_LAST_TALKED
	setflag FLAG_TEMP_1E
	fadescreen FADE_FROM_BLACK
	release
	end

Common_Text_GymTip:
	.string "{STR_VAR_1}: {PLAYER}! Good, I caught\n"
	.string "you before the GYM.\p"
	.string "{STR_VAR_2}'s team is all\n"
	.string "{STR_VAR_3}-type POKéMON.$"

Common_EventScript_GymTipStrong:
	msgbox Common_Text_GymTipStrong, MSGBOX_DEFAULT
	return

Common_EventScript_GymTipPlain:
	msgbox Common_Text_GymTipPlain, MSGBOX_DEFAULT
	return

Common_Text_GymTipStrong:
	.string "I brought a move that is super\n"
	.string "effective against them.$"

@ no super effective TM of this strength that the type can learn
Common_Text_GymTipPlain:
	.string "This one isn't super effective,\n"
	.string "but it hits well.$"

Common_Text_GymTipGoodbye:
	.string "{STR_VAR_1}: That TM is {STR_VAR_2}.\n"
	.string "Teach it to whoever on your team\l"
	.string "can learn it.\p"
	.string "It won't win the BADGE for you,\n"
	.string "but it evens the odds. Good luck!$"

Common_EventScript_SetUpMentor:
	specialvar VAR_RESULT, SetUpMonotypeMentor
	goto_if_eq VAR_RESULT, TRUE, Common_EventScript_MentorReturn
	setflag FLAG_TEMP_1E
Common_EventScript_MentorReturn:
	return

Common_EventScript_Mentor:
	lock
	faceplayer
@ first the gifts of the visits the player walked past: the scene's own gift follows its last line
Common_EventScript_MentorOwedGift:
	specialvar VAR_RESULT, BufferMonotypeMentorOwedGift
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_MentorScene
	giveitem VAR_0x8005
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_MentorBagFull
	addvar VAR_MONOTYPE_MENTOR, 1
	goto Common_EventScript_MentorOwedGift
Common_EventScript_MentorScene:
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
