@ Monotype story pass: scenes the main line did not have.

@ Wally between Mauville and Victory Road. He rests in the Fortree Center, then in Mossdeep's, until talked to
@ (his object is hidden by FLAG_TEMP_1D, as the mentor's is by FLAG_TEMP_1E).
Common_EventScript_SetUpWally_Fortree::
	setflag FLAG_TEMP_1D
	goto_if_set FLAG_MET_WALLY_FORTREE, Common_EventScript_NopReturn
	goto_if_set FLAG_MET_WALLY_MOSSDEEP, Common_EventScript_NopReturn @ he has moved on (his Kirlia has evolved since)
	goto_if_unset FLAG_DEFEATED_WALLY_MAUVILLE, Common_EventScript_NopReturn
	clearflag FLAG_TEMP_1D
	return

Common_EventScript_SetUpWally_Mossdeep::
	setflag FLAG_TEMP_1D
	goto_if_set FLAG_MET_WALLY_MOSSDEEP, Common_EventScript_NopReturn
	goto_if_set FLAG_DEFEATED_WALLY_VICTORY_ROAD, Common_EventScript_NopReturn
	goto_if_unset FLAG_DEFEATED_WALLY_MAUVILLE, Common_EventScript_NopReturn
	clearflag FLAG_TEMP_1D
	return

EventScript_WallyFortree::
	lock
	faceplayer
	goto_if_set FLAG_MET_WALLY_FORTREE, EventScript_WallyFortreeAgain
	special BufferMonotypeWallyMon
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
	.string "I… I left VERDANTURF without\n"
	.string "telling my uncle. Please don't\l"
	.string "be angry.\p"
	.string "After we battled in MAUVILLE, I\n"
	.string "couldn't sit still.\p"
	.string "I wanted to see how far {STR_VAR_1}\n"
	.string "and I could walk on our own.\p"
	.string "We walked all the way here. And\n"
	.string "you should see how strong\l"
	.string "{STR_VAR_1} has become!\p"
	.string "I had to rest a lot on the way.\n"
	.string "But I didn't turn back once.$"

Text_WallyFortreeKeepWalking:
	.string "WALLY: I'm going to keep walking.\n"
	.string "I'll catch more POKéMON, too.\p"
	.string "Next time we meet, {PLAYER}, I won't\n"
	.string "be the one who's out of breath!$"

Text_WallyMossdeepCrossedSea:
	.string "WALLY: {PLAYER}! Over here!\p"
	.string "I crossed the sea on my own\n"
	.string "POKéMON. Can you believe it?\p"
	.string "A year ago, I couldn't cross\n"
	.string "PETALBURG without stopping\l"
	.string "to rest.\p"
	.string "My first POKéMON has evolved. I\n"
	.string "have a whole team now, and they\l"
	.string "all trust me.$"

Text_WallyMossdeepLeague:
	.string "WALLY: I've decided. I'm going to\n"
	.string "EVER GRANDE CITY. To the POKéMON\l"
	.string "LEAGUE.\p"
	.string "I'll wait for you at the end of\n"
	.string "VICTORY ROAD, {PLAYER}.\p"
	.string "And this time, I'm going to win.$"

@ Sootopolis during the clash: four Gym Leaders and the mentor keep the townspeople safe on the east shore
@ (FLAG_HIDE_SOOTOPOLIS_CITY_LEADERS: shown from the Seafloor Cavern until the legendary has calmed the two).
EventScript_SootopolisMentor::
	lock
	faceplayer
	goto_if_set FLAG_HIDE_SOOTOPOLIS_CITY_LEADERS, EventScript_SootopolisMentorCalm
	typeline LINE_MENTOR_STORM
	release
	end

@ Still standing there after the scene, until the player leaves town.
EventScript_SootopolisMentorCalm:
	typeline LINE_MENTOR_CALM
	release
	end

EventScript_SootopolisNorman::
	msgbox Text_SootopolisNorman, MSGBOX_NPC
	end

EventScript_SootopolisWinona::
	msgbox Text_SootopolisWinona, MSGBOX_NPC
	end

EventScript_SootopolisFlannery::
	msgbox Text_SootopolisFlannery, MSGBOX_NPC
	end

EventScript_SootopolisWattson::
	msgbox Text_SootopolisWattson, MSGBOX_NPC
	end

Text_SootopolisNorman:
	.string "DAD: {PLAYER}! You're safe. Good.\p"
	.string "I'd tell you to go home to your\n"
	.string "mother. But you would never listen.\p"
	.string "And today, you are the TRAINER\n"
	.string "HOENN needs. Not me.\p"
	.string "I'll hold the shore.\n"
	.string "You do what only you can do.$"

Text_SootopolisWinona:
	.string "WINONA: No bird POKéMON can fly in\n"
	.string "this sky. I have never seen the wind\l"
	.string "so torn.\p"
	.string "We are moving the townspeople to\n"
	.string "high ground. Leave them to us.$"

Text_SootopolisFlannery:
	.string "FLANNERY: Th-this is nothing!\n"
	.string "I'm not scared at all!\p"
	.string "…Okay. A little.\p"
	.string "But a GYM LEADER stands her ground.\n"
	.string "My grandfather taught me that!$"

Text_SootopolisWattson:
	.string "WATTSON: Wahahahah…\n"
	.string "No. Even I can't laugh at this one.\p"
	.string "Rain and sun, fighting over one\n"
	.string "little town!\p"
	.string "Go on, youngster. We old-timers\n"
	.string "will mind the shore.$"

@ After the League: the mentor says goodbye between the two houses in Littleroot (once), and the rival in
@ Birch's lab offers a rematch with the team from the League door.
Common_EventScript_SetUpMentorGoodbye::
	setflag FLAG_TEMP_1E
	goto_if_set FLAG_MENTOR_SAID_GOODBYE, Common_EventScript_NopReturn
	goto_if_unset FLAG_SYS_GAME_CLEAR, Common_EventScript_NopReturn
	special SetMonotypeMentorGfx
	clearflag FLAG_TEMP_1E
	return

EventScript_MentorGoodbye::
	lock
	faceplayer
	typeline LINE_MENTOR_GOODBYE
	msgbox Text_MentorAfterLeague, MSGBOX_DEFAULT
	setflag FLAG_MENTOR_SAID_GOODBYE
	release
	end

@ Monotype (owner, Dec 28): the team is healed before every fight with the rival and with Wally, so each of them is
@ fought at full strength, wherever the road before it left the team. The first two to do it were Route 119's (no
@ Center after the Weather Institute) and Ever Grande's.
EventScript_RivalHealsParty::
	closemessage
	playfanfare MUS_HEAL
	waitfanfare
	special HealPlayerParty
	return

EventScript_RivalOfferRematch::
	msgbox Text_RivalRematchOffer, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, EventScript_RivalRematchDeclined
	call EventScript_RivalHealsParty
	checkplayergender
	goto_if_eq VAR_RESULT, MALE, EventScript_RivalRematchMay
	trainerbattle_no_intro TRAINER_BRENDAN_EVER_GRANDE, Text_RivalRematchDefeat
	goto EventScript_RivalRematchAfter

EventScript_RivalRematchMay:
	trainerbattle_no_intro TRAINER_MAY_EVER_GRANDE, Text_RivalRematchDefeat
EventScript_RivalRematchAfter:
	msgbox Text_RivalRematchAfter, MSGBOX_DEFAULT
	release
	end

EventScript_RivalRematchDeclined:
	msgbox Text_RivalRematchDeclined, MSGBOX_DEFAULT
	release
	end

Text_RivalRematchOffer:
	.string "{RIVAL}: Hey, CHAMPION.\n"
	.string "Don't get comfortable.\p"
	.string "I've been fixing every hole you\n"
	.string "punched in my team.\p"
	.string "Got time to see?$"

Text_RivalRematchDefeat:
	.string "Still?!\n"
	.string "…Okay. Okay. Back to my notes.$"

Text_RivalRematchAfter:
	.string "{RIVAL}: One day, that title is\n"
	.string "mine.\p"
	.string "Until then, you'd better not lose\n"
	.string "to anybody else!$"

Text_RivalRematchDeclined:
	.string "{RIVAL}: Scared?\n"
	.string "…Kidding. Come back when you're\l"
	.string "ready.$"

Text_MentorAfterLeague:
	.string "Before you go: the GYM LEADERS want\n"
	.string "rematches. Each of them will face you\l"
	.string "once a day in their GYM, with six\l"
	.string "POKéMON and no holding back.\p"
	.string "Each win earns a BOTTLE CAP. Bring\n"
	.string "those to me at the TOTEM DEN.\p"
	.string "Your rival is waiting in PROF. BIRCH's\n"
	.string "LAB, too. Go on, CHAMPION.$"

@ Once, to the Champion: what the one-type study found (a line per type).
EventScript_BirchClosesStudy::
	setflag FLAG_BIRCH_CLOSED_STUDY
	msgbox Text_BirchStudyFinished, MSGBOX_DEFAULT
	typeline LINE_BIRCH_STUDY
	release
	end

@ New Game+: the same trainer starts the study again with another type. The Pokédex, the
@ finished types, the play time and the trainer ID carry over; the rest starts fresh.
EventScript_BirchNewStudy::
	msgbox Text_BirchNewStudySure, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, EventScript_BirchNewStudyNo
	msgbox Text_BirchNewStudyBegin, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	special StartMonotypeNewGamePlus
	waitstate
	end

EventScript_BirchNewStudyNo::
	msgbox Text_BirchNewStudyLater, MSGBOX_DEFAULT
	release
	end

Text_BirchNewStudy:
	.string "PROF. BIRCH: {PLAYER}{KUN}, the study left\n"
	.string "me one question.\p"
	.string "Was it the type that made a\n"
	.string "CHAMPION, or the TRAINER?\p"
	.string "Would you start over with another\n"
	.string "type and help me find out?$"

Text_BirchNewStudySure:
	.string "Your POKéDEX stays as it is, and\n"
	.string "I'll note which types you finished.\p"
	.string "But your POKéMON, your items and\n"
	.string "your BADGES stay behind for good.\l"
	.string "It can't be undone.\p"
	.string "Shall we begin a new study?$"

Text_BirchNewStudyBegin:
	.string "PROF. BIRCH: Wonderful! Then let's\n"
	.string "do this properly. From the top!$"

Text_BirchNewStudyLater:
	.string "PROF. BIRCH: No hurry at all.\n"
	.string "The offer stands, CHAMPION.$"

Text_BirchStudyFinished:
	.string "PROF. BIRCH: {PLAYER}{KUN}! The CHAMPION!\n"
	.string "Sit down, sit down.\p"
	.string "I finished writing up the study\n"
	.string "last night. You should hear it first.$"
