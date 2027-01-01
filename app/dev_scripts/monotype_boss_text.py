"""The bosses' type lines and the rival's dialogue: python3 app/dev_scripts/monotype_boss_text.py

Writes src/monotype/data/boss_text.h (the lines a boss says just before the battle, during it and when the Pokémon
that beat the player last time falls, and what ordinary people say about the player's type, src/monotype/lines.c), include/constants/monotype_lines.h, and rewrites the rival's text in the six maps they fight in. Edit the dialogue here and run it again.
{T} is the player's type in capitals. Text is wrapped as in monotype_mentor_text.py.
"""
import re
import textwrap
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
WIDTH = 34

# Gym Leaders, Elite Four and the villains: trainers, their type, and what they say when the player's type
# has the edge, when neither has, and when theirs has.
BOSSES = [
 ("ROXANNE_1", "ROCK",
  "ROXANNE: {T} types against my ROCK types… I studied that matchup. On paper, I lose.|Please, show me whether the book is right.",
  "ROXANNE: A team of nothing but {T} types? There is no chapter on that.|Then I will learn it from you, right now.",
  "ROXANNE: Only {T} types? Against ROCK?|Then today's lesson is how you plan to win at all."),
 ("BRAWLY_1", "FIGHTING",
  "BRAWLY: Whoa, {T} types! That's one big wave coming at my FIGHTING POKéMON.|Sweet! I'll ride it anyway!",
  "BRAWLY: All {T} types, huh? I dig a TRAINER who commits.|Let's see how you handle the swell!",
  "BRAWLY: {T} types against FIGHTING types? That's paddling out in a storm, dude.|Respect!"),
 ("WATTSON_1", "ELECTRIC",
  "WATTSON: Wahahahah! {T} types! You came to ground this old man's sparks!|That's a good one! Now try it!",
  "WATTSON: Wahahahah! Nothing but {T} types? That's the setup for a good joke!|Here comes the punch line!",
  "WATTSON: Wahahahah! {T} types, in an ELECTRIC GYM! You like a shock, don't you?|I'll give you a big one!"),
 ("FLANNERY_1", "FIRE",
  "FLANNERY: {T} types… Uh… I'm not worried! Not at all!|Dare not underestimate me, even with that advantage!",
  "FLANNERY: A team of only {T} types! Uh… That takes spirit! Hot spirit!|I think I like you!",
  "FLANNERY: {T} types? Against FIRE? Hah!|I… I shall burn right through them! Just watch!"),
 ("NORMAN_1", "NORMAL",
  "DAD: {T} types. The one thing a NORMAL type can't shrug off.|…You've been studying. Good.",
  "DAD: You came all this way with nothing but {T} types.|I'd call that stubborn, but I know where you get it.",
  "DAD: {T} types won't be enough against me, {PLAYER}.|Prove your father wrong."),
 ("WINONA_1", "FLYING",
  "WINONA: {T} types. The sky has its storms, and you have brought one.|Even so, my POKéMON and I will rise above it.",
  "WINONA: You fly with one kind of POKéMON alone. I became one with bird POKéMON the same way.|Show me your grace.",
  "WINONA: {T} types cannot reach us up here.|However… I have seen TRAINERS do the impossible. Come."),
 ("TATE_AND_LIZA_1", "PSYCHIC",
  "TATE: {T} types!\nLIZA: They scare our POKéMON a little.|TATE: We read your mind, though.\nLIZA: You're nervous, too!",
  "TATE: All {T} types?\nLIZA: One mind, one type!|TATE: We're two minds, one type.\nLIZA: So we win by one!",
  "TATE: {T} types can't stand up to…\nLIZA: …our PSYCHIC combination!|TATE: But you knew that.\nLIZA: And you came anyway!"),
 ("JUAN_1", "WATER",
  "JUAN: Ah, {T} types. You chose the one brush that can smear my watercolors.|How daring. I do love an artist.",
  "JUAN: A whole troupe of {T} types! A single theme, played to the very end.|That is elegance, my friend.",
  "JUAN: {T} types, in my hall of water? Tsk.|Still, a grand illusion needs a brave audience. Do enjoy the show."),
 ("SIDNEY", "DARK",
  "SIDNEY: {T} types, huh? You came to knock out my DARK types right at the door.|I like that look you're giving me!",
  "SIDNEY: Nothing but {T} types, all the way to the LEAGUE? Hahaha!|That's the kind of crazy I like!",
  "SIDNEY: {T} types against DARK? Hahaha! You've got guts walking in here.|Guts are all you'll have left!"),
 ("PHOEBE", "GHOST",
  "PHOEBE: Ahahaha! {T} types! My GHOST POKéMON are shivering. That hardly ever happens!|This'll be fun!",
  "PHOEBE: Ahahaha! You and your {T} types have a real bond. I can tell.|So do we. Let's compare!",
  "PHOEBE: Ahahaha! {T} types? My POKéMON say they can already taste the win.|Don't be mad at them!"),
 ("GLACIA", "ICE",
  "GLACIA: {T} types. At last, someone who can truly threaten my ICE POKéMON.|I had begun to grow bored here.",
  "GLACIA: A team of {T} types alone. Such single-minded passion…|It may even survive my cold.",
  "GLACIA: {T} types. My ICE will freeze them where they stand.|Do show me it isn't so."),
 ("DRAKE", "DRAGON",
  "DRAKE: {T} types! Hah! You've sailed in on the one wind a DRAGON fears.|A TRAINER who plans. Good!",
  "DRAKE: One type, the whole voyage long. That takes a virtuous heart, and a stubborn one.|I approve!",
  "DRAKE: {T} types won't scratch a DRAGON's scales.|But a crew that trusts its captain can weather anything. Prove it!"),
 ("MAXIE_MT_CHIMNEY", "GROUND",
  "MAXIE: {T} types, against my GROUND POKéMON. A calculated choice.|It changes nothing. The land will expand.",
  "MAXIE: You limit yourself to {T} types? Curious. A child with a principle.|I have one, too. Mine is larger.",
  "MAXIE: {T} types, against me. You have miscalculated, child.|I shall correct you."),
 # The second fight has its own lines (user, Dec 24: he said the first ones again, word for word).
 ("MAXIE_MAGMA_HIDEOUT", "GROUND",
  "MAXIE: {T} types. On the mountain I called them a calculated choice.|I have done the sum again since. It ends differently today.",
  "MAXIE: Still {T} types, and nothing else. I expected you to grow out of it.|You are more stubborn than the rock around us.",
  "MAXIE: {T} types beat me once, against all reason.|I do not make the same error twice. Come!"),
 ("ARCHIE", "WATER",
  "ARCHIE: {T} types! Bwahaha! You came ready to dry up my whole crew!|Smart, scamp! Won't save you, though!",
  "ARCHIE: Nothing but {T} types? You've got a code, scamp. I respect a code.|Now I'll sink it!",
  "ARCHIE: {T} types against the sea itself? Bwahaha!|The tide's coming in, scamp, and you can't swim!"),
 # The two cave fights before the League (docs/DESIGN.md, Decided Dec 18): both have given up their plans; the old
 # wish spoke once more, and each asks the player to beat it out of him.
 ("MAXIE_TERRA_CAVE", "GROUND",
  "MAXIE: {T} types, again. You always did calculate well.|Then this will be a short lesson. Teach it.",
  "MAXIE: Still only {T} types. A principle held to the very end.|Let me test it once more.",
  "MAXIE: {T} types against the land itself, and still you came.|I no longer call that a miscalculation."),
 ("ARCHIE_MARINE_CAVE", "WATER",
  "ARCHIE: {T} types! You came ready to dry me up again, scamp!|Good! Don't you hold back!",
  "ARCHIE: Still nothing but {T} types! That code of yours never cracked.|Let's see it hold in deep water!",
  "ARCHIE: {T} types, down here, against the sea? Bwahaha!|You've got more guts than my whole old crew!"),
 ("TABITHA_MT_CHIMNEY, TRAINER_TABITHA_MAGMA_HIDEOUT", "FIRE",
  "TABITHA: Hehehe! {T} types! You think you have the upper hand!|…You do. That's so annoying!",
  "TABITHA: Hehehe! Only {T} types? What a strange child.|Never mind. I'm only buying time anyway!",
  "TABITHA: Hehehe! {T} types against my FIRE!|This will be over before our leader even notices you!"),
 ("SHELLY_WEATHER_INSTITUTE, TRAINER_SHELLY_SEAFLOOR_CAVERN", "WATER",
  "SHELLY: Ahahahaha! {T} types? So the meddling child did some homework.|How irritating!",
  "SHELLY: Ahahahaha! Nothing but {T} types!|Are you that devoted, or that foolish?",
  "SHELLY: Ahahahaha! {T} types against TEAM AQUA?|You'll be swept right out to sea!"),
 ("MATT", "DARK",
  "MATT: Hehehe! {T} types! That's gonna sting!|I like a scrap that stings!",
  "MATT: Hehehe! All {T} types? You're as hardheaded as me!|Let's butt heads!",
  "MATT: Hehehe! {T} types?|I'll flatten 'em and still have time for a swim!"),
]

# One line per player type: the Champion, the rival in Rustboro (their first counter team), Wally on Victory Road.
BY_TYPE = {
 "Champion": {
  "NORMAL": "WALLACE: NORMAL types. Unadorned, and all the way to my door.|There is no purer elegance than that.",
  "FIGHTING": "WALLACE: FIGHTING types. Raw strength, refined by discipline.|Show me its most graceful form.",
  "FLYING": "WALLACE: FLYING types. You came to me on the wind.|Then let us see who dances better upon it.",
  "POISON": "WALLACE: POISON types. Others turn their eyes away. You saw beauty there.|I should like to see it, too.",
  "GROUND": "WALLACE: GROUND types. Water wears the earth away, they say.|And yet the earth is still here. As are you.",
  "ROCK": "WALLACE: ROCK types. The sea has shaped stone for an age.|I wonder what shape you will take against mine.",
  "BUG": "WALLACE: BUG types. So small, and they carried you to the summit.|That is a transformation worth applauding.",
  "GHOST": "WALLACE: GHOST types. You walk with what others fear.|How mysterious. How very beautiful.",
  "STEEL": "WALLACE: STEEL types. Polished and unbending.|Can steel move as gracefully as water? Show me.",
  "FIRE": "WALLACE: FIRE types. Flame against my water… You knew, and you climbed here regardless.|Magnificent.",
  "WATER": "WALLACE: WATER types. So you love them as I do.|Then this is a duet. Let us see who leads.",
  "GRASS": "WALLACE: GRASS types. My water only makes a garden grow.|You have come to bloom on my stage, haven't you?",
  "ELECTRIC": "WALLACE: ELECTRIC types. Lightning over the sea is a splendid sight.|Tonight I shall see it up close.",
  "PSYCHIC": "WALLACE: PSYCHIC types. Then you already know what I will say.|Allow me the pleasure of saying it anyway.",
  "ICE": "WALLACE: ICE types. Water, held perfectly still. We are not so different.|Show me your stillness.",
  "DRAGON": "WALLACE: DRAGON types. Legends, raised by one TRAINER's hands.|What a grand illusion to end on.",
  "DARK": "WALLACE: DARK types. The sea at night has an elegance of its own.|Come, show me yours.",
  "FAIRY": "WALLACE: FAIRY types. Charm is a power all its own.|Mine against yours, then. How delightful.",
 },
 "Rival": {
  "NORMAL": "{RIVAL}: You went with NORMAL types? Plain.|So I trained FIGHTING types. One weakness, and I found it.",
  "FIGHTING": "{RIVAL}: FIGHTING types. All muscle.|So I raised FAIRY types. Cute, right? Wait till they hit you.",
  "FLYING": "{RIVAL}: FLYING types? I've got ELECTRIC types now.|You know what happens to birds in a storm.",
  "POISON": "{RIVAL}: POISON types. Gross.|I trained PSYCHIC types, so I never even have to touch yours.",
  "GROUND": "{RIVAL}: GROUND types. Solid choice.|Shame I've got WATER types now. Hope you like mud.",
  "ROCK": "{RIVAL}: ROCK types? Tough. STEEL's tougher.|Guess which one I've been training.",
  "BUG": "{RIVAL}: BUG types. Really?|I caught FLYING types. This is going to be lunch.",
  "GHOST": "{RIVAL}: GHOST types. Spooky.|I've got DARK types now, and they don't scare.",
  "STEEL": "{RIVAL}: STEEL types. Hard to dent. So I'm not denting them.|I've got FIRE types. I'm melting them.",
  "FIRE": "{RIVAL}: FIRE types. Flashy.|I went with ROCK types. Go on, try to burn a rock.",
  "WATER": "{RIVAL}: WATER types. The safe pick.|I raised GRASS types. They'll drink you dry.",
  "GRASS": "{RIVAL}: GRASS types?|I've been catching BUG types all week. They're hungry.",
  "ELECTRIC": "{RIVAL}: ELECTRIC types. One weakness, right?|Yeah. I trained GROUND types. That one.",
  "PSYCHIC": "{RIVAL}: PSYCHIC types. Read my mind, then.|…Right. GHOST types. You saw it coming, and it still won't help.",
  "ICE": "{RIVAL}: ICE types. Pretty. Fragile.|I've got STEEL types now. This'll be quick.",
  "DRAGON": "{RIVAL}: DRAGON types. Everybody's scared of those.|Not me. I trained ICE types.",
  "DARK": "{RIVAL}: DARK types. Tough act.|I've got FIGHTING types, and they hit harder than you talk.",
  "FAIRY": "{RIVAL}: FAIRY types. Adorable.|I raised POISON types. Sorry in advance.",
 },
 "Wally": {
  "NORMAL": "WALLY: You came all this way with NORMAL types, {PLAYER}. Nothing fancy. Just you and them.|That's the kind of strong I want to be!",
  "FIGHTING": "WALLY: Your FIGHTING types never back down, {PLAYER}.|I used to back down from everything. Not today!",
  "FLYING": "WALLY: I used to watch FLYING types from my bedroom window. You fly with them.|I'm going to catch up!",
  "POISON": "WALLY: I was sick for so long, {PLAYER}.|Your POISON types don't scare me one bit anymore!",
  "GROUND": "WALLY: Your GROUND types are so steady, {PLAYER}.|I've finally found my own footing. Let me show you!",
  "ROCK": "WALLY: Nothing moves your ROCK types, {PLAYER}.|But I've learned how to push. Here I come!",
  "BUG": "WALLY: People said BUG types were weak. They said that about me, too.|Let's show each other!",
  "GHOST": "WALLY: Your GHOST types used to give me chills, {PLAYER}.|Now I just want to beat them!",
  "STEEL": "WALLY: Your STEEL types never crack, {PLAYER}.|I want my POKéMON and me to be the first to do it!",
  "FIRE": "WALLY: Your FIRE types burn so brightly, {PLAYER}. It's because of you I'm standing here.|Now watch me!",
  "WATER": "WALLY: Your WATER types look so calm, {PLAYER}. My heart's pounding.|I'm going to win anyway!",
  "GRASS": "WALLY: The air in VERDANTURF made me better. Your GRASS types remind me of it.|But I won't go easy!",
  "ELECTRIC": "WALLY: Your ELECTRIC types are so fast, {PLAYER}. I couldn't even run, once.|Try and keep up with me now!",
  "PSYCHIC": "WALLY: Your PSYCHIC types know what I'm feeling, don't they?|Then they know I'm not afraid!",
  "ICE": "WALLY: Cold air used to keep me in bed, {PLAYER}.|Your ICE types can blow as hard as they like!",
  "DRAGON": "WALLY: DRAGON types… You're amazing, {PLAYER}.|That's exactly why I have to beat you, here and now!",
  "DARK": "WALLY: Your DARK types look so tough, {PLAYER}.|I've gotten tough, too. Let me prove it!",
  "FAIRY": "WALLY: Your FAIRY types are gentle and strong at once. I think that's what I want to be.|Here goes!",
 },
}

# What a boss says during the fight, sliding in (src/monotype/lines.c, GetMonotypeSlideLine): trainers, their type, then
# for the player's first super effective hit, for the boss's last Pokémon and, where the boss has one, for the Mega
# Evolution: the line when the player's type has the edge, when neither has, and when the boss's has. One box each, two
# lines of text. The hit may come from a move of any type, so a line speaks of the player's team and not of the move's
# type. None: no type of player gets there (nothing beats Normal's weakness back). A rematch says one line a moment to everyone.
HIT, LAST, MEGA = "HIT", "LAST", "MEGA"
SLIDES = [
 ("ROXANNE_1", "ROCK", {
  HIT: ("Super effective! {T} against ROCK, just as the book says.",
        "You found ROCK's weak point. No {T} chapter mentions that!",
        "A fine answer from {T} types! But ROCK keeps the advantage."),
  LAST: ("My last POKéMON. {T} types deserve their high marks.",
         "One POKéMON left? I must study {T} types more closely.",
         "My last one? But ROCK beats {T}. That is what I teach!")}),
 ("BRAWLY_1", "FIGHTING", {
  HIT: ("Whoa! That {T} wave hits hard! I saw it coming, too!",
        "Nice hit! Your {T} team knows how to read the water!",
        "You landed one with {T} types? In this surf? Respect!"),
  LAST: ("Down to my last one! Your {T} wave is a monster!",
         "One left! Let's see your {T} types ride this out!",
         "One left? {T} types shouldn't be able to paddle this far!")}),
 ("WATTSON_1", "ELECTRIC", {
  HIT: ("Wahahahah! {T} types do know where to hit an old man!",
        "Wahahahah! What a jolt! And from {T} types, no less!",
        "Wahahahah! {T} types, shocking ME? That's a good one!"),
  LAST: ("My last spark! Your {T} types nearly put my lights out!",
         "One left! Your {T} team is no joke! Wahahahah!",
         "Down to one, by {T} types? Then here comes the big shock!")}),
 ("FLANNERY_1", "FIRE", {
  HIT: ("Ow! {T} types really do hurt! I mean… That was nothing!",
        "Uh… That one burned! Your {T} types have some fire!",
        "What? {T} types can hit like that? I… I'm still winning!"),
  LAST: ("My last one! I knew {T} types would be… No! I'm not scared!",
         "Only one left! I'll show your {T} types all my passion!",
         "One left? But FIRE beats {T}! Grandfather, watch me!")}),
 ("NORMAN_1", "NORMAL", {
  HIT: ("A clean hit. {T} types know where NORMAL gives way.",
        "Good. You planned for more than your {T} types alone.",
        None),
  LAST: ("One left. {T} types, and my own child behind them. Come.",
         "My last POKéMON. You raised that {T} team well. Finish it.",
         None)}),
 ("WINONA_1", "FLYING", {
  HIT: ("Your {T} types strike like a storm. Still, we will not fall.",
        "You struck true. Your {T} types have found our wings.",
        "Your {T} types reached us? The sky is still ours."),
  LAST: ("One pair of wings remains. Your {T} storm is fierce.",
         "My last POKéMON. Your {T} types have a grace of their own.",
         "Only one still flies. How did {T} types climb this high?")}),
 ("TATE_AND_LIZA_1", "PSYCHIC", {
  HIT: ("TATE: {T} types hurt, LIZA!\nLIZA: We knew that, TATE!",
        "TATE: Did you see that coming?\nLIZA: From {T} types? No!",
        "TATE: {T} types did that?\nLIZA: It won't happen twice!"),
  LAST: ("TATE: Nobody's left to call!\nLIZA: {T} types are scary!",
         "TATE: Nobody's left to call!\nLIZA: {T} types are good!",
         "TATE: Nobody's left to call!\nLIZA: But we beat {T} types!")}),
 ("JUAN_1", "WATER", {
  HIT: ("Ah, a bold stroke! {T} types do know how to trouble WATER.",
        "Exquisite! I expected no such flourish from {T} types.",
        "Oh? {T} types made a splash in my hall. How charming."),
  LAST: ("My final performer. Your {T} types have stolen the scene!",
         "The last act, my friend! Your {T} troupe performs well.",
         "One performer left? My sea did not wash your {T} types away!")}),
 ("MAXIE_MOSSDEEP", "GROUND", {
  HIT: ("{T} types. I had calculated the blow. Not its force.",
        "Hm. A flaw in my plan, and {T} types found it.",
        "A miscalculation. {T} types should break against the land."),
  LAST: ("One remains. Must {T} types stand in the way of new land?",
         "One remains. Your {T} types do not know what they prevent!",
         "One remains? {T} types were never part of the equation!"),
  MEGA: ("{T} types have the advantage. MEGA EVOLUTION erases it.",
         "Enough. MEGA EVOLUTION will settle this with your {T} types.",
         "GROUND already rules {T}. MEGA EVOLUTION will end this.")}),
 ("ARCHIE", "WATER", {
  HIT: ("Bwahaha! Those {T} types sting, scamp! Worse than salt!",
        "Oof! Your {T} crew hits below the waterline, scamp!",
        "What?! {T} types don't punch holes in MY ship, scamp!"),
  LAST: ("Last one aboard! Your {T} types won't stop the sea now!",
         "One left! It takes more than {T} types to sink ARCHIE!",
         "One left?! The sea should've swallowed your {T} types!"),
  MEGA: ("Let's see your {T} types dry THIS up! MEGA EVOLUTION!",
         "Let's see your {T} types swim now! MEGA EVOLUTION!",
         "The tide's rising on your {T} types! MEGA EVOLUTION!")}),
 ("SIDNEY", "DARK", {
  HIT: ("Hahaha! {T} types! Yeah, that's the stuff that hurts!",
        "Nice one! Your {T} types fight dirty. I like it!",
        "Hahaha! You got me, with {T} types! You ARE crazy!"),
  LAST: ("Last one! Your {T} types kicked my door right in, huh?",
         "Down to my last! Your {T} types sure know how to brawl!",
         "Last one? And DARK beats {T}! What a fight!"),
  MEGA: ("Your {T} types want a piece of me? Try MEGA EVOLUTION!",
         "Let's give your {T} types a real fight! MEGA EVOLUTION!",
         "Time to scare your {T} types for real! MEGA EVOLUTION!")}),
 ("PHOEBE", "GHOST", {
  HIT: ("Ahahaha! {T} types give even GHOST POKéMON a chill!",
        "Ahahaha! We felt that one! Your {T} types mean it!",
        "Oh! {T} types never spook my POKéMON. That one did!"),
  LAST: ("One left! The spirits did warn me about {T} types!",
         "One left! But our bond won't break for {T} types!",
         "One left? My POKéMON were so sure about {T} types!"),
  MEGA: ("Here's something {T} types can't chase off! MEGA EVOLUTION!",
         "Our bond against yours and your {T} types! MEGA EVOLUTION!",
         "Boo! Did your {T} types jump? Now, MEGA EVOLUTION!")}),
 ("GLACIA", "ICE", {
  HIT: ("There it is. The blow I hoped {T} types would bring.",
        "A crack in my ICE. Your {T} types strike with purpose.",
        "You cracked my ICE, with {T} types? How very rare."),
  LAST: ("One left. Your {T} types have all but broken my ICE.",
         "One left. My ICE has not met {T} types like yours.",
         "One left? The cold should have stopped {T} types by now."),
  MEGA: ("Not even {T} types shall break this. MEGA EVOLUTION!",
         "Your {T} types have yet to feel true cold. MEGA EVOLUTION!",
         "Let the cold close over your {T} types. MEGA EVOLUTION!")}),
 ("DRAKE", "DRAGON", {
  HIT: ("Hah! The wind turns! {T} types do bite through scales!",
        "A fair blow! Your {T} crew found a gap in the scales!",
        None),
  LAST: ("One DRAGON left to face your {T} types. It is enough!",
         "My last DRAGON! Your {T} crew sails well. Hold fast!",
         None),
  MEGA: ("Your {T} wind can't ground this DRAGON! MEGA EVOLUTION!",
         "Your {T} crew has yet to see the storm! MEGA EVOLUTION!",
         None)}),
 ("WALLACE", "WATER", {
  HIT: ("Splendid! {T} types ripple my water so beautifully.",
        "Elegantly struck. Your {T} types surprise even me.",
        "{T} types, parting my waters? What a marvelous sight."),
  LAST: ("My last POKéMON. {T} types never shone brighter here.",
         "My last POKéMON. What a show your {T} types have made!",
         "My last POKéMON, brought out by {T} types. Magnificent!"),
  MEGA: ("{T} types deserve my very best. MEGA EVOLUTION!",
         "Now, a grand illusion for your {T} types. MEGA EVOLUTION!",
         "Let my waters rise over your {T} types. MEGA EVOLUTION!")}),
 # The rematches, after Badge 8.
 ("ROXANNE_5", "ROCK", {HIT: "Super effective again! I took notes on your {T} types.",
                        LAST: "My last POKéMON. {T} types have earned their own chapter."}),
 ("BRAWLY_5", "FIGHTING", {HIT: "There's that {T} punch! I've been waiting for it!",
                           LAST: "Last one! Your {T} wave just keeps on growing!"}),
 ("WATTSON_5", "ELECTRIC", {HIT: "Wahahahah! Your {T} types still know all my jokes!",
                            LAST: "One left! Your {T} types keep this old man young!"}),
 ("FLANNERY_5", "FIRE", {HIT: "That's the {T} team I remember! This time I'm ready!",
                         LAST: "One left! And I'm not nervous about {T} types anymore!"}),
 ("NORMAN_5", "NORMAL", {HIT: "That's the {T} team that beat me. It has grown.",
                         LAST: "One left. Your {T} types have come far. So have you."}),
 ("WINONA_5", "FLYING", {HIT: "Your {T} types strike with more grace than last time.",
                         LAST: "One pair of wings remains. How far your {T} types have come."}),
 ("TATE_AND_LIZA_5", "PSYCHIC", {HIT: "TATE: {T} types again, LIZA!\nLIZA: We practiced for this!",
                                 LAST: "TATE: Nobody's left to call!\nLIZA: {T} types did it again!"}),
 ("JUAN_5", "WATER", {HIT: "Encore! Your {T} types strike finer than before!",
                      LAST: "The curtain falls soon. What stars your {T} types are!"}),
]
# The rival's type always beats the player's, so theirs go by the fight instead: Rustboro (or Route 104), Route 110,
# Route 119, Lilycove, Ever Grande (and the lab after the credits). {F} is the rival's own type. On Route 103 they say
# nothing: one Pokémon, no last one to send out.
RIVAL_SLIDES = {
 HIT: ("Hey! {F} is supposed to beat {T}! How did you do that?",
       "Ugh. Did you train those {T} types just to get past {F}?",
       "Again? Everyone says {F} stops {T}. Everyone but you.",
       "I drilled for that hit! And your {T} types still landed it!",
       "There it is. I knew your {T} types had one of those ready."),
 LAST: ("My last one? No way. {T} types shouldn't get this far!",
        "One left. That's fine. {F} only needs one against {T}!",
        "Down to one. Your {T} team isn't the only stubborn one!",
        "One left?! I had an answer for every one of your {T} types!",
        "My last one. All that work, just for your {T} types. Come on!"),
 MEGA: (None, None, None, None, "You've got your {T} types. I've got this. MEGA EVOLUTION!"),
}

# What a boss says when the Pokémon that felled the most of the player's in the lost fight before this one falls
# (src/monotype/revenge.c, after "REVENGE!"): one box, two lines of text, by enum MonotypeMemory (monotype.h).
REVENGE = {
 "MONOTYPE_MEMORY_ROXANNE": "You reviewed your loss and found the answer. Full marks!",
 "MONOTYPE_MEMORY_BRAWLY": "Same wave, and this time you rode it! Nice comeback!",
 "MONOTYPE_MEMORY_WATTSON": "Wahahahah! You paid that one back with interest!",
 "MONOTYPE_MEMORY_FLANNERY": "You got it back?! And I thought it had your number!",
 "MONOTYPE_MEMORY_NORMAN": "It stopped you once. You did not let it stop you twice.",
 "MONOTYPE_MEMORY_WINONA": "You fell to it, yet faced it again. That was gracefully done.",
 "MONOTYPE_MEMORY_TATE_AND_LIZA": "TATE: They got it back, LIZA!\nLIZA: I saw that coming, TATE.",
 "MONOTYPE_MEMORY_JUAN": "Ah, the encore goes to you! What a splendid reversal.",
 "MONOTYPE_MEMORY_RIVAL": "Tch. You remembered that one? I was counting on it!",
 "MONOTYPE_MEMORY_MAXIE": "The same variable, another result. You have adapted.",
 "MONOTYPE_MEMORY_ARCHIE": "Ha! You had a score to settle, and you settled it!",
 "MONOTYPE_MEMORY_SIDNEY": "Oh, that's cold! You came back just for that one, huh?",
 "MONOTYPE_MEMORY_PHOEBE": "Ahahaha! The spirits said you'd be back for that one!",
 "MONOTYPE_MEMORY_GLACIA": "So a defeat only sharpened you. How very fine.",
 "MONOTYPE_MEMORY_DRAKE": "Hah! You looked your defeat in the eye. Well sailed!",
 "MONOTYPE_MEMORY_WALLACE": "You have turned a defeat into something beautiful.",
}

# The rival: competitive, a bit cocky, after the Champion's title. Map -> {label ending: text}; May's and Brendan's
# labels get the same words ("May/Brendan" in a key: the two names differ).
RIVAL = {
 "Route103": {
  "Route103Pokemon": "{RIVAL}: Three kinds of POKéMON on this route. All noted. Too easy…",
  "LetsBattle": "Oh. {PLAYER}.|So my dad handed you a POKéMON.|You know what I want? The CHAMPION's seat at the POKéMON LEAGUE. I've wanted it for years.|You only just got here, so you'll make a good warm-up.|Come on. One quick battle!",
  "Defeated": "Huh?! That…\nThat was a fluke!",
  "TimeToHeadBack": "{RIVAL}: Okay. So you can battle.|Don't get used to it. That was a friendly match, and I went easy.|Next time I'll bring a team built just to beat yours. Count on it.|…Dad's waiting. Race you back to the LAB.",
 },
 "RustboroCity": {
  "HiLetsRegister": "{RIVAL}: {PLAYER}. Is that a POKéNAV with MATCH CALL?|Hand it over. I'm putting my number in.|I want to know where you are on the day I'm ready to beat you.|… … … … … …",
  "PassedBrineyWantToBattle": "{RIVAL}: By the way, I passed MR. BRINEY in PETALBURG WOODS.|He must be headed home to his cottage by the sea.|Anyway. Remember what I said on ROUTE 103? I've rebuilt my whole team since then.|So battle me. Unless you're scared?",
  "MayOhHaventRaisedPokemonEnough/BrendanNoConfidenceInPokemon": "{RIVAL}: What, scared?|I knew it. Come find me when your POKéMON are ready to lose.",
  "WantToBattle": "{RIVAL}: Back for more?\nReady to battle?",
  "MayImNotGoingToLose/BrendanIWontGoEasy": "{RIVAL}: Good. One BADGE doesn't make you a TRAINER, {PLAYER}!",
  "Defeat": "What?!\nBut I planned for everything!",
  "MrBrineyHint": "{RIVAL}: Need a way to DEWFORD? MR. BRINEY has a boat. Go and ask him.",
 },
 "Route110": {
  "LetsBattle": "{RIVAL}: {PLAYER}! There you are.|I've been catching and training this whole time. My team's twice what it was in RUSTBORO.|Yours? Let's find out. No holding back!",
  "Defeated": "No way…\nAgain?!",
  "TakeThis": "{RIVAL}: …Fine. You won. This time.|Here. Take this. I don't want you saying I'm a sore loser.",
  "ExplainItemfinder": "{RIVAL}: That's a DOWSING MACHINE. If there's an item you can't see, it makes a sound.|Use it. You'll need all the help you can get, because I'm training twice as hard from today.|See you, {PLAYER}!",
 },
 "Route119": {
  "Intro": "{RIVAL}: {PLAYER}! Finally! I've been looking all over for you.|I'm headed for the POKéMON LEAGUE, same as you. Only one of us gets to be CHAMPION.|My team's bigger, meaner, and built to beat yours.|…Wait. You've just come out of the WEATHER INSTITUTE.|I want a fair fight, not a tired one. Hold still.",
  "LetsGo": "{RIVAL}: Ready? Too late. Go!",
  "Defeat": "Argh!\nHow do you keep doing that?!",
  "MayPresentForYou/BrendanIllGiveYouThis": "{RIVAL}: …Okay. You're good. I'll say it once.|Take this. I found two, so don't go thinking it's a prize.",
  "ExplainFly": "{RIVAL}: That's the HM for FLY. You've flown from town to town since MAUVILLE's BADGE, sure.|But taught as a move, it strikes from the sky in battle too.|Go and see your mom or something. I'll be training.|Next time, {PLAYER}, I win. Write it down.",
 },
 "LilycoveCity": {
  "ShoppingLetsBattle": "{RIVAL}: {PLAYER}. Shopping?|I'm stocking up for the POKéMON LEAGUE.|That's right. I'm going for the CHAMPION's seat. I told you so on ROUTE 103.|And I'm tired of you being in my way. Battle me. Right here.",
  "MayNotRaisingPokemon/BrendanNoConfidence": "{RIVAL}: Running away?|That's a first. I'll remember it.",
  "BattleMe": "{RIVAL}: Well?\nAre we doing this or not?",
  "WontBeBeaten": "{RIVAL}: This team has had every one of your weaknesses drilled into it. You're not winning this one!",
  "Defeat": "… … … … … … … …|Again! What am I missing?!",
  "GoingBackToLittleroot": "{RIVAL}: …I'm going home to LITTLEROOT for a while.|Not to quit. To train. Somewhere you aren't.",
  "YouGoingToCollectBadges": "{PLAYER}. Go and get your BADGES. All eight.|I'll be waiting at the door of the POKéMON LEAGUE with the best team I've ever built.|Don't you dare lose to anybody before me. See you!",
  "YouGoingToPokemonLeague": "{PLAYER}. You're headed for the POKéMON LEAGUE, right?|I'll be waiting at its door with the best team I've ever built.|Don't you dare lose to anybody before me. See you!",
  "YouGoingToBattleFrontier": "{PLAYER}. Off to the BATTLE FRONTIER, CHAMPION?|Enjoy the title while you have it. I'm still coming for it. See you!",
 },
 "EverGrandeCity": {
  "Intro": "{RIVAL}: {PLAYER}. You made it through VICTORY ROAD.|Good. I'd have been furious if somebody else had knocked you out.|I've waited at this door for you. Five POKéMON, a MEGA STONE, and every one of them raised to beat your type.|The CHAMPION's seat is mine.|But I'm not beating a worn-out team. Hold still.",
  "LetsGo": "{RIVAL}: There. Full strength. No excuses, for either of us.|This is the one that counts!",
  "Defeat": "Everything I had…\nAnd it still wasn't enough.",
  "PostBattle": "{RIVAL}: … … …|I've lost count of how many times that makes.|Fine. Go in there and take the title, {PLAYER}.|Then keep it warm, because I'm coming to take it from you.|…Go on. I'll be watching.",
 },
 "LittlerootTown_ProfessorBirchsLab": {
  "GotPokedexTooTakeThese": "{RIVAL}: So you got a POKéDEX, too.|Don't think that makes us even. I've had mine for ages.|…Here. Take these. I don't want any excuses when I beat you.",
  "CatchCutePokemonWithPokeBalls/CatchCoolPokemonWithPokeBalls": "{RIVAL}: Those are POKé BALLS. You'll need a full team to keep up with me.|I'm going to search every route for POKéMON that can beat yours.|Try not to fall too far behind.",
  "WhereShouldIGoNext": "{RIVAL}: Still here? I'm leaving in a minute.|The next time we battle, it won't be a friendly match.",
  "MayUpgradeSoCool/BrendanYouCanThankMe": "{RIVAL}: The NATIONAL Mode POKéDEX. For both of us.|Good. More POKéMON to look through for a way to beat you.",
  "TakeBreakFromFieldwork": "{RIVAL}: I'm helping Dad at the LAB for a while.|Fieldwork can wait. Beating you can't.",
  "MayWhatNextImStayingHere/BrendanPreferCollectingSlowly": "{RIVAL}: Dad wants help with the NATIONAL POKéDEX, so I'm based here for now.|Don't read anything into it. I still train every evening.",
  "HaveYouGoneToBattleFrontier": "{RIVAL}: {PLAYER}. Been to the BATTLE FRONTIER yet?|I hear even CHAMPIONS lose there.",
 },
 "LavaridgeTown": {
  "NiceBadgesTakeThis": "{RIVAL}: {PLAYER}. You have the LAVARIDGE BADGE already?|…Hmph. I was only in the hot springs for a day.|Take these. I don't want to hear that you lost to me because of a sandstorm.",
  "ExplainGoGogglesChallengeDad": "{RIVAL}: Those GO-GOGGLES get you through the desert on ROUTE 111.|PETALBURG is next for you, isn't it? Your own dad.|I'm going to challenge him, too. Let's see which of us he calls stronger.|See you!",
 },
 "OldaleTown": {
  "LetsGoBack": "{RIVAL}: Come on. My dad wants to see you at the LAB.|And don't tell him how that battle went!",
 },
 "Route104": {
  "WeShouldRegister": "{RIVAL}: {PLAYER}. So DEVON put MATCH CALL on your POKéNAV.|Then register me. I want to know where you are, so I know how far ahead I am.",
  "HowsYourPokedex": "{RIVAL}: So. How's your team coming along?",
  "MayMinesDecentLetsBattle/BrendanDoingGreatLetsBattle": "Mine's better than last time. A lot better.|Battle me and I'll prove it.",
  "MayHaventRaisedPokemon/BrendanNoConfidence": "{RIVAL}: No? Afraid your POKéMON aren't ready?|I'll be here when they are.",
  "LetsBattle": "{RIVAL}: Well? Ready to battle me now?",
  "Intro": "{RIVAL}: I've been waiting for this. Don't hold back, because I won't!",
  "Defeat": "Again?! I had this all planned out!",
  "PostBattle": "{RIVAL}: …You're good. I'll admit that much.|MR. BRINEY says a TRAINER should be friends with their POKéMON, not only battle with them.|Maybe that's what your team has that mine doesn't.|…I'll think about it.",
 },
 "EverGrandeCity_ChampionsRoom": {
  "Advice": "{RIVAL}: {PLAYER}! Don't you dare lose in there! Losing to you is my…",
  "MayItsAlreadyOver/BrendanYouveWon": "{RIVAL}: …Wait.|It's over? You've already won?!",
  "Congratulations": "{RIVAL}: What?! I ran all the way up here!|… … … … … … … …|…Fine. That room is yours. You earned it.|But I'm next, {PLAYER}. Remember that!",
 },
}


# Wally's first Pokémon for each player type (sWallyMons in src/monotype/monotype.c), as dialogue writes it.
# Ordinary people who talk about the player's type: `typeline LINE_…` in their script (src/monotype/lines.c).
# A string is one line for every type. A type and three strings choose by matchup against that type (the town's
# Gym), in the bosses' order. A dict has one line per player type.
# {T} is the player's type, {M} their mentor, {W} a type that beats {T}.
STORY = {
 "MOM": {
  "NORMAL": "MOM: NORMAL types are such good company. No fuss, no surprises.|A little like your father, really.",
  "FIGHTING": "MOM: FIGHTING types! Just make sure they do their sparring outside, dear.|I only just unpacked the good plates.",
  "FLYING": "MOM: FLYING types are lovely, but do keep the windows shut.|I found feathers in the laundry again.",
  "POISON": "MOM: POISON types… Well. They're yours, so I love them.|But they are not sleeping on the sofa.",
  "GROUND": "MOM: GROUND types are so steady and dependable.|Now, if only they'd wipe their feet at the door…",
  "ROCK": "MOM: ROCK types are sturdy little things, aren't they?|Mind the floorboards, dear. This house is new.",
  "BUG": "MOM: BUG types… I'll be honest, they made me jump at first.|But they grow up so fast. Like someone I know.",
  "GHOST": "MOM: I could swear something moved my slippers last night.|…Your GHOST types wouldn't know anything about that, would they?",
  "STEEL": "MOM: STEEL types are so shiny! I can almost see my face in them.|No polishing them with my good towels, though.",
  "FIRE": "MOM: FIRE types keep the house so cozy.|Just keep them away from the curtains, dear. Please.",
  "WATER": "MOM: WATER types are so soothing to watch.|But the bath is for people. We've talked about this.",
  "GRASS": "MOM: GRASS types! The garden has never looked better.|Do thank them for me, dear.",
  "ELECTRIC": "MOM: The TV flickers whenever your ELECTRIC types are home.|It's fine. I just miss the end of my shows.",
  "PSYCHIC": "MOM: I was about to ask if you were hungry, and your PSYCHIC types were already looking at the kitchen.|That's a little unsettling, dear.",
  "ICE": "MOM: ICE types are wonderful in summer.|In winter, though, they sleep in your room. Not the hallway.",
  "DRAGON": "MOM: DRAGON types! Your father says those are the hardest to raise.|You always did pick the difficult way, dear.",
  "DARK": "MOM: People say DARK types are trouble, but yours have such good manners.|They take after their TRAINER.",
  "FAIRY": "MOM: FAIRY types are just darling!|…Though I notice it's always my cookies that go missing.",
 },
 "MOM_BADGE5": "MOM: Your father called. He said your {T} types beat him fair and square.|He tried to sound stern about it. He was so proud, dear.",
 "MOM_CHAMPION": "MOM: My child, the CHAMPION, with nothing but {T} types!|I've told everyone in LITTLEROOT. Some of them twice.",
 "BIRCH": "PROF. BIRCH: And you're sticking to {T} types, all the way?|Nobody has ever sent me field notes like that. Whatever you learn about {T} types out there, I want to hear it!",
 # In the LAB, after the starter: nobody else speaks of the mentor before they wait in OLDALE (TXT-031).
 "BIRCH_MENTOR": "PROF. BIRCH: Oh, and I wrote to a friend of mine, {M}.|{M} has trained {T} types all their life.|Look for them in OLDALE TOWN's POKéMON CENTER. It's on your way!",  # three boxes of two lines: no sentence is cut by a scroll
 "NORMAN_WAIT": "DAD: {T} types, hm? One type means one set of weak points, and every TRAINER will know them. {W} types above all.|Don't hide from that. Prepare for it.",
 "NORMAN_BEATEN": "DAD: I tell my challengers about the TRAINER who came through here with only {T} types.|They never believe the part where I lost.",
 "NORMAN_CHAMPION": "DAD: The CHAMPION uses {T} types, and took a BADGE from this GYM on the way.|…I may have mentioned whose child that is. Once or twice.",
 "SCOTT": "SCOTT: Hold on. Are those all {T} types?|A TRAINER with a theme! I like that. I'll remember you.",
 "WALLY_VERDANTURF": "WALLY: Your {T} types were so strong… and they never took their eyes off you.|I want my own POKéMON to trust me like that.",
 "WALLY_FORTREE": "WALLY: I think about your {T} types a lot. They're why I chose {T} types, too.|One type, and you never gave up on it. I want to be that sure of my POKéMON.",
 "WALLY_MOSSDEEP": "WALLY: People here talk about a TRAINER who only uses {T} types.|I tell them, 'I know! That's who helped me catch my first POKéMON.'",
 "BIRCH_STUDY": {
  "NORMAL": "PROF. BIRCH: My question was simple. What happens when a TRAINER gives everything to one type?|Your NORMAL types had no special trick to lean on. So they leaned on you, and you on them. That was enough to beat everyone.|So that is my conclusion. One type is not a limit. It is a bond.|Thank you, {PLAYER}. This study has your name on it, next to mine.|Of course, a good study should be repeated. With another type, perhaps?|…I'm joking. Mostly.",
  "FIGHTING": "PROF. BIRCH: My question was simple. What happens when a TRAINER gives everything to one type?|Your FIGHTING types trained harder each time they met a foe they shouldn't beat. And then they beat it.|So that is my conclusion. One type is not a limit. It is a bond.|Thank you, {PLAYER}. This study has your name on it, next to mine.|Of course, a good study should be repeated. With another type, perhaps?|…I'm joking. Mostly.",
  "FLYING": "PROF. BIRCH: My question was simple. What happens when a TRAINER gives everything to one type?|Your FLYING types should have fallen to the first thunderbolt. Instead they learned to strike before it came.|So that is my conclusion. One type is not a limit. It is a bond.|Thank you, {PLAYER}. This study has your name on it, next to mine.|Of course, a good study should be repeated. With another type, perhaps?|…I'm joking. Mostly.",
  "POISON": "PROF. BIRCH: My question was simple. What happens when a TRAINER gives everything to one type?|People flinch from POISON types. You never did, not once, and my notes show they fought twice as hard for it.|So that is my conclusion. One type is not a limit. It is a bond.|Thank you, {PLAYER}. This study has your name on it, next to mine.|Of course, a good study should be repeated. With another type, perhaps?|…I'm joking. Mostly.",
  "GROUND": "PROF. BIRCH: My question was simple. What happens when a TRAINER gives everything to one type?|Your GROUND types met water and grass at every turn and never lost their footing. Steady TRAINER, steady POKéMON.|So that is my conclusion. One type is not a limit. It is a bond.|Thank you, {PLAYER}. This study has your name on it, next to mine.|Of course, a good study should be repeated. With another type, perhaps?|…I'm joking. Mostly.",
  "ROCK": "PROF. BIRCH: My question was simple. What happens when a TRAINER gives everything to one type?|ROCK types have more weak points than almost any other. Yours simply refused to break. I can't put that in a chart, but I saw it.|So that is my conclusion. One type is not a limit. It is a bond.|Thank you, {PLAYER}. This study has your name on it, next to mine.|Of course, a good study should be repeated. With another type, perhaps?|…I'm joking. Mostly.",
  "BUG": "PROF. BIRCH: My question was simple. What happens when a TRAINER gives everything to one type?|Everyone says BUG types peak early. Yours kept growing all the way to the CHAMPION's room. I'll have to rewrite a textbook.|So that is my conclusion. One type is not a limit. It is a bond.|Thank you, {PLAYER}. This study has your name on it, next to mine.|Of course, a good study should be repeated. With another type, perhaps?|…I'm joking. Mostly.",
  "GHOST": "PROF. BIRCH: My question was simple. What happens when a TRAINER gives everything to one type?|GHOST types are said to keep their distance from people. Yours followed you to the top of the LEAGUE. Half my notes are about that.|So that is my conclusion. One type is not a limit. It is a bond.|Thank you, {PLAYER}. This study has your name on it, next to mine.|Of course, a good study should be repeated. With another type, perhaps?|…I'm joking. Mostly.",
  "STEEL": "PROF. BIRCH: My question was simple. What happens when a TRAINER gives everything to one type?|STEEL types are slow to trust, the books say. Yours took every hit meant for the team without being asked.|So that is my conclusion. One type is not a limit. It is a bond.|Thank you, {PLAYER}. This study has your name on it, next to mine.|Of course, a good study should be repeated. With another type, perhaps?|…I'm joking. Mostly.",
  "FIRE": "PROF. BIRCH: My question was simple. What happens when a TRAINER gives everything to one type?|FIRE types burn out fast in careless hands. Yours burned steady from ROUTE 101 to the LEAGUE.|So that is my conclusion. One type is not a limit. It is a bond.|Thank you, {PLAYER}. This study has your name on it, next to mine.|Of course, a good study should be repeated. With another type, perhaps?|…I'm joking. Mostly.",
  "WATER": "PROF. BIRCH: My question was simple. What happens when a TRAINER gives everything to one type?|WATER types take the shape of whatever holds them. Yours took after their TRAINER: stubborn. I mean that kindly.|So that is my conclusion. One type is not a limit. It is a bond.|Thank you, {PLAYER}. This study has your name on it, next to mine.|Of course, a good study should be repeated. With another type, perhaps?|…I'm joking. Mostly.",
  "GRASS": "PROF. BIRCH: My question was simple. What happens when a TRAINER gives everything to one type?|GRASS types have five ways to wilt. Yours grew toward every one of them and came through.|So that is my conclusion. One type is not a limit. It is a bond.|Thank you, {PLAYER}. This study has your name on it, next to mine.|Of course, a good study should be repeated. With another type, perhaps?|…I'm joking. Mostly.",
  "ELECTRIC": "PROF. BIRCH: My question was simple. What happens when a TRAINER gives everything to one type?|ELECTRIC types are quick to spark and quick to tire. Yours never tired while you were watching. I checked.|So that is my conclusion. One type is not a limit. It is a bond.|Thank you, {PLAYER}. This study has your name on it, next to mine.|Of course, a good study should be repeated. With another type, perhaps?|…I'm joking. Mostly.",
  "PSYCHIC": "PROF. BIRCH: My question was simple. What happens when a TRAINER gives everything to one type?|PSYCHIC types read their TRAINER's mind, they say. I think yours simply liked what they found there.|So that is my conclusion. One type is not a limit. It is a bond.|Thank you, {PLAYER}. This study has your name on it, next to mine.|Of course, a good study should be repeated. With another type, perhaps?|…I'm joking. Mostly.",
  "ICE": "PROF. BIRCH: My question was simple. What happens when a TRAINER gives everything to one type?|ICE types are the hardest of all to defend with. Yours never needed to. They trusted you to strike first.|So that is my conclusion. One type is not a limit. It is a bond.|Thank you, {PLAYER}. This study has your name on it, next to mine.|Of course, a good study should be repeated. With another type, perhaps?|…I'm joking. Mostly.",
  "DRAGON": "PROF. BIRCH: My question was simple. What happens when a TRAINER gives everything to one type?|DRAGON types obey only a TRAINER they respect. Yours obeyed from the very first day. I still can't explain it.|So that is my conclusion. One type is not a limit. It is a bond.|Thank you, {PLAYER}. This study has your name on it, next to mine.|Of course, a good study should be repeated. With another type, perhaps?|…I'm joking. Mostly.",
  "DARK": "PROF. BIRCH: My question was simple. What happens when a TRAINER gives everything to one type?|DARK types are called selfish. Yours fought dirty for one reason only: so that you wouldn't lose.|So that is my conclusion. One type is not a limit. It is a bond.|Thank you, {PLAYER}. This study has your name on it, next to mine.|Of course, a good study should be repeated. With another type, perhaps?|…I'm joking. Mostly.",
  "FAIRY": "PROF. BIRCH: My question was simple. What happens when a TRAINER gives everything to one type?|FAIRY types pick their friends carefully. Yours picked once and never looked elsewhere.|So that is my conclusion. One type is not a limit. It is a bond.|Thank you, {PLAYER}. This study has your name on it, next to mine.|Of course, a good study should be repeated. With another type, perhaps?|…I'm joking. Mostly.",
 },
 "PETALBURG_TYPES": "For example, your {T} types have to watch out for {W} types.|But {T} types have foes of their own to beat. Learn both lists by heart!",
 "MAXIE_SORRY": "MAXIE: You held to {T} types the whole way, and they followed you gladly.|I held the power of a continent and could not make it listen. …I see the difference now.",
 "MENTOR_STORM": "{M}: {PLAYER}. The GYM LEADERS and I will keep these people safe.|This storm needs someone who has passed the trials. That means you and your {T} types. Go on.",
 "MENTOR_CALM": "{M}: …It listened to you.|I taught you {T} types. I never taught you that. Well done, {PLAYER}.",
 "MENTOR_GOODBYE": {
  "NORMAL": "WHITNEY: CHAMPION?! You're the CHAMPION?! Waaah!|I'm not crying! I'm just really, really happy! Come visit me, okay? Bring your NORMAL types!",
  "FIGHTING": "CHUCK: CHAMPION! WAHAHAHAH! I knew it the day I couldn't throw you!|I'm going home to train under my waterfall. Come find me when you want a real workout!",
  "FLYING": "FALKNER: CHAMPION {PLAYER}. Your FLYING types reached the top of the sky.|I'm going home to tell my father about you. He would have wanted to meet you.",
  "POISON": "JANINE: CHAMPION… You really did get there before me.|Fine! I'm going home to train twice as hard. Next time, I teach you a lesson! Fwahaha!",
  "GROUND": "CLAY: CHAMPION, huh. Hrmph. Told ya there was a title down there.|I got a mine to run back home. You ever want a job, kid… you won't. But the offer stands.",
  "ROCK": "BROCK: CHAMPION {PLAYER}. Solid as bedrock, from start to finish.|I'm heading home. My brothers and sisters want every detail. I'll save you some stew.",
  "BUG": "BUGSY: A BUG-type CHAMPION! It's in the record books now. I checked!|I'm going home to rewrite my whole study. Chapter one is about you, {PLAYER}!",
  "GHOST": "MORTY: CHAMPION {PLAYER}. I did not foresee it. I only hoped.|I'm going back to my tower. For once, I'm glad not to know what happens next.",
  "STEEL": "JASMINE: …You're the CHAMPION. I watched all of it. Quietly.|I'm going home to my lighthouse now. …I'll leave the light on for you, {PLAYER}.",
  "FIRE": "BLAINE: CHAMPION! Full marks! Top of the class!|One last riddle. What burns on after the teacher goes home? …A student! Hah! Take care, {PLAYER}!",
  "WATER": "MISTY: CHAMPION {PLAYER}! Okay, now I'm emotional. A little!|I'm heading home to my GYM. Come and swim sometime. I'll race you, and that one I won't lose!",
  "GRASS": "ERIKA: CHAMPION {PLAYER}. Oh, my. What a lovely bloom that was.|I shall return to my garden. The tea will be waiting whenever you visit.",
  "ELECTRIC": "LT. SURGE: CHAMPION! Outstanding, soldier! Mission complete!|I'm shipping out for home. You ever need backup, you call me. That's an order!",
  "PSYCHIC": "SABRINA: CHAMPION {PLAYER}. You surprised me. Few people can.|I am going home. I will not look at your future. It is better as a surprise.",
  "ICE": "PRYCE: CHAMPION. Hm. Fifty years of teaching, and at last a spring like this one.|I am going home to my lake. Do not let it go to your head, {PLAYER}. …Well done.",
  "DRAGON": "CLAIR: CHAMPION. Hmph. I suppose I taught you well.|I'm going home to train. Don't get comfortable on that throne, {PLAYER}. I may come for it.",
  "DARK": "KAREN: CHAMPION {PLAYER}. With your favorites, the whole way. Just how I like it.|I'm heading home. If anyone says DARK types can't be heroes, send them to me.",
  "FAIRY": "VALERIE: CHAMPION {PLAYER}. How dazzling you were.|I shall go home and tell my POKéMON of it. I think they will understand, even if I say it badly.",
 },
 "QUEST_KINDS_ASK": "I just love {T} types! I keep a scrapbook of them.|If you ever have three different {T} types with you, show me! Please?",
 "QUEST_KINDS_WAIT": "Three different {T} types, all in your party. I can wait!",
 "QUEST_KINDS_DONE": "One, two, three different {T} types! Oh, they're wonderful together.|Here, take these. Go and find more!",
 "QUEST_KINDS_THANKS": "Three {T} types at once… I still think about it.",
 "QUEST_MOVE_ASK": "One type? Then every foe knows your weak spot. {W} types must be a nightmare for you.|Unless… Show me a POKéMON of yours with an attack of any type but {T}. Then I'll believe you can cope.",
 "QUEST_MOVE_WAIT": "An attack of any type but {T}. TMs are the quickest way. Show me when one of yours knows one.",
 "QUEST_MOVE_DONE": "An attack of another type, on a team of {T} types! Now {W} types have to think twice.|That's how a specialist survives. Take these.",
 "QUEST_MOVE_THANKS": "One type of POKéMON, many types of moves. Remember that when you meet {W} types.",
 "QUEST_LEVEL_ASK": "I raised {T} types for forty years. People told me they would never be strong.|Humor an old TRAINER. When one of yours reaches Lv. 40, come and show me.",
 "QUEST_LEVEL_WAIT": "Lv. 40. It takes patience. {T} types are worth it.",
 "QUEST_LEVEL_DONE": "Ah… Look at that. Strong, and proud of it.|That's what {T} types become when someone believes in them. These are for you.",
 "QUEST_LEVEL_THANKS": "Keep raising them. {T} types repay every hour you give.",
 "QUEST_SIX_ASK": "I've heard of you! The TRAINER with nothing but {T} types!|Can you really fill a whole party with them? Six different ones? I have to see that.",
 "QUEST_SIX_WAIT": "Six different {T} types, side by side. I'll be right here!",
 "QUEST_SIX_DONE": "Six different {T} types, side by side! It IS true!|I'll be telling this story for years. Please, take this.",
 "QUEST_SIX_THANKS": "Six {T} types… Even {M} would be impressed.",
 "EXCHANGE_OFFER": "I'm one of PROF. BIRCH's aides. He studies every POKéMON you catch that isn't {T} type.|Send him three of those, and he'll raise one of the {T} type for you in his LAB. You choose which!",
 "EXCHANGE_EXPLAIN": "I'm one of PROF. BIRCH's aides. He studies every POKéMON you catch that isn't {T} type.|Once three of those are in your PC, send them to him through me, and choose any {T} type you like in return.|He can do that once now, and once more for every BADGE you earn.",
 "DEN_MENTOR": "{M}: I keep an eye on the totems here. They make fine training partners.|Bring me a BOTTLE CAP and I'll Hyper Train one of your {T} types: one stat, raised to its very best.|The den leaves one some days. With all eight BADGES, the GYM LEADERS give them for rematches, and a GOLD one when all eight have lost.",
 "DEN_SIGN": "TOTEM DEN|Once a day, a totem of the {T} type waits in these woods to test a TRAINER with three BADGES.|Beat it or catch it, and it leaves a gift.",
 "NURSE": "Oh! Every one of your POKéMON is {T} type?|We don't see that often. We'll take extra good care of them.",
 "LITTLEROOT": "And now there's you, setting out with nothing but {T} types.|The PROF. will want to hear all about that.",
 "OLDALE": "Hm? All your POKéMON are {T} types?|Then I'd save often, if I were you. {W} types are everywhere.",
 "PETALBURG": ("NORMAL",
  "Psst. You use {T} types? NORMAN's NORMAL types hate those.|Don't tell him I said so.",
  "{T} types against NORMAN? His POKéMON have no weak spot you can hit.|You'll just have to out-train him.",
  "{T} types against NORMAN? His POKéMON have no weak spot you can hit.|You'll just have to out-train him."),
 "RUSTBORO": ("ROCK",
  "You use {T} types? Lucky you! ROXANNE's ROCK types won't enjoy that at all.",
  "You only use {T} types? At least you're not as badly off as I am against all that ROCK.",
  "You only use {T} types? Then you know just how I feel about ROCK types."),
 "DEWFORD": ("FIGHTING",
  "The newest thing here? Whispers that a TRAINER with {T} types came to knock BRAWLY off his board.",
  "A TRAINER with only {T} types… That could get trendy here. Everything does.",
  "{T} types against BRAWLY's FIGHTING types? If you win, DEWFORD will talk about it for a week."),
 "SLATEPORT": "My, a whole collection of {T} types! How lovely.|I should start one myself… and there goes my money again.",
 "MAUVILLE": ("ELECTRIC",
  "We get all sorts, but a specialist in {T} types? WATTSON won't be laughing for long.",
  "We get all sorts, but a TRAINER with only {T} types is a new one.",
  "We get all sorts. But {T} types, in WATTSON's GYM? You're braver than most."),
 "VERDANTURF": "They say the air here is good for {T} types, too.|…Actually, I just made that up. But yours do look happy.",
 "FALLARBOR": "Only {T} types, is it? I hear {M} started out the same way.|One type, and a great deal of stubbornness.",
 "LAVARIDGE": ("FIRE",
  "…But {T} types beat FIRE types, don't they? Please go easy on her.",
  "Your {T} types look strong, too. A little bit.",
  "She'll roast your {T} types. Sorry, but she will."),
 "FORTREE": ("FLYING",
  "WINONA's birds rule the sky here. I'd love to see your {T} types bring them down a branch or two.",
  "You only keep {T} types? Do they come in through windows, too?",
  "{T} types, up here? WINONA's birds will watch you all the way to the GYM."),
 "LILYCOVE": "Back home, every GYM LEADER sticks to one type. You and your {T} types would fit right in.|You've met {M}, haven't you? I can tell.",
 "MOSSDEEP": ("PSYCHIC",
  "TATE and LIZA always know what I'm thinking. I bet they can't read your {T} types so easily.",
  "TATE and LIZA say a TRAINER and their POKéMON should think as one.|With only {T} types, maybe you do.",
  "TATE and LIZA will see your {T} types coming. They always do. Be careful, okay?"),
 "SOOTOPOLIS": ("WATER",
  "Our GYM's WATER types have never liked {T} types. You may be the first challenger in years to worry them.",
  "You crossed the sea and dived beneath it with only {T} types? Then you've earned your GYM battle.",
  "{T} types, in a city inside the sea? You've come a long way to make things hard for yourself."),
 "PACIFIDLOG": "Do your {T} types like the water?|Mine don't mind it, as long as the logs hold still.",
 "EVER_GRANDE": "Everyone who reaches this place has a story. Yours is {T} types, from start to finish.|I hope it ends well.",
 # Norman with one to three Badges, after NORMAN_WAIT: the base game's lines there never say what opens his doors.
 "NORMAN_FOUR": "DAD: Those doors open at four BADGES. I'll battle you then.",
 # In the LAB, after BIRCH_MENTOR: where the quest log is, which no other scene of the first hour names (TXT-038).
 "BIRCH_QUESTS": "PROF. BIRCH: Your menu has QUESTS.\nNext Step there says where to go.",
}

# Scenes rewritten for the story pass: map -> text label (after "MAP_Text_") -> dialogue.
# Maxie and Archie are wrong but sincere: each thinks he is making room to live.
SCENES = {
 # Before the League (docs/DESIGN.md, Decided Dec 18): the legendary spots, the Leaders' word and the official.
 "TerraCave_End": {
  "MaxieIntro": "MAXIE: …{PLAYER}. I thought it might be you.|The land stirred again, and my instruments led me here. I told myself I came only to observe.|That was not the whole truth. The old hunger spoke, one last time.|So battle me. Remind me why I stopped.",
  "MaxieDefeat": "…Yes. That is the answer I came for.",
  "MaxieLeaves": "MAXIE: What sleeps ahead does not answer to me. I doubt it ever would have.|It has waited for someone who listens. Go and meet it, {PLAYER}.|Those who still wear our colours out there: I shall call them back. The ones who still listen.|I shall return to the work of mending. Farewell.",
 },
 "MarineCave_End": {
  "ArchieIntro": "ARCHIE: Bwahaha! {PLAYER}! Should've known you'd sniff this place out too.|The sea started acting up again, so I dove after it. Just to keep watch, I said.|…Truth is, kid, part of me still wanted it. One last time.|So fight me! Knock that last bit of fool out of me!",
  "ArchieDefeat": "Bwahaha… That did it. Clean out of me.",
  "ArchieLeaves": "ARCHIE: Whatever's sleeping in there, it's not mine to take. Never was.|It's been waiting on somebody with a code. Go say hello, scamp.|And I'll round up my lot out there. The ones who'll still hear it from me.|Me, I've got a sea to look after the honest way. So long!",
 },
 # The grunts at the six spots (Decided Dec 18, 16:30): members who did not give up when their bosses did.
 "TerraCave_Entrance": {
  "Grunt1Intro": "The boss went soft, but the land still needs waking! Whatever sleeps in here is TEAM MAGMA's!",
  "Grunt1Defeat": "Beaten by the same kid. Again.",
  "Grunt1After": "The boss walked past us without a word. He's further in.|…He looked tired.",
  "Grunt2Intro": "MAXIE says the plan is over. I say he forgot what we promised each other!",
  "Grunt2Defeat": "Maybe I'm the one who forgot…",
  "Grunt2After": "If the boss tells me to go home himself, I'll go.",
 },
 "DesertRuins": {
  "Grunt1Intro": "These ruins opened on their own. That's a sign: TEAM MAGMA isn't finished!",
  "Grunt1Defeat": "Some sign…",
  "Grunt1After": "The wall back there? Shut tight. None of us could read the dots on it.",
  "Grunt2Intro": "No orders came, so I gave myself some: guard the ruin!",
  "Grunt2Defeat": "Guard duty's over, I guess.",
  "Grunt2After": "MAXIE disbanded us by letter. A letter! I wanted to hear it from him.",
 },
 "AncientTomb": {
  "Grunt1Intro": "A legend of the land is shut in here. The land should have it back!",
  "Grunt1Defeat": "I can't even open the wall…",
  "Grunt1After": "You can read those dots? …Figures.",
  "Grunt2Intro": "We were going to make more land for everyone. Was that so wrong?",
  "Grunt2Defeat": "…The way we did it, maybe.",
  "Grunt2After": "People in LAVARIDGE were kind to me. I never knew what to do with that.",
 },
 "MarineCave_Entrance": {
  "Grunt1Intro": "ARCHIE quit on the dream, but I didn't! The thing in this cave is gonna finish what we started!",
  "Grunt1Defeat": "Glub… Washed out.",
  "Grunt1After": "The boss dove in ahead of us. Didn't even yell.|That's the part that scares me.",
  "Grunt2Intro": "You again?! Every time the sea's about to be ours, there's you!",
  "Grunt2Defeat": "And every time, this.",
  "Grunt2After": "…You think the boss'd take me on for an honest boat crew?",
 },
 "IslandCave": {
  "Grunt1Intro": "Hands off! Whatever's behind that wall belongs to TEAM AQUA, boss or no boss!",
  "Grunt1Defeat": "Sunk again!",
  "Grunt1After": "We've stood here two days. The wall didn't budge.|You gonna show us how it's done?",
  "Grunt2Intro": "The boss says the sea's fine as it is. Since when?!",
  "Grunt2Defeat": "Since you, I guess.",
  "Grunt2After": "I joined up because I liked the sea. Kind of lost track of that part.",
 },
 "CaveOfOrigin_1F": {
  "Grunt1Intro": "This cave is where the big ones belong. One will wake here, and this time we'll be ready!",
  "Grunt1Defeat": "Not ready.",
  "Grunt1After": "SOOTOPOLIS folk keep bringing us tea. Hard to stay mad in this town.",
  "Grunt2Intro": "Something of the old power settled back in here. I can feel it in my teeth!",
  "Grunt2Defeat": "Ow. My teeth.",
  "Grunt2After": "Go on down. It's not going to listen to the likes of me anyway.",
 },
 "FortreeCity_Gym": {
  "WinonaPreRematch": "WINONA: We humans can never escape gravity's pull on the ground.|But by striving for excellence, we have the power to soar!|You hold all eight BADGES now, and still you climb.|Please, allow me to see your power at full flight!",
 },
 "SootopolisCity_Gym_1F": {
  "JuanLeagueAsks": "JUAN: One thing more, before you fly off to EVER GRANDE.|Since the storm over our city, the LEAGUE asks more than BADGES of a challenger.|You must face three of HOENN's legendary POKéMON. And four of us GYM LEADERS must vouch for you, after a rematch at our full strength.|They say something stirs in the CAVE OF ORIGIN again. A fine place to begin, no?|As for my word: return whenever you wish. I shall not go easy.",
 },
 "SlateportCity_OceanicMuseum_2F": {
  "ArchieWarning": "We are TEAM AQUA, and we love the sea!|And I am TEAM AQUA's leader, ARCHIE!|What makes you interfere with us?|…No! You can't be! You're not one of TEAM MAGMA?|Wait, that can't be right. You're not dressed for the part.|… … … … … …\n… … … … … …|Listen, kid. Every living thing came out of the sea.|And what do people do with it? Fill it in. Build on it. Pour their waste into it.|The POKéMON out there lose a little more of their home every year. Nobody asks them.|So TEAM AQUA will give the sea back what was taken, and more. A wider sea, with room for all of them.|You're too young to see it yet. That's fine.|But I warn you: stay out of our way. I won't go easy on anyone who blocks it. Not even a kid.",
 },
 "MtChimney": {
  "MaxieIntro": "MAXIE: Hm? Who are you?|… … … … … …\n… … … … … …|I'd heard ARCHIE bemoaning a child who's been meddling in TEAM AQUA's affairs.|It must be you he meant.|Humph! So now you mean to interfere with TEAM MAGMA?|Then listen, and think.|Everything people and POKéMON have built, they built on land. Homes. Fields. Nests.|And HOENN is drowning in sea. Its towns cling to scraps of shore. Its POKéMON crowd onto what is left.|More land means room to live, for everyone. That is not cruelty. It is arithmetic.|What sleeps in this mountain can give us that land…|…I have said more than you needed to hear.|No matter! I'll teach you what comes of meddling in our design!",
 },
 "MagmaHideout_4F": {
  "MaxieImGoingAfterGroudon": "MAXIE: There has to be some reason why GROUDON fled…|That's what you're trying to say, aren't you?|… … … … … …\n… … … … … …|Humph… I calculated everything. The ORB, the magma, the very hour.|I did not calculate that it would simply ignore me.|No matter. With GROUDON gone, I have no more use for this volcano.|I am going after it. This is where we part!",
 },
 "SeafloorCavern_Room9": {
  "ArchieYouMustDisappear": "ARCHIE: I'm surprised you chased me all the way down here.|You've got guts, kid. I mean that.|But I have waited my whole life for this day. A sea wide enough for every POKéMON in it.|I can't let anyone stop that. Not even you!",
 },
 "SootopolisCity": {
  "AfterAllOurScheming": "MAXIE: So there was a POKéMON that even GROUDON and KYOGRE would heed…|After all our scheming and frantic effort, one POKéMON puts everything right, as if nothing had happened…|Fu… Fuhahaha…|I measured everything except how small we are.",
  "ExplainWaterfallGoToGym": "That HIDDEN MACHINE contains WATERFALL.|If you have the RAIN BADGE, your POKéMON can force their way up waterfalls. They need not even learn the move.|And where does one get the RAIN BADGE? You know, don't you?|That's right! You have to beat the SOOTOPOLIS GYM LEADER.|When you're all set to go, step through that door.",
 },
 "MtPyre_Summit": {
  "MaxieSilence": "MAXIE: {PLAYER}…|… … … … … …\n… … … … … …|We have returned the ORBS. Both of them.|I told myself that more land meant more room to live. I never asked what it would cost.|HOENN nearly paid that price. You stopped it. Not I.",
  "ArchieSorry": "ARCHIE: Don't look at me like that, kid. I know.|I wanted to give the sea's POKéMON a bigger home. I nearly took everyone else's to do it.|TEAM AQUA is done with all that. We'll find another way to help the sea. A slower one.|…Thanks. For stopping us.",
 },
 "PetalburgCity_Gym": {
  "ExplainBalanceBadgeTakeThis": "DAD: With that BADGE, the DEFENSE of all your POKéMON will increase.|It also lets your POKéMON carry you over water. The BADGE is all they need: they don't have to learn SURF.|This is my gift to you. {PLAYER}, I'm sure you can use it correctly.",
 },
 "RustboroCity_CuttersHouse": {
  "ExplainCut": "That HIDDEN MACHINE, or HM for short, is CUT.|An HM move is one that POKéMON can use outside of battle.|Once you have the STONE BADGE, any of your POKéMON can chop down thin trees. It doesn't even have to learn CUT.|Teach it only if you want the move in battle.",
 },
 "GraniteCave_1F": {
  "ExplainFlash": "That hidden move is FLASH. It lights up even the inky darkness of caves.|With the GYM BADGE from DEWFORD's POKéMON GYM, any of your POKéMON can do it without learning the move.",
 },
 "Route118": {
  "CanCrossRiversWithSurf": "Even if there isn't a boat, you can cross rivers and the sea on a POKéMON's back.|All you need is the BADGE from PETALBURG's GYM.|POKéMON can be counted on to do so much!",
 },
 "MauvilleCity": {
  "WallyWeCanBeatAnyone": "WALLY: I'm not pushing it.|If I combine forces with {WM}, we can beat anyone!",
 },
 "VerdanturfTown_WandasHouse": {
  "StrongerSpeech": "WALLY: I lost to you, {PLAYER}, but I'm not feeling down anymore.|Because I have a new purpose in life. Together with my {WM}, I'm going to challenge POKéMON GYMS and become a great TRAINER.|Please watch me, {PLAYER}. I'm going to be stronger than you.|When I do, I'm going to challenge you to another battle.",
 },
}

# Words as wide as the longest thing each placeholder can stand for, to wrap by.
# Other texts, by file and full label: the rival's and Wally's lines outside the maps' own Text_ names.
TEXTS = {
 "data/maps/EverGrandeCity/scripts.inc": {
  "EverGrandeCity_Text_OfficialNotYet": "I'm with the POKéMON LEAGUE. VICTORY ROAD is closed to you for now.|Since the storm over SOOTOPOLIS, the LEAGUE wants its challengers to know HOENN's legends first-hand.|Face three of HOENN's legendary POKéMON. So far you have faced {STR_VAR_1} of them.|And four GYM LEADERS must vouch for you after a rematch at their full strength. So far, {STR_VAR_2} of them have.|Your QUESTS will point the way.",
  "EverGrandeCity_Text_OfficialGoAhead": "Three legends faced, and four GYM LEADERS vouch for you.|The LEAGUE has nothing more to ask. VICTORY ROAD is open.|One word of advice: the LEAGUE's hall has a shop, and it's the last one.|Stock up on REVIVES before you face the ELITE FOUR. Good luck, challenger.",
 },
 "data/maps/EverGrandeCity_PokemonLeague_1F/scripts.inc": {
  "EverGrandeCity_PokemonLeague_1F_Text_GoForth": "TRAINER! Beyond this door there is no shop. If you need REVIVES, buy them at the counter here.|Believe in yourself and your POKéMON, and go forth!",
 },
 "data/maps/LittlerootTown_MaysHouse_2F/scripts.inc": {
  "RivalsHouse_2F_Text_MayWhoAreYou": "Huh? Who are you?|…Oh. You're {PLAYER}. The GYM LEADER's kid who moved in next door.|I'm {RIVAL}. My dad is PROF. BIRCH. He says you're joining his study: one type, the whole way.|Good. I've wanted a real rival for ages. Everyone around here is too easy.|I'm going to be the CHAMPION of HOENN. Remember that.|…Oh, no! I'm supposed to be helping Dad on ROUTE 101! See you!",
  "RivalsHouse_2F_Text_BrendanWhoAreYou": "Huh? Who are you?|…Oh. You're {PLAYER}. The GYM LEADER's kid who moved in next door.|I'm {RIVAL}. My dad is PROF. BIRCH. He says you're joining his study: one type, the whole way.|Good. I've wanted a real rival for ages. Everyone around here is too easy.|I'm going to be the CHAMPION of HOENN. Remember that.|…Oh, no! I'm supposed to be helping Dad on ROUTE 101! See you!",
  "RivalsHouse_2F_Text_MayJustCheckingMyPokedex": "{RIVAL}: {PLAYER}?! Knock first!|I'm going over my notes. Every battle we've had is in here.|I'll find what I'm missing. Then you'll see.",
  "RivalsHouse_2F_Text_BrendanJustCheckingMyPokedex": "{RIVAL}: {PLAYER}?! Knock first!|I'm going over my notes. Every battle we've had is in here.|I'll find what I'm missing. Then you'll see.",
  "RivalsHouse_2F_Text_MayWhereShouldIGoNext": "{RIVAL}: Don't read my notes!|…You'll see what's in them soon enough. In battle.",
  "RivalsHouse_2F_Text_BrendanWhereShouldIGoNext": "{RIVAL}: Don't read my notes!|…You'll see what's in them soon enough. In battle.",
 },
 "data/text/match_call.inc": {
  "MatchCall_Text_May1": "{RIVAL}: {PLAYER}. Where are you now?|…Never mind, don't tell me. I'll get ahead of you anyway.|I saw MR. BRINEY out at sea with PEEKO. Retired, and still sailing. I get that.",
  "MatchCall_Text_May2": "{RIVAL}: Ever notice that SLATEPORT has no GYM? A port that size!|When they build one, I'll be its LEADER.|You can come and challenge me. You'll lose.",
  "MatchCall_Text_May3": '{RIVAL}: Quiz. The CUTTER in RUSTBORO has a brother in MAUVILLE. What do they call him?|… … … … … …|The ROCK SMASH GUY! I knew that before you did.',
  "MatchCall_Text_May4": "{RIVAL}: RUSTURF TUNNEL. RUSTBORO plus VERDANTURF.|…I just worked that out. Don't laugh.",
  "MatchCall_Text_May5": "{RIVAL}: I'm on ROUTE 111, north of the desert.|An old lady here lets TRAINERS rest for free. My team's fresh again.|Yours had better be, too.",
  "MatchCall_Text_May6": "{RIVAL}: Heard of the MIRAGE TOWER? It comes and goes in the desert, they say.|I'm going to climb it before you do.",
  "MatchCall_Text_May7": "{RIVAL}: ROUTE 119. It never stops raining here.|I'm soaked. My POKéMON love it. Good training weather.",
  "MatchCall_Text_May8": "{RIVAL}: MT. PYRE is where POKéMON are laid to rest.|…It makes you think. I'm giving my team a treat today.|Don't tell anyone I said that.",
  "MatchCall_Text_May9": "{RIVAL}: I was headed for LAVARIDGE and ran into a shady bunch on JAGGED PASS.|They wouldn't even battle me. Cowards.|Watch yourself up there.",
  "MatchCall_Text_May10": "{RIVAL}: Did you see the news? CAPT. STERN found a cavern on the sea floor.|Something's going on out there. I don't like it.",
  "MatchCall_Text_May11": "{RIVAL}: With the right BADGE, your POKéMON can carry you across the sea.|Another BADGE takes you to the bottom of it. Bet you didn't know that.",
  "MatchCall_Text_May12": '{RIVAL}: Stuck at sea with the way blocked?|Dive, follow the trench, and come up on the other side. Easy.|That tip was free. The next one costs you a battle.',
  "MatchCall_Text_May13": "{RIVAL}: I heard there are three super-ancient POKéMON sealed away somewhere in HOENN.|If I find one first, you're in trouble.",
  "MatchCall_Text_May14": "{RIVAL}: You beat the SOOTOPOLIS GYM LEADER?!|…Fine. That's all eight. So you're coming to the LEAGUE.|Good. I'll be at the door.",
  "MatchCall_Text_May15": "{RIVAL}: Everyone in HOENN knows your name now.|When I say I've battled you, they ask who won.|…I change the subject. For now.",
  "MatchCall_Text_Brendan1": "{RIVAL}: {PLAYER}. Where are you now?|…Never mind, don't tell me. I'll get ahead of you anyway.|I saw MR. BRINEY out at sea with PEEKO. Retired, and still sailing. I get that.",
  "MatchCall_Text_Brendan2": "{RIVAL}: Ever notice that SLATEPORT has no GYM? A port that size!|When they build one, I'll be its LEADER.|You can come and challenge me. You'll lose.",
  "MatchCall_Text_Brendan3": '{RIVAL}: Quiz. The CUTTER in RUSTBORO has a brother in MAUVILLE. What do they call him?|… … … … … …|The ROCK SMASH GUY! I knew that before you did.',
  "MatchCall_Text_Brendan4": "{RIVAL}: RUSTURF TUNNEL. RUSTBORO plus VERDANTURF.|…I just worked that out. Don't laugh.",
  "MatchCall_Text_Brendan5": "{RIVAL}: I'm on ROUTE 111, north of the desert.|An old lady here lets TRAINERS rest for free. My team's fresh again.|Yours had better be, too.",
  "MatchCall_Text_Brendan6": "{RIVAL}: Heard of the MIRAGE TOWER? It comes and goes in the desert, they say.|I'm going to climb it before you do.",
  "MatchCall_Text_Brendan7": "{RIVAL}: ROUTE 119. It never stops raining here.|I'm soaked. My POKéMON love it. Good training weather.",
  "MatchCall_Text_Brendan8": "{RIVAL}: MT. PYRE is where POKéMON are laid to rest.|…It makes you think. I'm giving my team a treat today.|Don't tell anyone I said that.",
  "MatchCall_Text_Brendan9": "{RIVAL}: I was headed for LAVARIDGE and ran into a shady bunch on JAGGED PASS.|They wouldn't even battle me. Cowards.|Watch yourself up there.",
  "MatchCall_Text_Brendan10": "{RIVAL}: Did you see the news? CAPT. STERN found a cavern on the sea floor.|Something's going on out there. I don't like it.",
  "MatchCall_Text_Brendan11": "{RIVAL}: With the right BADGE, your POKéMON can carry you across the sea.|Another BADGE takes you to the bottom of it. Bet you didn't know that.",
  "MatchCall_Text_Brendan12": '{RIVAL}: Stuck at sea with the way blocked?|Dive, follow the trench, and come up on the other side. Easy.|That tip was free. The next one costs you a battle.',
  "MatchCall_Text_Brendan13": "{RIVAL}: I heard there are three super-ancient POKéMON sealed away somewhere in HOENN.|If I find one first, you're in trouble.",
  "MatchCall_Text_Brendan14": "{RIVAL}: You beat the SOOTOPOLIS GYM LEADER?!|…Fine. That's all eight. So you're coming to the LEAGUE.|Good. I'll be at the door.",
  "MatchCall_Text_Brendan15": "{RIVAL}: Everyone in HOENN knows your name now.|When I say I've battled you, they ask who won.|…I change the subject. For now.",
  "MatchCall_Text_Wally5": "WALLY: {PLAYER}? It's awesome! That POKéMON we caught together? It evolved, {PLAYER}!|Maybe I'm talented…|Oh, but I shouldn't get a big head like that!|After all, it's the POKéMON that should be praised!",
 },
 "data/scripts/monotype_story.inc": {
  "Text_WallyFortreeLeftHome": "WALLY: Oh! {PLAYER}!|I… I left VERDANTURF without telling my uncle. Please don't be angry.|After we battled in MAUVILLE, I couldn't sit still.|I wanted to see how far {WM} and I could walk on our own.|We walked all the way here. And you should see how strong {WM} has become!|I had to rest a lot on the way. But I didn't turn back once.",
  "Text_WallyMossdeepCrossedSea": "WALLY: {PLAYER}! Over here!|I crossed the sea on my own POKéMON. Can you believe it?|A year ago, I couldn't cross PETALBURG without stopping to rest.|My first POKéMON has evolved. I have a whole team now, and they all trust me.",
 },
}
STAND_INS = {"{PLAYER}": "PLAYERX", "{RIVAL}": "RIVALXX", "{T}": "TYPEXXXX", "{M}": "MENTORXXX", "{W}": "WEAKXXXX", "{WM}": "WALLYMONXX", "{F}": "RIVALTYP"}


def balance(lines: list[str], width: int) -> list[str]:
    """No short word alone on the last line: the word before it comes down, too."""
    if len(lines) > 1 and " " not in lines[-1] and len(lines[-1]) <= 8 and lines[-2].count(" ") >= 2:
        rest, word = lines[-2].rsplit(" ", 1)
        if len(word) + 1 + len(lines[-1]) <= width:
            return lines[:-2] + [rest, word + " " + lines[-1]]
    return lines


def wrap(text: str) -> list[list[str]]:
    """Boxes ('|' between them) of wrapped lines; a newline written in the text is kept."""
    boxes = []
    for box in text.split("|"):
        lines = []
        for part in box.split("\n"):
            for token, stand_in in STAND_INS.items():
                part = part.replace(token, stand_in)
            lines += balance(textwrap.wrap(part, WIDTH, break_long_words=False, break_on_hyphens=False), WIDTH)
        boxes.append(lines)
    return boxes


def restore(line: str) -> str:
    for token, stand_in in STAND_INS.items():
        line = line.replace(stand_in, token)
    return line


def one_string(text: str) -> str:
    out = []
    for lines in wrap(text):
        box = restore(lines[0])
        for i, line in enumerate(lines[1:], 1):
            box += ("\\n" if i == 1 else "\\l") + restore(line)
        out.append(box)
    return "\\p".join(out).replace("{T}", "{STR_VAR_1}").replace("{M}", "{STR_VAR_2}").replace("{W}", "{STR_VAR_3}")


def slide(line: str | None) -> str:
    """A line of the fight: one box, which waits for a button like the words after a defeat."""
    if line is None:
        return "NULL"
    boxes = wrap(line)
    assert len(boxes) == 1 and len(boxes[0]) <= 2, line
    return f'COMPOUND_STRING("{one_string(line).replace("{F}", "{STR_VAR_2}")}{{PAUSE_UNTIL_PRESS}}")'


def header() -> str:
    out = ["// Generated by dev_scripts/monotype_boss_text.py: edit the dialogue there."]
    out.append("static const struct BossLines sBossLines[] =\n{")
    for trainers, boss_type, *lines in BOSSES:
        assert len(lines) == 3, trainers
        out.append(f"    {{{{TRAINER_{trainers}}}, TYPE_{boss_type}, {{")
        out += [f'        COMPOUND_STRING("{one_string(line)}"),' for line in lines]
        out.append("    }},")
    out.append("};")
    for who, lines in BY_TYPE.items():
        assert len(lines) == 18, who
        out.append(f"static const u8 *const s{who}Lines[NUMBER_OF_MON_TYPES] =\n{{")
        out += [f'    [TYPE_{t}] = COMPOUND_STRING("{one_string(line)}"),' for t, line in lines.items()]
        out.append("};")
    out.append("static const struct BossSlides sBossSlides[] =\n{")
    for trainer, boss_type, moments in SLIDES:
        out.append(f"    {{TRAINER_{trainer}, TYPE_{boss_type}, {{")
        for moment, lines in moments.items():
            lines = (None, lines, None) if isinstance(lines, str) else lines
            assert len(lines) == 3 and lines[1], trainer
            out.append(f"        [SLIDE_{moment}] = {{")
            out += [f"            {slide(line)}," for line in lines]
            out.append("        },")
        out.append("    }},")
    out.append("};")
    assert len(REVENGE) == 16
    out.append("static const u8 *const sRevengeLines[MONOTYPE_MEMORIES] =\n{")
    out += [f"    [{memory}] = {slide(line)}," for memory, line in REVENGE.items()]
    out.append("};")
    out.append("static const u8 *const sRivalSlides[SLIDE_MOMENTS][5] =\n{")
    for moment, lines in RIVAL_SLIDES.items():
        assert len(lines) == 5, moment
        out.append(f"    [SLIDE_{moment}] = {{")
        out += [f"        {slide(line)}," for line in lines]
        out.append("    },")
    out.append("};")
    for name, lines in STORY.items():
        if isinstance(lines, dict):
            assert len(lines) == 18, name
            out.append(f"static const u8 *const sStoryLine_{name}[NUMBER_OF_MON_TYPES] =\n{{")
            out += [f'    [TYPE_{t}] = COMPOUND_STRING("{one_string(line)}"),' for t, line in lines.items()]
            out.append("};")
    out.append("static const struct StoryLine sStoryLines[LINE_COUNT] =\n{")
    for name, lines in STORY.items():
        if isinstance(lines, dict):
            out.append(f"    [LINE_{name}] = {{.byType = sStoryLine_{name}}},")
        elif isinstance(lines, str):
            out.append(f'    [LINE_{name}] = {{.lines = {{COMPOUND_STRING("{one_string(lines)}")}}}},')
        else:
            out.append(f"    [LINE_{name}] = {{.type = TYPE_{lines[0]}, .lines = {{")
            out += [f'        COMPOUND_STRING("{one_string(line)}"),' for line in lines[1:]]
            out.append("    }},")
    out.append("};")
    return "\n".join(out) + "\n"


def constants() -> str:
    out = ["// Generated by dev_scripts/monotype_boss_text.py: the lines `typeline` takes.",
           "#ifndef GUARD_CONSTANTS_MONOTYPE_LINES_H", "#define GUARD_CONSTANTS_MONOTYPE_LINES_H", ""]
    out += [f"#define LINE_{name} {i}" for i, name in enumerate(STORY)]
    out += [f"#define LINE_COUNT {len(STORY)}", "", "#endif // GUARD_CONSTANTS_MONOTYPE_LINES_H"]
    return "\n".join(out) + "\n"


def rival_text(text: str) -> str:
    out = []
    boxes = wrap(text)
    for b, lines in enumerate(boxes):
        for i, line in enumerate(lines):
            last = i == len(lines) - 1
            end = ("$" if b == len(boxes) - 1 else "\\p") if last else ("\\n" if i == 0 else "\\l")
            out.append(f'\t.string "{restore(line)}{end}"')
    return "\n".join(out).replace("{WM}", "{STR_VAR_1}") + "\n"  # scripts call BufferMonotypeWallyMon first


def main() -> None:
    (REPO / "src/monotype/data/boss_text.h").write_text(header())
    (REPO / "include/constants/monotype_lines.h").write_text(constants())
    for map_name, texts in list(RIVAL.items()) + list(SCENES.items()):
        path = REPO / "data/maps" / map_name / "scripts.inc"
        script = path.read_text()
        for key, text in texts.items():
            names = [key] if map_name in SCENES else key.split("/") if "/" in key else ["May" + key, "Brendan" + key]
            for name in names:
                label = f"{map_name}_Text_{name}:\n"
                start = script.index(label) + len(label)
                end = re.compile(r"^(?!\t\.string)", re.M).search(script, start).start()
                script = script[:start] + rival_text(text) + script[end:]
        path.write_text(script)
    for file, texts in TEXTS.items():
        script = (REPO / file).read_text()
        for label, text in texts.items():
            start = re.search(rf"^{label}::?\n", script, re.M).end()
            end = re.compile(r"^(?!\t\.string)", re.M).search(script, start).start()
            script = script[:start] + rival_text(text) + script[end:]
        (REPO / file).write_text(script)


if __name__ == "__main__":
    main()
