AncientTomb_MapScripts::
	map_script MAP_SCRIPT_ON_RESUME, AncientTomb_OnResume
	map_script MAP_SCRIPT_ON_LOAD, AncientTomb_OnLoad
	map_script MAP_SCRIPT_ON_TRANSITION, AncientTomb_OnTransition
	.byte 0

AncientTomb_OnResume:
	call_if_set FLAG_SYS_CTRL_OBJ_DELETE, AncientTomb_EventScript_TryRemoveRegisteel
	end

AncientTomb_EventScript_TryRemoveRegisteel::
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_ne VAR_RESULT, B_OUTCOME_CAUGHT, Common_EventScript_NopReturn
	removeobject VAR_LAST_TALKED
	return

AncientTomb_OnTransition:
	setvar VAR_0x8004, MONOTYPE_SPOT_ANCIENT_TOMB
	special SetMonotypeSpotGfx
	setflag FLAG_LANDMARK_ANCIENT_TOMB
	call_if_unset FLAG_DEFEATED_REGISTEEL, AncientTomb_EventScript_ShowRegisteel
	end

AncientTomb_EventScript_ShowRegisteel::
	clearflag FLAG_HIDE_REGISTEEL
	return

AncientTomb_OnLoad:
	call_if_unset FLAG_SYS_REGISTEEL_PUZZLE_COMPLETED, AncientTomb_EventScript_HideRegiEntrance
	end

AncientTomb_EventScript_HideRegiEntrance::
	setmetatile 7, 19, METATILE_Cave_EntranceCover, TRUE
	setmetatile 8, 19, METATILE_Cave_EntranceCover, TRUE
	setmetatile 9, 19, METATILE_Cave_EntranceCover, TRUE
	setmetatile 7, 20, METATILE_Cave_SealedChamberBraille_Mid, TRUE
	setmetatile 8, 20, METATILE_Cave_SealedChamberBraille_Mid, TRUE
	setmetatile 9, 20, METATILE_Cave_SealedChamberBraille_Mid, TRUE
	return

AncientTomb_EventScript_CaveEntranceMiddle::
	lockall
	goto_if_set FLAG_SYS_REGISTEEL_PUZZLE_COMPLETED, AncientTomb_EventScript_BigHoleInWall
	braillemsgbox AncientTomb_Braille_ShineInTheMiddle
	releaseall
	end

AncientTomb_EventScript_BigHoleInWall::
	msgbox gText_BigHoleInTheWall, MSGBOX_DEFAULT
	releaseall
	end

AncientTomb_EventScript_CaveEntranceSide::
	lockall
	braillemsgbox AncientTomb_Braille_ShineInTheMiddle
	releaseall
	end

AncientTomb_EventScript_Registeel::
	lock
	faceplayer
	waitse
	setvar VAR_0x8004, MONOTYPE_SPOT_ANCIENT_TOMB
	special SetMonotypeSpotBattle @ Monotype: this spot's legendary of your type; the species comes back in VAR_0x8004
	playmoncry VAR_0x8004, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	setflag FLAG_SYS_CTRL_OBJ_DELETE
	special StartRegiBattle
	clearflag FLAG_SYS_CTRL_OBJ_DELETE
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_WON, AncientTomb_EventScript_DefeatedRegisteel
	goto_if_eq VAR_RESULT, B_OUTCOME_RAN, AncientTomb_EventScript_RanFromRegisteel
	goto_if_eq VAR_RESULT, B_OUTCOME_PLAYER_TELEPORTED, AncientTomb_EventScript_RanFromRegisteel
	goto_if_eq VAR_RESULT, B_OUTCOME_MON_TELEPORTED, AncientTomb_EventScript_RanFromRegisteel @ Monotype: it left by itself (Emergency Exit, Dragon Tail): it is there again
	goto_if_eq VAR_RESULT, B_OUTCOME_MON_FLED, AncientTomb_EventScript_RanFromRegisteel
	setflag FLAG_DEFEATED_REGISTEEL
	release
	end

AncientTomb_EventScript_DefeatedRegisteel::
	setflag FLAG_DEFEATED_REGISTEEL
	goto Common_EventScript_RemoveStaticPokemon
	end

AncientTomb_EventScript_RanFromRegisteel::
	setvar VAR_0x8004, MONOTYPE_SPOT_ANCIENT_TOMB
	special SetMonotypeSpotBattle
	goto Common_EventScript_LegendaryFlewAway
	end

@ Monotype: members who did not give up when their boss did (DESIGN.md, Decided Dec 18, 16:30)
AncientTomb_EventScript_Grunt1::
	trainerbattle_single TRAINER_GRUNT_SPOT_5, AncientTomb_Text_Grunt1Intro, AncientTomb_Text_Grunt1Defeat
	msgbox AncientTomb_Text_Grunt1After, MSGBOX_AUTOCLOSE
	end

@ Monotype: members who did not give up when their boss did (DESIGN.md, Decided Dec 18, 16:30)
AncientTomb_EventScript_Grunt2::
	trainerbattle_single TRAINER_GRUNT_SPOT_6, AncientTomb_Text_Grunt2Intro, AncientTomb_Text_Grunt2Defeat
	msgbox AncientTomb_Text_Grunt2After, MSGBOX_AUTOCLOSE
	end

AncientTomb_Text_Grunt1Intro:
	.string "A legend of the land is shut in\n"
	.string "here. The land should have\l"
	.string "it back!$"

AncientTomb_Text_Grunt1Defeat:
	.string "I can't even open the wall…$"

AncientTomb_Text_Grunt1After:
	.string "You can read those dots? …Figures.$"

AncientTomb_Text_Grunt2Intro:
	.string "We were going to make more land\n"
	.string "for everyone. Was that so wrong?$"

AncientTomb_Text_Grunt2Defeat:
	.string "…The way we did it, maybe.$"

AncientTomb_Text_Grunt2After:
	.string "People in LAVARIDGE were kind to\n"
	.string "me. I never knew what to do\l"
	.string "with that.$"
