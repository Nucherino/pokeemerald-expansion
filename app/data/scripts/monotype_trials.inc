@ The legendary questline's three trials (src/monotype/trials.c). Every trial map calls SetUpTrial in its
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
	call_if_eq VAR_0x8006, 0, Common_EventScript_GuardianBoost1
	call_if_eq VAR_0x8006, 1, Common_EventScript_GuardianBoost2
	call_if_eq VAR_0x8006, 2, Common_EventScript_GuardianBoost3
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

@ Monotype: only for the battle, the guardian that joins has none of it. Atk, Def, Speed, Sp. Atk, Sp. Def.
@ With players' own teams: about 7 turns and one of them down, all won (it was 4 turns and none down).
Common_EventScript_GuardianBoost1:
	settotemboost B_POSITION_OPPONENT_LEFT, 1, 2, 1, 1, 2
	return

Common_EventScript_GuardianBoost2:
	settotemboost B_POSITION_OPPONENT_LEFT, 2, 3, 2, 2, 3
	return

Common_EventScript_GuardianBoost3:
	settotemboost B_POSITION_OPPONENT_LEFT, 3, 3, 2, 3, 3
	return

@ The totem den's.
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
	call_if_eq VAR_RESULT, MON_GIVEN_TO_PC, Common_EventScript_TrialGuardianToPC
Common_EventScript_TrialPassed:
	special SetMonotypeTrialBattle
	fadescreenswapbuffers FADE_TO_BLACK @ (a plain fadescreen leaves a shaded place in twice its shade)
	removeobject VAR_LAST_TALKED
	setflag FLAG_TEMP_1D
	fadescreenswapbuffers FADE_FROM_BLACK
	call Common_EventScript_TrialPassedMessage
	msgbox Common_Text_TrialLeftSomething, MSGBOX_DEFAULT
	giveitem VAR_0x8005
	giveitem ITEM_MASTER_BALL @ one a trial: for the legendaries ahead
	call_if_eq VAR_MONOTYPE_TRIALS, 1, Common_EventScript_TrialGiveMegaRing @ giveitem overwrites VAR_0x8006
	special SetMonotypeTrialBattle @ the guardian's name again, for the text below
	addvar VAR_MONOTYPE_TRIALS, 1
	call_if_eq VAR_MONOTYPE_TRIALS, 1, Common_EventScript_TrialDone1
	call_if_eq VAR_MONOTYPE_TRIALS, 2, Common_EventScript_TrialDone2
	call_if_eq VAR_MONOTYPE_TRIALS, 3, Common_EventScript_TrialDone3
	closemessage
	call_if_eq VAR_MONOTYPE_TRIALS, 2, Common_EventScript_MegaPractice
	call Common_EventScript_MentorTrialCall @ if the next trial is open already
	release
	end

@ Two players with a full party thought that they had got nothing (Dark and Grass).
Common_EventScript_TrialGuardianToPC:
	msgbox Common_Text_TrialGuardianToPC, MSGBOX_DEFAULT
	return

@ Monotype: a clear sign that it was no ordinary battle, with what it pays.
Common_EventScript_TrialPassedMessage:
	copyvar VAR_0x8007, VAR_MONOTYPE_TRIALS
	addvar VAR_0x8007, 1
	buffernumberstring STR_VAR_3, VAR_0x8007
	bufferitemname STR_VAR_2, VAR_0x8005
	playfanfare MUS_OBTAIN_BADGE
	message Common_Text_TrialPassed
	waitmessage
	waitfanfare
	waitbuttonpress
	return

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

Common_Text_TrialGuardianToPC:
	.string "Your party is full: {STR_VAR_1}\n"
	.string "went to the PC.$"

Common_Text_TrialPassed::
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}TRIAL PASSED! ({STR_VAR_3} of 3)\n"
	.string "{COLOR DARK_GRAY}{SHADOW LIGHT_GRAY}Reward: {STR_VAR_2}, Master Ball$"

Common_Text_TrialDone1:
	.string "Two more guardians wait further on.\n"
	.string "Your mentor will call when the next\l"
	.string "one stirs.$"

Common_Text_TrialDone2::
	.string "The stone answers the ring: have\n"
	.string "{STR_VAR_1} hold it, and in battle\l"
	.string "press START when you pick a move.\p"
	.string "One guardian is left.$"

Common_Text_TrialDone3:
	.string "The POKé FLUTE hums in your hand.\n"
	.string "Something far above the sea is\l"
	.string "listening.$"

@ The mentor's practice fight (src/monotype/practice.c): once, after the second trial. A save already past it is
@ asked at the next talk with the mentor (Common_EventScript_MegaPracticeOffer).
Common_EventScript_MegaPractice::
	specialvar VAR_RESULT, IsMonotypeMegaPracticeDue
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_TrialReturn
	setflag FLAG_MONOTYPE_MEGA_PRACTICE
	fadescreenswapbuffers FADE_TO_BLACK @ (trial places have weather)
	special ShowMonotypePracticeMentor
	fadescreenswapbuffers FADE_FROM_BLACK
	special BufferMonotypeMegaPractice
	setvar VAR_RESULT, 0
	special BufferMonotypeMegaLine
	msgbox gStringVar4, MSGBOX_DEFAULT
	call Common_EventScript_MegaPracticeFight
	closemessage
	fadescreenswapbuffers FADE_TO_BLACK
	removeobject LOCALID_MONOTYPE_PRACTICE_MENTOR
	fadescreenswapbuffers FADE_FROM_BLACK
	return

Common_EventScript_MegaPracticeOffer::
	specialvar VAR_RESULT, IsMonotypeMegaPracticeDue
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_TrialReturn
	setflag FLAG_MONOTYPE_MEGA_PRACTICE
	special BufferMonotypeMegaPractice
	msgbox Common_Text_MegaPracticeOffer, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Common_EventScript_MegaPracticeDeclined
	call Common_EventScript_MegaPracticeFight
	return

Common_EventScript_MegaPracticeDeclined:
	msgbox Common_Text_MegaPracticeLater, MSGBOX_DEFAULT
	return

@ STR_VAR_1-3 buffered by BufferMonotypeMegaPractice; the battle overwrites them.
Common_EventScript_MegaPracticeFight:
	msgbox Common_Text_MegaPracticeHow, MSGBOX_DEFAULT
	closemessage
	special StartMonotypeMegaPractice
	waitstate
	special BufferMonotypeMegaPractice
	specialvar VAR_RESULT, DidMonotypePracticeMega
	goto_if_eq VAR_RESULT, TRUE, Common_EventScript_MegaPracticePraise
	msgbox Common_Text_MegaPracticeNoHarm, MSGBOX_DEFAULT
	return

Common_EventScript_MegaPracticePraise:
	setvar VAR_RESULT, 1
	special BufferMonotypeMegaLine
	msgbox gStringVar4, MSGBOX_DEFAULT
	msgbox Common_Text_MegaPracticeKeep, MSGBOX_DEFAULT
	return

Common_Text_MegaPracticeHow::
	.string "{STR_VAR_1}: {STR_VAR_2} has its stone\n"
	.string "for this. When you pick a move,\l"
	.string "press START first: START MEGA.$"

Common_Text_MegaPracticeKeep::
	.string "{STR_VAR_1}: Now have {STR_VAR_2}\n"
	.string "hold the {STR_VAR_3}, and you\l"
	.string "can do that in any battle.$"

Common_Text_MegaPracticeNoHarm::
	.string "{STR_VAR_1}: No harm done, it was\n"
	.string "only practice.\p"
	.string "Have {STR_VAR_2} hold the\n"
	.string "{STR_VAR_3}, then press START\l"
	.string "when you pick a move.$"

Common_Text_MegaPracticeOffer::
	.string "{STR_VAR_1}: That MEGA RING…\n"
	.string "Want a practice round with\l"
	.string "{STR_VAR_2}?$"

Common_Text_MegaPracticeLater::
	.string "{STR_VAR_1}: All right. Have it hold\n"
	.string "the {STR_VAR_3}, then press\l"
	.string "START when you pick a move.$"

@ The mentor phones about the open trial. Called by the gyms that give badges 3, 5 and 7.
Common_EventScript_MentorTrialCall::
	specialvar VAR_RESULT, BufferMonotypeTrialCall
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_TrialReturn
	goto_if_unset FLAG_MENTOR_TOLD_DEN, Common_EventScript_MentorTrialCallDen
	pokenavcall Common_Text_MentorTrialCall
Common_EventScript_MentorTrialCallEnd::
	waitmessage
	delay 30
	closemessage
	return

@ The first call (badge 3) is also when the totem den opens, so the mentor tells of both.
Common_EventScript_MentorTrialCallDen::
	setflag FLAG_MENTOR_TOLD_DEN
	pokenavcall Common_Text_MentorTrialCallDen
	goto Common_EventScript_MentorTrialCallEnd

Common_Text_MentorTrialCallDen:
	.string "… … … … … …\n"
	.string "… … … … … Beep!\p"
	.string "{STR_VAR_1}: {PLAYER}, it's me.\p"
	.string "A guardian has appeared at\n"
	.string "{STR_VAR_2}:\l"
	.string "{STR_VAR_3}.\l"
	.string "It's guarding something old.\p"
	.string "That is your trial. Beat it or catch\n"
	.string "it, and bring back what it guards.\p"
	.string "One more thing. With three BADGES,\n"
	.string "the TOTEM DEN will answer you. It's\l"
	.string "in the woods on ROUTE 118, just\l"
	.string "east of MAUVILLE CITY.\p"
	.string "A totem comes out once a day, and\n"
	.string "I'll be there too. If one leaves you\l"
	.string "a BOTTLE CAP, bring it to me.\p"
	.string "Your QUESTS list has the details.\p"
	.string "… … … … … …\n"
	.string "… … … … … Click!$"

Common_Text_MentorTrialCall:
	.string "… … … … … …\n"
	.string "… … … … … Beep!\p"
	.string "{STR_VAR_1}: {PLAYER}, it's me.\p"
	.string "A guardian has appeared at\n"
	.string "{STR_VAR_2}:\l"
	.string "{STR_VAR_3}.\l"
	.string "It's guarding something old.\p"
	.string "That is your trial. Beat it or catch\n"
	.string "it, and bring back what it guards.\p"
	.string "… … … … … …\n"
	.string "… … … … … Click!$"

@ The totem den (src/monotype/trials.c): the map TotemDen's ON_TRANSITION calls SetUpDen, and its totem object
@ (OBJ_EVENT_GFX_VAR_6, hidden by FLAG_TEMP_1C) runs DenTotem.
Common_EventScript_SetUpDen::
	special SetMonotypeMentorGfx
	specialvar VAR_RESULT, GetMonotypeDenState
	call_if_eq VAR_RESULT, 0, Common_EventScript_HideDenMentor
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
	fadescreenswapbuffers FADE_TO_BLACK @ (a plain fadescreen leaves the den in twice its shade)
	removeobject VAR_LAST_TALKED
	setflag FLAG_TEMP_1C
	setflag FLAG_DAILY_TOTEM_DEN
	fadescreenswapbuffers FADE_FROM_BLACK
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

@ The mentor in the den (OBJ_EVENT_GFX_VAR_4, hidden by FLAG_TEMP_1B until the den opens) Hyper Trains
@ one stat of a party Pokémon for a BOTTLE CAP. The den leaves one every fourth day; Gym rematches give them.
Common_EventScript_HideDenMentor::
	setflag FLAG_TEMP_1B
	return

Common_EventScript_DenMentor::
	lock
	faceplayer
	call Common_EventScript_MegaPracticeOffer @ a save already past the second trial
	call Common_EventScript_PowerUps
	checkitem ITEM_GOLD_BOTTLE_CAP
	goto_if_eq VAR_RESULT, TRUE, Common_EventScript_DenMentorGold
Common_EventScript_DenMentorSilver::
	checkitem ITEM_BOTTLE_CAP
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_DenMentorExplain
	msgbox Common_Text_HyperTrainOffer, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Common_EventScript_DenMentorEnd
	special ChoosePartyMon @ (waits by itself)
	goto_if_ge VAR_0x8004, PARTY_SIZE, Common_EventScript_DenMentorEnd
	bufferpartymonnick STR_VAR_1, VAR_0x8004
Common_EventScript_DenMentorStats:
	specialvar VAR_RESULT, BuildMonotypeHyperTrainList @ each stat and where it stands
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_DenMentorAlready
	message Common_Text_HyperTrainWhichStat
	waitmessage
	dynmultistack 0, 0, FALSE, 6, FALSE, STAT_HP, DYN_MULTICHOICE_CB_NONE
	goto_if_eq VAR_RESULT, MULTI_B_PRESSED, Common_EventScript_DenMentorEnd
	specialvar VAR_RESULT, MonotypeHyperTrain
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_DenMentorStatMaxed
	removeitem ITEM_BOTTLE_CAP
	playfanfare MUS_LEVEL_UP
	msgbox Common_Text_HyperTrainDone, MSGBOX_DEFAULT
	waitfanfare
	release
	end

@ A Gold Bottle Cap (from the Gym Leaders, once all eight have lost a rematch) trains all six stats at once.
Common_EventScript_DenMentorGold::
	msgbox Common_Text_HyperTrainGoldOffer, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Common_EventScript_DenMentorSilver
	special ChoosePartyMon @ (waits by itself)
	goto_if_ge VAR_0x8004, PARTY_SIZE, Common_EventScript_DenMentorEnd
	bufferpartymonnick STR_VAR_1, VAR_0x8004
	setvar VAR_RESULT, NUM_STATS
	specialvar VAR_RESULT, MonotypeHyperTrain
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_DenMentorAlready
	removeitem ITEM_GOLD_BOTTLE_CAP
	playfanfare MUS_LEVEL_UP
	msgbox Common_Text_HyperTrainGoldDone, MSGBOX_DEFAULT
	waitfanfare
	release
	end

Common_EventScript_DenMentorExplain::
	typeline LINE_DEN_MENTOR
Common_EventScript_DenMentorEnd::
	release
	end

Common_EventScript_DenMentorStatMaxed:
	msgbox Common_Text_HyperTrainAlready, MSGBOX_DEFAULT
	goto Common_EventScript_DenMentorStats @ another stat, or B

Common_EventScript_DenMentorAlready::
	msgbox Common_Text_HyperTrainAlready, MSGBOX_DEFAULT
	release
	end

@ The Gym Leaders' rematches (the gymrematch macro).
Common_EventScript_GymRematchDeclined::
	release
	end

Common_EventScript_GymRematchWon::
	giveitem ITEM_BOTTLE_CAP
	call_if_unset FLAG_SYS_GAME_CLEAR, Common_EventScript_GymRematchLeagueWord
	specialvar VAR_RESULT, CheckMonotypeAllRematches
	goto_if_eq VAR_RESULT, TRUE, Common_EventScript_GymRematchAllWon
	msgbox Common_Text_GymRematchTomorrow, MSGBOX_DEFAULT
	release
	end

@ Before the League: four Leaders' word is one of its two conditions (the official at Victory Road checks).
Common_EventScript_GymRematchLeagueWord::
	specialvar VAR_RESULT, CheckMonotypeLeagueGate
	msgbox Common_Text_GymRematchLeagueWord, MSGBOX_DEFAULT
	return

Common_EventScript_GymRematchAllWon::
	msgbox Common_Text_GymRematchAllWon, MSGBOX_DEFAULT
	giveitem ITEM_GOLD_BOTTLE_CAP
	msgbox Common_Text_GymRematchTomorrow, MSGBOX_DEFAULT
	release
	end

Common_Text_HyperTrainOffer:
	.string "You brought a BOTTLE CAP!\n"
	.string "Shall I Hyper Train one of your\l"
	.string "POKéMON for it?$"

Common_Text_HyperTrainWhichStat:
	.string "Which of {STR_VAR_1}'s stats\n"
	.string "should we train?$"

Common_Text_HyperTrainDone:
	.string "{STR_VAR_1} trained until it could\n"
	.string "do no more. That stat is now at its\l"
	.string "very best!$"

Common_Text_HyperTrainAlready:
	.string "There is nothing left to train there.\n"
	.string "Keep your BOTTLE CAP.$"

Common_Text_HyperTrainGoldOffer:
	.string "A GOLD BOTTLE CAP! The GYM LEADERS\n"
	.string "must think the world of you.\p"
	.string "For that, I'll train all six stats of\n"
	.string "one POKéMON. Shall we?$"

Common_Text_HyperTrainGoldDone:
	.string "{STR_VAR_1} gave everything it had.\n"
	.string "All of its stats are at their very\l"
	.string "best now!$"

Common_Text_GymRematchLeagueWord:
	.string "The LEAGUE will have my word on you.\n"
	.string "GYM LEADERS who vouch for you: {STR_VAR_2}.\l"
	.string "It asks for four.$"

Common_Text_GymRematchAllWon:
	.string "That makes all eight of us.\n"
	.string "The GYM LEADERS agreed: whoever loses\l"
	.string "to you last hands you this.$"

Common_Text_GymRematchTomorrow::
	.string "At the TOTEM DEN on ROUTE 118, your\n"
	.string "mentor can train a POKéMON with it.\p"
	.string "Come back tomorrow for another!$"

Common_Text_VsSeekerExplain:
	.string "Use the VS. SEEKER on a ROUTE, and\n"
	.string "TRAINERS you have beaten may ask for\l"
	.string "a rematch. It recharges as you walk.\p"
	.string "From now on, TRAINERS won't phone\n"
	.string "you for rematches. You decide when.$"


@ WALLACE, in the CAVE OF ORIGIN and at the SKY PILLAR's door: how many trials are left, and where the next one is
@ (nothing in the story said that the PILLAR stays silent without them).
Common_EventScript_WallaceNamesTheTrial::
	specialvar VAR_RESULT, BufferMonotypeTrialsLeft
	call_if_eq VAR_RESULT, TRUE, Common_EventScript_WallaceNextTrial
	return

Common_EventScript_WallaceNextTrial:
	msgbox Common_Text_WallaceNextTrial, MSGBOX_DEFAULT
	return

Common_Text_WallaceNextTrial:
	.string "WALLACE: But remember the three\n"
	.string "trials. You have passed {STR_VAR_2}.\p"
	.string "The PILLAR stays silent until you\n"
	.string "have passed them all.\p"
	.string "Your next guardian is\n"
	.string "{STR_VAR_3}$"
