DesertRuins_MapScripts::
	map_script MAP_SCRIPT_ON_RESUME, DesertRuins_OnResume
	map_script MAP_SCRIPT_ON_LOAD, DesertRuins_OnLoad
	map_script MAP_SCRIPT_ON_TRANSITION, DesertRuins_OnTransition
	.byte 0

DesertRuins_OnResume:
	call_if_set FLAG_SYS_CTRL_OBJ_DELETE, DesertRuins_EventScript_TryRemoveRegirock
	end

DesertRuins_EventScript_TryRemoveRegirock::
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_ne VAR_RESULT, B_OUTCOME_CAUGHT, Common_EventScript_NopReturn
	removeobject VAR_LAST_TALKED
	return

DesertRuins_OnLoad:
	call_if_unset FLAG_SYS_REGIROCK_PUZZLE_COMPLETED, DesertRuins_EventScript_HideRegiEntrance
	end

DesertRuins_EventScript_HideRegiEntrance::
	setmetatile 7, 19, METATILE_Cave_EntranceCover, TRUE
	setmetatile 8, 19, METATILE_Cave_EntranceCover, TRUE
	setmetatile 9, 19, METATILE_Cave_EntranceCover, TRUE
	setmetatile 7, 20, METATILE_Cave_SealedChamberBraille_Mid, TRUE
	setmetatile 8, 20, METATILE_Cave_SealedChamberBraille_Mid, TRUE
	setmetatile 9, 20, METATILE_Cave_SealedChamberBraille_Mid, TRUE
	return

DesertRuins_OnTransition:
	setvar VAR_0x8004, MONOTYPE_SPOT_DESERT_RUINS
	special SetMonotypeSpotGfx
	setflag FLAG_LANDMARK_DESERT_RUINS
	call_if_unset FLAG_DEFEATED_REGIROCK, DesertRuins_EventScript_ShowRegirock
	end

DesertRuins_EventScript_ShowRegirock::
	clearflag FLAG_HIDE_REGIROCK
	return

DesertRuins_EventScript_CaveEntranceMiddle::
	lockall
	goto_if_set FLAG_SYS_REGIROCK_PUZZLE_COMPLETED, DesertRuins_EventScript_BigHoleInWall
	braillemsgbox DesertRuins_Braille_UseRockSmash
	releaseall
	end

DesertRuins_EventScript_BigHoleInWall::
	msgbox gText_BigHoleInTheWall, MSGBOX_DEFAULT
	releaseall
	end

DesertRuins_EventScript_CaveEntranceSide::
	lockall
	braillemsgbox DesertRuins_Braille_UseRockSmash
	releaseall
	end

DesertRuins_EventScript_Regirock::
	lock
	faceplayer
	waitse
	setvar VAR_0x8004, MONOTYPE_SPOT_DESERT_RUINS
	special SetMonotypeSpotBattle @ Monotype: this spot's legendary of your type; the species comes back in VAR_0x8004
	playmoncry VAR_0x8004, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	setflag FLAG_SYS_CTRL_OBJ_DELETE
	special StartRegiBattle
	clearflag FLAG_SYS_CTRL_OBJ_DELETE
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_WON, DesertRuins_EventScript_DefeatedRegirock
	goto_if_eq VAR_RESULT, B_OUTCOME_RAN, DesertRuins_EventScript_RanFromRegirock
	goto_if_eq VAR_RESULT, B_OUTCOME_PLAYER_TELEPORTED, DesertRuins_EventScript_RanFromRegirock
	goto_if_eq VAR_RESULT, B_OUTCOME_MON_TELEPORTED, DesertRuins_EventScript_RanFromRegirock @ Monotype: it left by itself (Emergency Exit, Dragon Tail): it is there again
	goto_if_eq VAR_RESULT, B_OUTCOME_MON_FLED, DesertRuins_EventScript_RanFromRegirock
	setflag FLAG_DEFEATED_REGIROCK
	setvar VAR_0x8004, MONOTYPE_SPOT_DESERT_RUINS
	special SetMonotypeSpotBattle @ only to read the species again
	call_if_eq VAR_0x8004, SPECIES_KUBFU, DesertRuins_EventScript_SecondScroll
	release
	end

@ Monotype: a Fighting run catches Kubfu here. It holds one scroll; the other lies behind it, so either Urshifu can be raised.
DesertRuins_EventScript_SecondScroll::
	giveitem ITEM_SCROLL_OF_WATERS
	return

DesertRuins_EventScript_DefeatedRegirock::
	setflag FLAG_DEFEATED_REGIROCK
	goto Common_EventScript_RemoveStaticPokemon
	end

DesertRuins_EventScript_RanFromRegirock::
	setvar VAR_0x8004, MONOTYPE_SPOT_DESERT_RUINS
	special SetMonotypeSpotBattle
	goto Common_EventScript_LegendaryFlewAway
	end

@ Monotype: members who did not give up when their boss did (DESIGN.md, Decided Dec 18, 16:30)
DesertRuins_EventScript_Grunt1::
	trainerbattle_single TRAINER_GRUNT_SPOT_3, DesertRuins_Text_Grunt1Intro, DesertRuins_Text_Grunt1Defeat
	msgbox DesertRuins_Text_Grunt1After, MSGBOX_AUTOCLOSE
	end

@ Monotype: members who did not give up when their boss did (DESIGN.md, Decided Dec 18, 16:30)
DesertRuins_EventScript_Grunt2::
	trainerbattle_single TRAINER_GRUNT_SPOT_4, DesertRuins_Text_Grunt2Intro, DesertRuins_Text_Grunt2Defeat
	msgbox DesertRuins_Text_Grunt2After, MSGBOX_AUTOCLOSE
	end

DesertRuins_Text_Grunt1Intro:
	.string "These ruins opened on their own.\n"
	.string "That's a sign: TEAM MAGMA isn't\l"
	.string "finished!$"

DesertRuins_Text_Grunt1Defeat:
	.string "Some sign…$"

DesertRuins_Text_Grunt1After:
	.string "The wall back there? Shut tight.\n"
	.string "None of us could read the dots\l"
	.string "on it.$"

DesertRuins_Text_Grunt2Intro:
	.string "No orders came, so I gave myself\n"
	.string "some: guard the ruin!$"

DesertRuins_Text_Grunt2Defeat:
	.string "Guard duty's over, I guess.$"

DesertRuins_Text_Grunt2After:
	.string "MAXIE disbanded us by letter. A\n"
	.string "letter! I wanted to hear it\l"
	.string "from him.$"
