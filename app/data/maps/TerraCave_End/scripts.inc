TerraCave_End_MapScripts::
	map_script MAP_SCRIPT_ON_RESUME, TerraCave_End_OnResume
	map_script MAP_SCRIPT_ON_TRANSITION, TerraCave_End_OnTransition
	.byte 0

TerraCave_End_OnResume:
	call_if_set FLAG_SYS_CTRL_OBJ_DELETE, TerraCave_End_EventScript_TryRemoveGroudon
	end

TerraCave_End_EventScript_TryRemoveGroudon::
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_ne VAR_RESULT, B_OUTCOME_CAUGHT, Common_EventScript_NopReturn
	removeobject LOCALID_TERRA_CAVE_GROUDON
	return

TerraCave_End_OnTransition:
	setvar VAR_0x8004, MONOTYPE_SPOT_TERRA_CAVE
	special SetMonotypeSpotGfx
	setflag FLAG_HIDE_TERRA_CAVE_MAXIE
	call_if_unset FLAG_DEFEATED_GROUDON, TerraCave_End_EventScript_ShowGroudon
	end

TerraCave_End_EventScript_ShowGroudon::
	clearflag FLAG_HIDE_TERRA_CAVE_GROUDON
	setvar VAR_TEMP_1, 1
	goto_if_defeated TRAINER_MAXIE_TERRA_CAVE, Common_EventScript_NopReturn
	clearflag FLAG_HIDE_TERRA_CAVE_MAXIE @ Monotype: he waits on the way in until he is beaten
	return

TerraCave_End_EventScript_Groudon::
	lockall
	applymovement LOCALID_PLAYER, Common_Movement_FaceUp
	waitmovement 0
	applymovement LOCALID_TERRA_CAVE_GROUDON, TerraCave_End_Movement_GroudonApproach
	waitmovement 0
	waitse
	setvar VAR_0x8004, MONOTYPE_SPOT_TERRA_CAVE
	special SetMonotypeSpotBattle @ Monotype: this spot's legendary of your type; the species comes back in VAR_0x8004
	playmoncry VAR_0x8004, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	setvar VAR_LAST_TALKED, LOCALID_TERRA_CAVE_GROUDON
	setflag FLAG_SYS_CTRL_OBJ_DELETE
	special BattleSetup_StartLegendaryBattle
	clearflag FLAG_SYS_CTRL_OBJ_DELETE
	setvar VAR_TEMP_1, 0
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_WON, TerraCave_End_EventScript_DefeatedGroudon
	goto_if_eq VAR_RESULT, B_OUTCOME_RAN, TerraCave_End_EventScript_RanFromGroudon
	goto_if_eq VAR_RESULT, B_OUTCOME_PLAYER_TELEPORTED, TerraCave_End_EventScript_RanFromGroudon
	goto_if_eq VAR_RESULT, B_OUTCOME_MON_TELEPORTED, TerraCave_End_EventScript_RanFromGroudon @ Monotype: it left by itself (Emergency Exit, Dragon Tail): it is there again
	goto_if_eq VAR_RESULT, B_OUTCOME_MON_FLED, TerraCave_End_EventScript_RanFromGroudon
	setvar VAR_SHOULD_END_ABNORMAL_WEATHER, 1
	setflag FLAG_DEFEATED_GROUDON
	releaseall
	end

TerraCave_End_EventScript_DefeatedGroudon::
	setvar VAR_SHOULD_END_ABNORMAL_WEATHER, 1
	setflag FLAG_DEFEATED_GROUDON
	goto Common_EventScript_RemoveStaticPokemon
	end

TerraCave_End_EventScript_RanFromGroudon::
	setvar VAR_0x8004, MONOTYPE_SPOT_TERRA_CAVE
	special SetMonotypeSpotBattle
	goto Common_EventScript_LegendaryFlewAway
	end

TerraCave_End_Movement_GroudonApproach:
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
TerraCave_End_EventScript_Maxie::
	trainerbattle_single TRAINER_MAXIE_TERRA_CAVE, TerraCave_End_Text_MaxieIntro, TerraCave_End_Text_MaxieDefeat, TerraCave_End_EventScript_MaxieLeaves
	end

TerraCave_End_EventScript_MaxieLeaves::
	msgbox TerraCave_End_Text_MaxieLeaves, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_TERRA_CAVE_MAXIE
	fadescreen FADE_FROM_BLACK
	release
	end

TerraCave_End_Text_MaxieIntro:
	.string "MAXIE: …{PLAYER}. I thought it\n"
	.string "might be you.\p"
	.string "The land stirred again, and my\n"
	.string "instruments led me here. I told\l"
	.string "myself I came only to observe.\p"
	.string "That was not the whole truth. The\n"
	.string "old hunger spoke, one last time.\p"
	.string "So battle me. Remind me why\n"
	.string "I stopped.$"

TerraCave_End_Text_MaxieDefeat:
	.string "…Yes. That is the answer I\n"
	.string "came for.$"

TerraCave_End_Text_MaxieLeaves:
	.string "MAXIE: What sleeps ahead does not\n"
	.string "answer to me. I doubt it ever\l"
	.string "would have.\p"
	.string "It has waited for someone who\n"
	.string "listens. Go and meet it, {PLAYER}.\p"
	.string "Those who still wear our colours\n"
	.string "out there: I shall call them back.\l"
	.string "The ones who still listen.\p"
	.string "I shall return to the work of\n"
	.string "mending. Farewell.$"
