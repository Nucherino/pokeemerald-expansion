TerraCave_Entrance_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, TerraCave_Entrance_OnTransition
	.byte 0

TerraCave_Entrance_OnTransition:
	setflag FLAG_ARRIVED_AT_TERRA_CAVE_ENTRANCE
	end

@ Monotype: members who did not give up when their boss did (DESIGN.md, Decided Dec 18, 16:30)
TerraCave_Entrance_EventScript_Grunt1::
	trainerbattle_single TRAINER_GRUNT_SPOT_1, TerraCave_Entrance_Text_Grunt1Intro, TerraCave_Entrance_Text_Grunt1Defeat
	msgbox TerraCave_Entrance_Text_Grunt1After, MSGBOX_AUTOCLOSE
	end

@ Monotype: members who did not give up when their boss did (DESIGN.md, Decided Dec 18, 16:30)
TerraCave_Entrance_EventScript_Grunt2::
	trainerbattle_single TRAINER_GRUNT_SPOT_2, TerraCave_Entrance_Text_Grunt2Intro, TerraCave_Entrance_Text_Grunt2Defeat
	msgbox TerraCave_Entrance_Text_Grunt2After, MSGBOX_AUTOCLOSE
	end

TerraCave_Entrance_Text_Grunt1Intro:
	.string "The boss went soft, but the land\n"
	.string "still needs waking! Whatever\l"
	.string "sleeps in here is TEAM MAGMA's!$"

TerraCave_Entrance_Text_Grunt1Defeat:
	.string "Beaten by the same kid. Again.$"

TerraCave_Entrance_Text_Grunt1After:
	.string "The boss walked past us without a\n"
	.string "word. He's further in.\p"
	.string "…He looked tired.$"

TerraCave_Entrance_Text_Grunt2Intro:
	.string "MAXIE says the plan is over. I say\n"
	.string "he forgot what we promised\l"
	.string "each other!$"

TerraCave_Entrance_Text_Grunt2Defeat:
	.string "Maybe I'm the one who forgot…$"

TerraCave_Entrance_Text_Grunt2After:
	.string "If the boss tells me to go home\n"
	.string "himself, I'll go.$"
