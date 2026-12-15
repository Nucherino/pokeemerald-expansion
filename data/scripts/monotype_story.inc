@ Monotype story pass: scenes the main line did not have.

@ Wally between Mauville and Victory Road. He rests in the Fortree Center, then in Mossdeep's, until talked to
@ (his object is hidden by FLAG_TEMP_1D, as the mentor's is by FLAG_TEMP_1E).
Common_EventScript_SetUpWally_Fortree::
	setflag FLAG_TEMP_1D
	goto_if_set FLAG_MET_WALLY_FORTREE, Common_EventScript_NopReturn
	goto_if_unset FLAG_DEFEATED_WALLY_MAUVILLE, Common_EventScript_NopReturn
	clearflag FLAG_TEMP_1D
	return

Common_EventScript_SetUpWally_Mossdeep::
	setflag FLAG_TEMP_1D
	goto_if_set FLAG_MET_WALLY_MOSSDEEP, Common_EventScript_NopReturn
	goto_if_unset FLAG_DEFEATED_WALLY_MAUVILLE, Common_EventScript_NopReturn
	clearflag FLAG_TEMP_1D
	return

EventScript_WallyFortree::
	lock
	faceplayer
	goto_if_set FLAG_MET_WALLY_FORTREE, EventScript_WallyFortreeAgain
	msgbox Text_WallyFortreeLeftHome, MSGBOX_DEFAULT
	typeline LINE_WALLY_FORTREE
	setflag FLAG_MET_WALLY_FORTREE
EventScript_WallyFortreeAgain:
	msgbox Text_WallyFortreeKeepWalking, MSGBOX_DEFAULT
	release
	end

EventScript_WallyMossdeep::
	lock
	faceplayer
	goto_if_set FLAG_MET_WALLY_MOSSDEEP, EventScript_WallyMossdeepAgain
	msgbox Text_WallyMossdeepCrossedSea, MSGBOX_DEFAULT
	typeline LINE_WALLY_MOSSDEEP
	setflag FLAG_MET_WALLY_MOSSDEEP
EventScript_WallyMossdeepAgain:
	msgbox Text_WallyMossdeepLeague, MSGBOX_DEFAULT
	release
	end

Text_WallyFortreeLeftHome:
	.string "WALLY: Oh! {PLAYER}!\p"
	.string "I… I left VERDANTURF without telling\n"
	.string "my uncle. Please don't be angry.\p"
	.string "After we battled in MAUVILLE,\n"
	.string "I couldn't sit still.\p"
	.string "I wanted to see how far RALTS and\n"
	.string "I could walk on our own.\p"
	.string "We walked all the way here.\n"
	.string "And RALTS evolved! It's a KIRLIA now.\p"
	.string "I had to rest a lot on the way.\n"
	.string "But I didn't turn back once.$"

Text_WallyFortreeKeepWalking:
	.string "WALLY: I'm going to keep walking.\n"
	.string "I'll catch more POKéMON, too.\p"
	.string "Next time we meet, {PLAYER}, I won't\n"
	.string "be the one who's out of breath!$"

Text_WallyMossdeepCrossedSea:
	.string "WALLY: {PLAYER}! Over here!\p"
	.string "I crossed the sea on my own POKéMON.\n"
	.string "Can you believe it?\p"
	.string "A year ago, I couldn't cross\n"
	.string "PETALBURG without stopping to rest.\p"
	.string "KIRLIA is a GARDEVOIR now. I have a\n"
	.string "whole team, and they all trust me.$"

Text_WallyMossdeepLeague:
	.string "WALLY: I've decided. I'm going to\n"
	.string "EVER GRANDE CITY. To the POKéMON\l"
	.string "LEAGUE.\p"
	.string "I'll wait for you at the end of\n"
	.string "VICTORY ROAD, {PLAYER}.\p"
	.string "And this time, I'm going to win.$"
