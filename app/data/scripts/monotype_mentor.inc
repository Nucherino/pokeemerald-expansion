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

@ The mentor's advice before a Gym: in the Gym city's Center while that Gym is the next one (Roxanne's is part of
@ Oldale's scene). `site` is the Center's rival-fight scene above, if it has one: the same object plays both.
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
	msgbox gStringVar4, MSGBOX_DEFAULT
	special SetMonotypeGymAdviceHeard
	call Common_EventScript_MegaPracticeOffer
	call Common_EventScript_PowerUps
	closemessage
	fadescreen FADE_TO_BLACK
	removeobject VAR_LAST_TALKED
	setflag FLAG_TEMP_1E
	fadescreen FADE_FROM_BLACK
	release
	end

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
	call Common_EventScript_MegaPracticeOffer
	call Common_EventScript_PowerUps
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

@ The mentor's Mega Stones by Badge count (src/monotype/power_ups.c), beside each talk that offers the practice fight.
@ Gives all that is owed; with a full Bag a stone stays owed for the next talk.
Common_EventScript_PowerUps::
	specialvar VAR_RESULT, BufferMonotypePowerUp
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_PowerUpsEnd
	msgbox Common_Text_PowerUp, MSGBOX_DEFAULT
	checkitem ITEM_MEGA_RING
	call_if_eq VAR_RESULT, FALSE, Common_EventScript_PowerUpNoRing
	call Common_EventScript_PowerUpGive
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_BagIsFull @ (it returns to the caller)
	goto Common_EventScript_PowerUps

Common_EventScript_PowerUpNoRing:
	msgbox Common_Text_PowerUpNoRing, MSGBOX_DEFAULT
	return

@ VAR_0x8005: the stone. It counts as given only once it is in the Bag; VAR_RESULT says whether it is.
Common_EventScript_PowerUpGive::
	giveitem VAR_0x8005
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_PowerUpsEnd
	special SetMonotypePowerUpGiven
Common_EventScript_PowerUpsEnd:
	return

Common_Text_PowerUp::
	.string "{STR_VAR_1}: Take this MEGA STONE.\n"
	.string "It is for {STR_VAR_2}.\p"
	.string "But remember: one MEGA EVOLUTION\n"
	.string "a battle.$"

Common_Text_PowerUpNoRing::
	.string "{STR_VAR_1}: You'll need a MEGA\n"
	.string "RING. The second trial gives one.$"

@ After a lost Gym or rival fight (src/monotype/loss.c) the mentor stands in the Center where you wake: the Leader's or
@ the rival's type and strongest level, the Pokemon that felled the most of yours and one answer you have. After a Gym
@ he also offers a way back to its door. The answers are enum MonotypeLossAnswer.
.set LOSS_ANSWER_PARTY, 0
.set LOSS_ANSWER_PC, 1
.set LOSS_ANSWER_TM_GIVE, 2
.set LOSS_ANSWER_TM_TEACH, 3
.set LOSS_ANSWER_TRAIN, 4
.set LOSS_ANSWER_TM_BAG, 5
.set LOSS_ANSWER_TRADE, 6
.set LOSS_TALK_RIVAL, 8 @ MONOTYPE_MEMORY_RIVAL, in VAR_0x8004

Common_EventScript_MonotypeLossTalk::
	specialvar VAR_RESULT, SetUpMonotypeLossTalk
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_LossTalkEnd
	applymovement LOCALID_MONOTYPE_LOSS_MENTOR, Common_Movement_WalkInPlaceFasterRight
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterLeft
	waitmovement 0
	special BufferMonotypeLossBoss
	call_if_eq VAR_0x8004, LOSS_TALK_RIVAL, Common_EventScript_LossRival
	call_if_ne VAR_0x8004, LOSS_TALK_RIVAL, Common_EventScript_LossGym
	specialvar VAR_RESULT, BufferMonotypeLossFoe
	call_if_ne VAR_RESULT, 0, Common_EventScript_LossFoe
	call_if_eq VAR_RESULT, 0, Common_EventScript_LossAce
	specialvar VAR_RESULT, BufferMonotypeLossAnswer
	copyvar VAR_0x8008, VAR_RESULT
	call_if_eq VAR_0x8008, LOSS_ANSWER_PARTY, Common_EventScript_LossParty
	call_if_eq VAR_0x8008, LOSS_ANSWER_PC, Common_EventScript_LossPC
	call_if_eq VAR_0x8008, LOSS_ANSWER_TM_GIVE, Common_EventScript_LossTmGive
	call_if_eq VAR_0x8008, LOSS_ANSWER_TM_TEACH, Common_EventScript_LossTmTeach
	call_if_eq VAR_0x8008, LOSS_ANSWER_TRAIN, Common_EventScript_LossTrain
	call_if_eq VAR_0x8008, LOSS_ANSWER_TM_BAG, Common_EventScript_LossTmBag
	call_if_eq VAR_0x8008, LOSS_ANSWER_TRADE, Common_EventScript_LossTrade
	special ClearMonotypeLossTalk
	goto_if_eq VAR_0x8004, LOSS_TALK_RIVAL, Common_EventScript_LossRivalEnd
	msgbox Common_Text_LossAskBack, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, Common_EventScript_LossBack
	msgbox Common_Text_LossStay
Common_EventScript_LossMentorLeaves:
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_MONOTYPE_LOSS_MENTOR
	fadescreen FADE_FROM_BLACK
Common_EventScript_LossTalkEnd:
	return

Common_EventScript_LossRivalEnd:
	msgbox Common_Text_LossRivalStay
	goto Common_EventScript_LossMentorLeaves

Common_EventScript_LossGym:
	msgbox Common_Text_LossBoss
	return

Common_EventScript_LossRival:
	msgbox Common_Text_LossRival
	return

Common_EventScript_LossTmBag:
	msgbox Common_Text_LossTmBag
	return

Common_EventScript_LossTrade:
	msgbox Common_Text_LossTrade
	return

@ to the door of the Gym (VAR_0x8004), one step outside
Common_EventScript_LossBack:
	switch VAR_0x8004
	case 1, Common_EventScript_LossBackDewford
	case 2, Common_EventScript_LossBackMauville
	case 3, Common_EventScript_LossBackLavaridge
	case 4, Common_EventScript_LossBackPetalburg
	case 5, Common_EventScript_LossBackFortree
	case 6, Common_EventScript_LossBackMossdeep
	case 7, Common_EventScript_LossBackSootopolis
	warp MAP_RUSTBORO_CITY, 27, 20
	goto Common_EventScript_LossBackEnd

Common_EventScript_LossBackDewford:
	warp MAP_DEWFORD_TOWN, 8, 18
	goto Common_EventScript_LossBackEnd

Common_EventScript_LossBackMauville:
	warp MAP_MAUVILLE_CITY, 8, 6
	goto Common_EventScript_LossBackEnd

Common_EventScript_LossBackLavaridge:
	warp MAP_LAVARIDGE_TOWN, 5, 16
	goto Common_EventScript_LossBackEnd

Common_EventScript_LossBackPetalburg:
	warp MAP_PETALBURG_CITY, 15, 9
	goto Common_EventScript_LossBackEnd

Common_EventScript_LossBackFortree:
	warp MAP_FORTREE_CITY, 22, 12
	goto Common_EventScript_LossBackEnd

Common_EventScript_LossBackMossdeep:
	warp MAP_MOSSDEEP_CITY, 38, 10
	goto Common_EventScript_LossBackEnd

Common_EventScript_LossBackSootopolis:
	warp MAP_SOOTOPOLIS_CITY, 31, 33
Common_EventScript_LossBackEnd:
	waitstate
	releaseall
	end

Common_EventScript_LossFoe:
	msgbox Common_Text_LossFoe
	return

Common_EventScript_LossAce:
	msgbox Common_Text_LossAce
	return

Common_EventScript_LossParty:
	msgbox Common_Text_LossParty
	return

Common_EventScript_LossPC:
	msgbox Common_Text_LossPC
	return

Common_EventScript_LossTmGive:
	msgbox Common_Text_LossTmGive
	giveitem VAR_0x8005
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_LossTalkEnd
	special SetMonotypeGymTipGiven
	return

Common_EventScript_LossTmTeach:
	msgbox Common_Text_LossTmTeach
	return

Common_EventScript_LossTrain:
	msgbox Common_Text_LossTrain
	return

Common_Text_LossBoss::
	.string "{STR_VAR_1}: {STR_VAR_2}'s team\n"
	.string "is {STR_VAR_3}-type.$"

Common_Text_LossRival::
	.string "{STR_VAR_1}: {RIVAL}'s team is\n"
	.string "{STR_VAR_2}-type, to beat\l"
	.string "your {STR_VAR_3} POKéMON.$"

Common_Text_LossFoe::
	.string "Aim for Lv {STR_VAR_1} before you\n"
	.string "go back.\p"
	.string "Their {STR_VAR_2} took down\n"
	.string "{STR_VAR_3} of yours.$"

Common_Text_LossAce::
	.string "Aim for Lv {STR_VAR_1} before you\n"
	.string "go back.\p"
	.string "Watch out for their\n"
	.string "{STR_VAR_2}.$"

Common_Text_LossParty::
	.string "Your {STR_VAR_1} has\n"
	.string "{STR_VAR_2}: start with it.$"

Common_Text_LossPC::
	.string "Your {STR_VAR_1} in the PC has\n"
	.string "{STR_VAR_2}: bring it along.$"

Common_Text_LossTmGive::
	.string "Take this. {STR_VAR_2} is the\n"
	.string "answer I have for you.$"

Common_Text_LossTmTeach::
	.string "Teach my {STR_VAR_2} TM\n"
	.string "to your {STR_VAR_1}.$"

Common_Text_LossTrain::
	.string "No trick for this one. Train up\n"
	.string "to Lv {STR_VAR_1}, then try again.$"

Common_Text_LossTmBag::
	.string "Teach the {STR_VAR_2} TM\n"
	.string "to your {STR_VAR_1}.$"

Common_Text_LossTrade::
	.string "PROF. BIRCH's aide here will swap\n"
	.string "three of your others for a new\l"
	.string "{STR_VAR_1}-type partner.$"

Common_Text_LossRivalStay::
	.string "Take your time. Then show\n"
	.string "{RIVAL} what you can do.$"

Common_Text_LossAskBack::
	.string "Straight back to the LEADER?$"

Common_Text_LossStay::
	.string "Take your time, then.$"

@ The Gym guide, before the first try (VAR_0x8004: the Gym).
Common_EventScript_GymGuideLevel::
	special BufferMonotypeGymAce
	msgbox Common_Text_GymGuideLevel
	return

Common_Text_GymGuideLevel::
	.string "Their strongest is Lv {STR_VAR_1}.$"
