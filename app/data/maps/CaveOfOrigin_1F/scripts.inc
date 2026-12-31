CaveOfOrigin_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, CaveOfOrigin_1F_OnTransition
	.byte 0

CaveOfOrigin_1F_OnTransition:
	setflag FLAG_HIDE_ORIGIN_GRUNTS @ Monotype: the grunts come when the legendary does, with Badge 8
	call_if_set FLAG_BADGE08_GET, CaveOfOrigin_1F_EventScript_ShowGrunts
	call_if_set FLAG_UNUSED_RS_LEGENDARY_BATTLE_DONE, CaveOfOrigin_EventScript_DisableTriggers
	end

CaveOfOrigin_1F_EventScript_ShowGrunts::
	clearflag FLAG_HIDE_ORIGIN_GRUNTS
	return

@ Monotype: members who did not give up when their boss did (DESIGN.md, Decided Dec 18, 16:30)
CaveOfOrigin_1F_EventScript_Grunt1::
	trainerbattle_single TRAINER_GRUNT_SPOT_11, CaveOfOrigin_1F_Text_Grunt1Intro, CaveOfOrigin_1F_Text_Grunt1Defeat
	msgbox CaveOfOrigin_1F_Text_Grunt1After, MSGBOX_AUTOCLOSE
	end

@ Monotype: members who did not give up when their boss did (DESIGN.md, Decided Dec 18, 16:30)
CaveOfOrigin_1F_EventScript_Grunt2::
	trainerbattle_single TRAINER_GRUNT_SPOT_12, CaveOfOrigin_1F_Text_Grunt2Intro, CaveOfOrigin_1F_Text_Grunt2Defeat
	msgbox CaveOfOrigin_1F_Text_Grunt2After, MSGBOX_AUTOCLOSE
	end

CaveOfOrigin_1F_Text_Grunt1Intro:
	.string "This cave is where the big ones\n"
	.string "belong. One will wake here, and\l"
	.string "this time we'll be ready!$"

CaveOfOrigin_1F_Text_Grunt1Defeat:
	.string "Not ready.$"

CaveOfOrigin_1F_Text_Grunt1After:
	.string "SOOTOPOLIS folk keep bringing us\n"
	.string "tea. Hard to stay mad in\l"
	.string "this town.$"

CaveOfOrigin_1F_Text_Grunt2Intro:
	.string "Something of the old power settled\n"
	.string "back in here. I can feel it in\l"
	.string "my teeth!$"

CaveOfOrigin_1F_Text_Grunt2Defeat:
	.string "Ow. My teeth.$"

CaveOfOrigin_1F_Text_Grunt2After:
	.string "Go on down. It's not going to\n"
	.string "listen to the likes of me anyway.$"
