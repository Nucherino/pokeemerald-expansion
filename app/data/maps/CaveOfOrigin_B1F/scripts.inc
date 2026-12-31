CaveOfOrigin_B1F_MapScripts::
	map_script MAP_SCRIPT_ON_RESUME, CaveOfOrigin_B1F_OnResume
	map_script MAP_SCRIPT_ON_TRANSITION, CaveOfOrigin_B1F_OnTransition
	.byte 0

@ Monotype (DESIGN.md, Decided Dec 18): the sixth legendary spot. Once the cave is quiet and you hold eight Badges,
@ a legendary of your type rests here. Scripted like the Regis' chambers.
@ It rests where WALLACE stood, at the pit's edge: the pit itself (9, 7) is a floor lower and can't be walked into
@ (eight agent runs stood before it, Dec 18).
CaveOfOrigin_B1F_OnResume:
	call_if_set FLAG_SYS_CTRL_OBJ_DELETE, CaveOfOrigin_B1F_EventScript_TryRemoveLegend
	end

CaveOfOrigin_B1F_EventScript_TryRemoveLegend::
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_ne VAR_RESULT, B_OUTCOME_CAUGHT, Common_EventScript_NopReturn
	removeobject VAR_LAST_TALKED
	return

CaveOfOrigin_B1F_OnTransition:
	setvar VAR_0x8004, MONOTYPE_SPOT_CAVE_OF_ORIGIN
	special SetMonotypeSpotGfx
	setflag FLAG_HIDE_ORIGIN_LEGEND
	goto_if_unset FLAG_BADGE08_GET, Common_EventScript_NopReturn
	goto_if_set FLAG_DEFEATED_ORIGIN_LEGEND, Common_EventScript_NopReturn
	clearflag FLAG_HIDE_ORIGIN_LEGEND
	end

CaveOfOrigin_B1F_EventScript_Legend::
	lock
	faceplayer
	waitse
	setvar VAR_0x8004, MONOTYPE_SPOT_CAVE_OF_ORIGIN
	special SetMonotypeSpotBattle
	playmoncry VAR_0x8004, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	setflag FLAG_SYS_CTRL_OBJ_DELETE
	special BattleSetup_StartLegendaryBattle
	clearflag FLAG_SYS_CTRL_OBJ_DELETE
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_WON, CaveOfOrigin_B1F_EventScript_DefeatedLegend
	goto_if_eq VAR_RESULT, B_OUTCOME_RAN, CaveOfOrigin_B1F_EventScript_RanFromLegend
	goto_if_eq VAR_RESULT, B_OUTCOME_PLAYER_TELEPORTED, CaveOfOrigin_B1F_EventScript_RanFromLegend
	goto_if_eq VAR_RESULT, B_OUTCOME_MON_TELEPORTED, CaveOfOrigin_B1F_EventScript_RanFromLegend @ Monotype: it left by itself (Emergency Exit, Dragon Tail): it is there again
	goto_if_eq VAR_RESULT, B_OUTCOME_MON_FLED, CaveOfOrigin_B1F_EventScript_RanFromLegend
	setflag FLAG_DEFEATED_ORIGIN_LEGEND
	release
	end

CaveOfOrigin_B1F_EventScript_DefeatedLegend::
	setflag FLAG_DEFEATED_ORIGIN_LEGEND
	goto Common_EventScript_RemoveStaticPokemon
	end

CaveOfOrigin_B1F_EventScript_RanFromLegend::
	setvar VAR_0x8004, MONOTYPE_SPOT_CAVE_OF_ORIGIN
	special SetMonotypeSpotBattle
	goto Common_EventScript_LegendaryFlewAway
	end

CaveOfOrigin_B1F_EventScript_Wallace::
	lock
	faceplayer
	specialvar VAR_0x8008, BufferMonotypeLegendary
	msgbox CaveOfOrigin_B1F_Text_WallaceStory, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_CAVE_OF_ORIGIN_WALLACE, Common_Movement_WalkInPlaceFasterUp
	waitmovement 0
	delay 60
	playse SE_PIN
	applymovement LOCALID_CAVE_OF_ORIGIN_WALLACE, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_CAVE_OF_ORIGIN_WALLACE, Common_Movement_Delay48
	waitmovement 0
	delay 30
	applymovement LOCALID_CAVE_OF_ORIGIN_WALLACE, Common_Movement_FacePlayer
	waitmovement 0
	message CaveOfOrigin_B1F_Text_WhereIsRayquaza
	waitmessage
	goto CaveOfOrigin_B1F_EventScript_WheresRayquaza

CaveOfOrigin_B1F_EventScript_WheresRayquaza::
	multichoice 0, 0, MULTI_WHERES_RAYQUAZA, FALSE
	switch VAR_RESULT
	case 0, CaveOfOrigin_B1F_EventScript_AtCaveOfOrigin
	case 1, CaveOfOrigin_B1F_EventScript_AtMtPyre
	case 2, CaveOfOrigin_B1F_EventScript_AtSkyPillar
	case 3, CaveOfOrigin_B1F_EventScript_DontRemember
	goto CaveOfOrigin_B1F_EventScript_DontRemember
	end

CaveOfOrigin_B1F_EventScript_AtCaveOfOrigin::
	message CaveOfOrigin_B1F_Text_ButWereInCaveOfOrigin
	waitmessage
	goto CaveOfOrigin_B1F_EventScript_WheresRayquaza

CaveOfOrigin_B1F_EventScript_AtMtPyre::
	message CaveOfOrigin_B1F_Text_OldLadyDidntMentionThat
	waitmessage
	goto CaveOfOrigin_B1F_EventScript_WheresRayquaza

CaveOfOrigin_B1F_EventScript_DontRemember::
	message CaveOfOrigin_B1F_Text_CantYouRememberSomehow
	waitmessage
	goto CaveOfOrigin_B1F_EventScript_WheresRayquaza

CaveOfOrigin_B1F_EventScript_AtSkyPillar::
	msgbox CaveOfOrigin_B1F_Text_WellHeadToSkyPillar, MSGBOX_DEFAULT
	call Common_EventScript_WallaceNamesTheTrial
	closemessage
	playse SE_EXIT
	fadescreenspeed FADE_TO_BLACK, 4
	setflag FLAG_WALLACE_GOES_TO_SKY_PILLAR
	setvar VAR_SOOTOPOLIS_CITY_STATE, 3
	removeobject LOCALID_CAVE_OF_ORIGIN_WALLACE
	clearflag FLAG_HIDE_SKY_PILLAR_WALLACE
	fadescreen FADE_FROM_BLACK
	release
	end

CaveOfOrigin_B1F_Text_WallaceStory:
	.string "Ah, so you are {PLAYER}{KUN}?\n"
	.string "I've heard tales of your exploits.\p"
	.string "My name is WALLACE.\p"
	.string "I was once the GYM LEADER of\n"
	.string "SOOTOPOLIS, but something came up.\p"
	.string "So now, I've entrusted my mentor JUAN\n"
	.string "with the GYM's operation.\p"
	.string "… … … … … …\n"
	.string "… … … … … …\p"
	.string "GROUDON and KYOGRE, the two POKéMON\n"
	.string "wreaking havoc here, are considered\l"
	.string "to be super-ancient POKéMON.\p"
	.string "But they are not the only POKéMON\n"
	.string "of legend.\p"
	.string "There is one that answers to you.\p"
	.string "The old stories say a TRAINER who\n"
	.string "passes three trials can wake\l"
	.string "{STR_VAR_1}.\p"
	.string "It's said that {STR_VAR_1} alone\n"
	.string "can becalm the two combatants.\p"
	.string "But even I have no clue as to\n"
	.string "{STR_VAR_1}'s whereabouts…$"

CaveOfOrigin_B1F_Text_WhereIsRayquaza:
	.string "WALLACE: {PLAYER}{KUN}, do you perhaps\n"
	.string "know where {STR_VAR_1} is now?\p"
	.string "If you do, please tell me.$"

CaveOfOrigin_B1F_Text_ButWereInCaveOfOrigin:
	.string "WALLACE: The CAVE OF ORIGIN?\p"
	.string "But that's right here!\n"
	.string "I need you to do better than that!\p"
	.string "Please, I need you to think about\n"
	.string "where {STR_VAR_1} might be now.$"

CaveOfOrigin_B1F_Text_OldLadyDidntMentionThat:
	.string "WALLACE: MT. PYRE?\p"
	.string "But when I met the old lady there\n"
	.string "earlier, she made no mention of it.\p"
	.string "I very much doubt that the old lady\n"
	.string "would try to hide something from me…\p"
	.string "{PLAYER}{KUN}, could you think about this\n"
	.string "more carefully for me?$"

CaveOfOrigin_B1F_Text_CantYouRememberSomehow:
	.string "WALLACE: Huh? You don't remember?\n"
	.string "Hmm… That's a problem…\p"
	.string "Can't you remember somehow?$"

CaveOfOrigin_B1F_Text_WellHeadToSkyPillar:
	.string "WALLACE: The SKY PILLAR?\p"
	.string "That's it!\n"
	.string "It must be the SKY PILLAR!\p"
	.string "{PLAYER}{KUN}, there's not a moment to lose!\n"
	.string "We'll head to the SKY PILLAR right away!$"

