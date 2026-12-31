MarineCave_End_MapScripts::
	map_script MAP_SCRIPT_ON_RESUME, MarineCave_End_OnResume
	map_script MAP_SCRIPT_ON_TRANSITION, MarineCave_End_OnTransition
	.byte 0

MarineCave_End_OnResume:
	call_if_set FLAG_SYS_CTRL_OBJ_DELETE, MarineCave_End_EventScript_TryRemoveKyogre
	end

MarineCave_End_EventScript_TryRemoveKyogre::
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_ne VAR_RESULT, B_OUTCOME_CAUGHT, Common_EventScript_NopReturn
	removeobject LOCALID_MARINE_CAVE_KYOGRE
	return

MarineCave_End_OnTransition:
	setvar VAR_0x8004, MONOTYPE_SPOT_MARINE_CAVE
	special SetMonotypeSpotGfx
	setflag FLAG_HIDE_MARINE_CAVE_ARCHIE
	call_if_unset FLAG_DEFEATED_KYOGRE, MarineCave_End_EventScript_ShowKyogre
	end

MarineCave_End_EventScript_ShowKyogre::
	clearflag FLAG_HIDE_MARINE_CAVE_KYOGRE
	setvar VAR_TEMP_1, 1
	goto_if_defeated TRAINER_ARCHIE_MARINE_CAVE, Common_EventScript_NopReturn
	clearflag FLAG_HIDE_MARINE_CAVE_ARCHIE @ Monotype: he waits on the way in until he is beaten
	return

MarineCave_End_EventScript_Kyogre::
	lockall
	applymovement LOCALID_PLAYER, Common_Movement_FaceUp
	waitmovement 0
	applymovement LOCALID_MARINE_CAVE_KYOGRE, MarineCave_End_Movement_KyogreApproach
	waitmovement 0
	waitse
	setvar VAR_0x8004, MONOTYPE_SPOT_MARINE_CAVE
	special SetMonotypeSpotBattle @ Monotype: this spot's legendary of your type; the species comes back in VAR_0x8004
	playmoncry VAR_0x8004, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	setvar VAR_LAST_TALKED, LOCALID_MARINE_CAVE_KYOGRE
	setflag FLAG_SYS_CTRL_OBJ_DELETE
	special BattleSetup_StartLegendaryBattle
	clearflag FLAG_SYS_CTRL_OBJ_DELETE
	setvar VAR_TEMP_1, 0
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_WON, MarineCave_End_EventScript_DefeatedKyogre
	goto_if_eq VAR_RESULT, B_OUTCOME_RAN, MarineCave_End_EventScript_RanFromKyogre
	goto_if_eq VAR_RESULT, B_OUTCOME_PLAYER_TELEPORTED, MarineCave_End_EventScript_RanFromKyogre
	goto_if_eq VAR_RESULT, B_OUTCOME_MON_TELEPORTED, MarineCave_End_EventScript_RanFromKyogre @ Monotype: it left by itself (Emergency Exit, Dragon Tail): it is there again
	goto_if_eq VAR_RESULT, B_OUTCOME_MON_FLED, MarineCave_End_EventScript_RanFromKyogre
	setvar VAR_SHOULD_END_ABNORMAL_WEATHER, 1
	setflag FLAG_DEFEATED_KYOGRE
	releaseall
	end

MarineCave_End_EventScript_DefeatedKyogre::
	setvar VAR_SHOULD_END_ABNORMAL_WEATHER, 1
	setflag FLAG_DEFEATED_KYOGRE
	goto Common_EventScript_RemoveStaticPokemon
	end

MarineCave_End_EventScript_RanFromKyogre::
	setvar VAR_0x8004, MONOTYPE_SPOT_MARINE_CAVE
	special SetMonotypeSpotBattle
	goto Common_EventScript_LegendaryFlewAway
	end

MarineCave_End_Movement_KyogreApproach:
	init_affine_anim
	walk_down_start_affine
	delay_16
	delay_16
	walk_down_affine
	delay_16
	delay_16
	walk_down_affine
	step_end

@ Monotype (DESIGN.md, Decided Dec 18): one more boss on the way to the legendary. He sees you coming.
MarineCave_End_EventScript_Archie::
	trainerbattle_single TRAINER_ARCHIE_MARINE_CAVE, MarineCave_End_Text_ArchieIntro, MarineCave_End_Text_ArchieDefeat, MarineCave_End_EventScript_ArchieLeaves
	end

MarineCave_End_EventScript_ArchieLeaves::
	msgbox MarineCave_End_Text_ArchieLeaves, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_MARINE_CAVE_ARCHIE
	fadescreen FADE_FROM_BLACK
	release
	end

MarineCave_End_Text_ArchieIntro:
	.string "ARCHIE: Bwahaha! {PLAYER}!\n"
	.string "Should've known you'd sniff this\l"
	.string "place out too.\p"
	.string "The sea started acting up again,\n"
	.string "so I dove after it. Just to keep\l"
	.string "watch, I said.\p"
	.string "…Truth is, kid, part of me still\n"
	.string "wanted it. One last time.\p"
	.string "So fight me! Knock that last bit\n"
	.string "of fool out of me!$"

MarineCave_End_Text_ArchieDefeat:
	.string "Bwahaha… That did it. Clean out\n"
	.string "of me.$"

MarineCave_End_Text_ArchieLeaves:
	.string "ARCHIE: Whatever's sleeping in\n"
	.string "there, it's not mine to take.\l"
	.string "Never was.\p"
	.string "It's been waiting on somebody with\n"
	.string "a code. Go say hello, scamp.\p"
	.string "And I'll round up my lot out\n"
	.string "there. The ones who'll still hear\l"
	.string "it from me.\p"
	.string "Me, I've got a sea to look after\n"
	.string "the honest way. So long!$"
