@ The exchange center (src/monotype.c): one of Prof. Birch's aides stands by the PC in every Pokémon Center
@ and swaps three Pokémon in the PC that are not the player's type for a random one that is.
EventScript_ExchangeAide::
	lock
	faceplayer
	specialvar VAR_RESULT, StartMonotypeExchange
	goto_if_lt VAR_RESULT, 3, EventScript_ExchangeAide_Explain
	typeline LINE_EXCHANGE_OFFER
	msgbox EventScript_ExchangeAide_Text_Want, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, EventScript_ExchangeAide_Declined
EventScript_ExchangeAide_Choose:
	chooseboxmon SELECT_PC_MON_EXCHANGE
	waitstate
	goto_if_ne VAR_0x8004, PC_MON_CHOSEN, EventScript_ExchangeAide_Declined
	specialvar VAR_RESULT, RememberMonotypeExchangeMon
	goto_if_lt VAR_RESULT, 3, EventScript_ExchangeAide_Choose
	msgbox EventScript_ExchangeAide_Text_Sure, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, EventScript_ExchangeAide_Declined
	specialvar VAR_RESULT, DoMonotypeExchange
	playfanfare MUS_OBTAIN_ITEM
	message EventScript_ExchangeAide_Text_Received
	waitmessage
	waitfanfare
	call_if_eq VAR_RESULT, MON_GIVEN_TO_PC, EventScript_ExchangeAide_SentToPC
	msgbox EventScript_ExchangeAide_Text_Thanks, MSGBOX_DEFAULT
	release
	end

EventScript_ExchangeAide_SentToPC:
	msgbox EventScript_ExchangeAide_Text_SentToPC, MSGBOX_DEFAULT
	return

EventScript_ExchangeAide_Explain:
	typeline LINE_EXCHANGE_EXPLAIN
	release
	end

EventScript_ExchangeAide_Declined:
	msgbox EventScript_ExchangeAide_Text_Declined, MSGBOX_DEFAULT
	release
	end

EventScript_ExchangeAide_Text_Want:
	.string "Pick three in your PC to send?\n"
	.string "They won't come back.$"

EventScript_ExchangeAide_Text_Sure:
	.string "These three go to the PROFESSOR's\n"
	.string "LAB for good. Is that all right?$"

EventScript_ExchangeAide_Text_Received:
	.string "The PROFESSOR sent {STR_VAR_1}\n"
	.string "in return!$"

EventScript_ExchangeAide_Text_SentToPC:
	.string "Your party is full, so {STR_VAR_1}\n"
	.string "is waiting in your PC.$"

EventScript_ExchangeAide_Text_Thanks:
	.string "Every POKéMON you send helps the\n"
	.string "PROFESSOR's study. Come again!$"

EventScript_ExchangeAide_Text_Declined:
	.string "No trouble. I'm here whenever you\n"
	.string "want to send some.$"
