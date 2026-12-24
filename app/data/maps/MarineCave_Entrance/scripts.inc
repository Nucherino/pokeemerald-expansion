MarineCave_Entrance_MapScripts::
	map_script MAP_SCRIPT_ON_RESUME, MarineCave_Entrance_OnResume
	.byte 0

MarineCave_Entrance_OnResume:
	setdivewarp MAP_UNDERWATER_MARINE_CAVE, 9, 6
	end

@ Monotype: members who did not give up when their boss did (DESIGN.md, Decided Dec 18, 16:30)
MarineCave_Entrance_EventScript_Grunt1::
	trainerbattle_single TRAINER_GRUNT_SPOT_7, MarineCave_Entrance_Text_Grunt1Intro, MarineCave_Entrance_Text_Grunt1Defeat
	msgbox MarineCave_Entrance_Text_Grunt1After, MSGBOX_AUTOCLOSE
	end

@ Monotype: members who did not give up when their boss did (DESIGN.md, Decided Dec 18, 16:30)
MarineCave_Entrance_EventScript_Grunt2::
	trainerbattle_single TRAINER_GRUNT_SPOT_8, MarineCave_Entrance_Text_Grunt2Intro, MarineCave_Entrance_Text_Grunt2Defeat
	msgbox MarineCave_Entrance_Text_Grunt2After, MSGBOX_AUTOCLOSE
	end

MarineCave_Entrance_Text_Grunt1Intro:
	.string "ARCHIE quit on the dream, but I\n"
	.string "didn't! The thing in this cave is\l"
	.string "gonna finish what we started!$"

MarineCave_Entrance_Text_Grunt1Defeat:
	.string "Glub… Washed out.$"

MarineCave_Entrance_Text_Grunt1After:
	.string "The boss dove in ahead of us.\n"
	.string "Didn't even yell.\p"
	.string "That's the part that scares me.$"

MarineCave_Entrance_Text_Grunt2Intro:
	.string "You again?! Every time the sea's\n"
	.string "about to be ours, there's you!$"

MarineCave_Entrance_Text_Grunt2Defeat:
	.string "And every time, this.$"

MarineCave_Entrance_Text_Grunt2After:
	.string "…You think the boss'd take me on\n"
	.string "for an honest boat crew?$"
