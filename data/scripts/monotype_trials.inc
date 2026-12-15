@ The legendary questline's three trials (src/monotype_trials.c). Every trial map calls SetUpTrial in its
@ ON_TRANSITION and has one guardian object (OBJ_EVENT_GFX_VAR_5, hidden by FLAG_TEMP_1D) that runs TrialGuardian.
Common_EventScript_SetUpTrial::
	specialvar VAR_RESULT, SetUpMonotypeTrial
	goto_if_eq VAR_RESULT, TRUE, Common_EventScript_TrialReturn
	setflag FLAG_TEMP_1D
Common_EventScript_TrialReturn:
	return

Common_EventScript_TrialGuardian::
	lock
	faceplayer
	special SetMonotypeTrialBattle
	waitse
	playmoncry VAR_0x8004, CRY_MODE_ENCOUNTER
	msgbox Common_Text_TrialGuardianBlocksTheWay, MSGBOX_DEFAULT
	waitmoncry
	closemessage
	call_if_eq VAR_0x8006, 0, Common_EventScript_TrialBoost1
	call_if_eq VAR_0x8006, 1, Common_EventScript_TrialBoost2
	call_if_eq VAR_0x8006, 2, Common_EventScript_TrialBoost3
	setflag FLAG_SYS_CTRL_OBJ_DELETE
	dowildbattle
	clearflag FLAG_SYS_CTRL_OBJ_DELETE
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_CAUGHT, Common_EventScript_TrialPassed
	goto_if_eq VAR_RESULT, B_OUTCOME_WON, Common_EventScript_TrialGuardianJoins
	special SetMonotypeTrialBattle @ ran away: it stays (the battle overwrote its name in STR_VAR_1)
	msgbox Common_Text_TrialGuardianStillWaits, MSGBOX_DEFAULT
	release
	end

Common_EventScript_TrialBoost1:
	settotemboost B_POSITION_OPPONENT_LEFT, 0, 1, 0, 0, 1
	return

Common_EventScript_TrialBoost2:
	settotemboost B_POSITION_OPPONENT_LEFT, 1, 1, 0, 1, 1
	return

Common_EventScript_TrialBoost3:
	settotemboost B_POSITION_OPPONENT_LEFT, 1, 1, 1, 1, 1
	return

Common_EventScript_TrialGuardianJoins:
	special SetMonotypeTrialBattle @ refills the species, its name and the level after the battle
	msgbox Common_Text_TrialGuardianJoins, MSGBOX_DEFAULT
	special GiveMonotypeTrialMon
	playfanfare MUS_OBTAIN_ITEM
	msgbox Common_Text_TrialGuardianJoined, MSGBOX_DEFAULT
	waitfanfare
Common_EventScript_TrialPassed:
	special SetMonotypeTrialBattle
	fadescreen FADE_TO_BLACK
	removeobject VAR_LAST_TALKED
	setflag FLAG_TEMP_1D
	fadescreen FADE_FROM_BLACK
	msgbox Common_Text_TrialLeftSomething, MSGBOX_DEFAULT
	giveitem VAR_0x8005
	call_if_eq VAR_MONOTYPE_TRIALS, 1, Common_EventScript_TrialGiveMegaRing @ giveitem overwrites VAR_0x8006
	special SetMonotypeTrialBattle @ the guardian's name again, for the text below
	addvar VAR_MONOTYPE_TRIALS, 1
	call_if_eq VAR_MONOTYPE_TRIALS, 1, Common_EventScript_TrialDone1
	call_if_eq VAR_MONOTYPE_TRIALS, 2, Common_EventScript_TrialDone2
	call_if_eq VAR_MONOTYPE_TRIALS, 3, Common_EventScript_TrialDone3
	closemessage
	call Common_EventScript_MentorTrialCall @ if the next trial is open already
	release
	end

Common_EventScript_TrialGiveMegaRing:
	giveitem ITEM_MEGA_RING
	return

Common_EventScript_TrialDone1:
	msgbox Common_Text_TrialDone1, MSGBOX_DEFAULT
	return

Common_EventScript_TrialDone2:
	msgbox Common_Text_TrialDone2, MSGBOX_DEFAULT
	return

Common_EventScript_TrialDone3:
	msgbox Common_Text_TrialDone3, MSGBOX_DEFAULT
	return

Common_Text_TrialGuardianBlocksTheWay:
	.string "A powerful {STR_VAR_1} stands guard!\n"
	.string "It is testing you!$"

Common_Text_TrialGuardianStillWaits:
	.string "{STR_VAR_1} watches you go.\n"
	.string "It will wait until you are ready.$"

Common_Text_TrialGuardianJoins:
	.string "{STR_VAR_1} gets back up…\n"
	.string "It seems to accept your strength!$"

Common_Text_TrialGuardianJoined:
	.string "{STR_VAR_1} joined {PLAYER}!$"

Common_Text_TrialLeftSomething:
	.string "Something lies where {STR_VAR_1}\n"
	.string "stood guard…$"

Common_Text_TrialDone1:
	.string "The first trial is passed.\p"
	.string "Two more guardians wait further on.\n"
	.string "Your mentor will call when the next\l"
	.string "one stirs.$"

Common_Text_TrialDone2:
	.string "The second trial is passed.\p"
	.string "The stone answers the ring: in\n"
	.string "battle, {STR_VAR_1} can Mega Evolve.\p"
	.string "One guardian is left.$"

Common_Text_TrialDone3:
	.string "The third trial is passed.\p"
	.string "The POKé FLUTE hums in your hand.\n"
	.string "Something far above the sea is\l"
	.string "listening.$"

@ The mentor phones about the open trial. Called by the gyms that give badges 3, 5 and 7.
Common_EventScript_MentorTrialCall::
	specialvar VAR_RESULT, BufferMonotypeTrialCall
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_TrialReturn
	pokenavcall Common_Text_MentorTrialCall
	waitmessage
	delay 30
	closemessage
	return

Common_Text_MentorTrialCall:
	.string "… … … … … …\n"
	.string "… … … … … Beep!\p"
	.string "{STR_VAR_1}: {PLAYER}, it's me.\p"
	.string "A guardian has appeared at\n"
	.string "{STR_VAR_2}: {STR_VAR_3}.\l"
	.string "It's guarding something old.\p"
	.string "That is your trial. Beat it or catch\n"
	.string "it, and bring back what it guards.\p"
	.string "… … … … … …\n"
	.string "… … … … … Click!$"

@ The totem den (src/monotype_trials.c): Route 118's ON_TRANSITION calls SetUpDen, and its totem object
@ (OBJ_EVENT_GFX_VAR_6, hidden by FLAG_TEMP_1C) runs DenTotem.
Common_EventScript_SetUpDen::
	specialvar VAR_RESULT, SetUpMonotypeDen
	goto_if_eq VAR_RESULT, TRUE, Common_EventScript_TrialReturn
	setflag FLAG_TEMP_1C
	return

Common_EventScript_DenTotem::
	lock
	faceplayer
	special SetMonotypeDenBattle
	waitse
	playmoncry VAR_0x8004, CRY_MODE_ENCOUNTER
	msgbox Common_Text_DenTotemAura, MSGBOX_DEFAULT
	waitmoncry
	closemessage
	call_if_eq VAR_0x8006, 0, Common_EventScript_TrialBoost1
	call_if_eq VAR_0x8006, 1, Common_EventScript_TrialBoost2
	call_if_eq VAR_0x8006, 2, Common_EventScript_TrialBoost3
	setflag FLAG_SYS_CTRL_OBJ_DELETE
	dowildbattle
	clearflag FLAG_SYS_CTRL_OBJ_DELETE
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_CAUGHT, Common_EventScript_DenCleared
	goto_if_eq VAR_RESULT, B_OUTCOME_WON, Common_EventScript_DenCleared
	special SetMonotypeDenBattle @ ran away: it stays (the battle overwrote its name in STR_VAR_1)
	msgbox Common_Text_TrialGuardianStillWaits, MSGBOX_DEFAULT
	release
	end

Common_EventScript_DenCleared:
	special SetMonotypeDenBattle @ the item and the name again
	fadescreen FADE_TO_BLACK
	removeobject VAR_LAST_TALKED
	setflag FLAG_TEMP_1C
	setflag FLAG_DAILY_TOTEM_DEN
	fadescreen FADE_FROM_BLACK
	msgbox Common_Text_DenLeftSomething, MSGBOX_DEFAULT
	giveitem VAR_0x8005
	msgbox Common_Text_DenTomorrow, MSGBOX_DEFAULT
	release
	end

Common_Text_DenTotemAura:
	.string "A totem {STR_VAR_1}!\n"
	.string "Its aura flares up!$"

Common_Text_DenLeftSomething:
	.string "Something lies where the totem\n"
	.string "{STR_VAR_1} stood…$"

Common_Text_DenTomorrow:
	.string "The den is quiet now. Another totem\n"
	.string "will come tomorrow.$"
