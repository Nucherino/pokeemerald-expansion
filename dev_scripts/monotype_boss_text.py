"""The bosses' type lines and the rival's dialogue: python3 dev_scripts/monotype_boss_text.py

Writes src/data/monotype_boss_text.h (the line a boss says just before the battle and what ordinary people
say about the player's type, src/monotype_lines.c), include/constants/monotype_lines.h, and rewrites the rival's text in the six maps they fight in. Edit the dialogue here and run it again.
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
 ("MAXIE_MT_CHIMNEY, TRAINER_MAXIE_MAGMA_HIDEOUT", "GROUND",
  "MAXIE: {T} types. You have calculated your advantage well.|It changes nothing. The land will expand.",
  "MAXIE: You limit yourself to {T} types? Curious. A child with a principle.|I have one, too. Mine is larger.",
  "MAXIE: {T} types, against me. You have miscalculated, child.|I shall correct you."),
 ("ARCHIE", "WATER",
  "ARCHIE: {T} types! Bwahaha! You came ready to dry up my whole crew!|Smart, scamp! Won't save you, though!",
  "ARCHIE: Nothing but {T} types? You've got a code, scamp. I respect a code.|Now I'll sink it!",
  "ARCHIE: {T} types against the sea itself? Bwahaha!|The tide's coming in, scamp, and you can't swim!"),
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
  "WantToBattle": "{RIVAL}: Changed your mind?\nReady to battle?",
  "MayImNotGoingToLose/BrendanIWontGoEasy": "{RIVAL}: Good. One BADGE doesn't make you a TRAINER, {PLAYER}!",
  "Defeat": "What?!\nBut I planned for everything!",
 },
 "Route110": {
  "LetsBattle": "{RIVAL}: {PLAYER}! There you are.|I've been catching and training this whole time. My team's twice what it was in RUSTBORO.|Yours? Let's find out. No holding back!",
  "Defeated": "No way…\nAgain?!",
  "TakeThis": "{RIVAL}: …Fine. You won. This time.|Here. Take this. I don't want you saying I'm a sore loser.",
  "ExplainItemfinder": "{RIVAL}: That's an ITEMFINDER. If there's an item you can't see, it makes a sound.|Use it. You'll need all the help you can get, because I'm training twice as hard from today.|See you, {PLAYER}!",
 },
 "Route119": {
  "Intro": "{RIVAL}: {PLAYER}! Finally! I've been looking all over for you.|I'm headed for the POKéMON LEAGUE, same as you. Only one of us gets to be CHAMPION.|My team's bigger, meaner, and built to beat yours.|Ready? Too late. Go!",
  "Defeat": "Argh!\nHow do you keep doing that?!",
  "MayPresentForYou/BrendanIllGiveYouThis": "{RIVAL}: …Okay. You're good. I'll say it once.|Take this. I found two, so don't go thinking it's a prize.",
  "ExplainFly": "{RIVAL}: That's FLY. Your POKéMON will carry you to any town you've already visited.|You need the GYM BADGE from FORTREE CITY to use it, so don't forget.|Go and see your mom or something. I'll be training.|Next time, {PLAYER}, I win. Write it down.",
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
  "Intro": "{RIVAL}: {PLAYER}. You made it through VICTORY ROAD.|Good. I'd have been furious if somebody else had knocked you out.|I've waited at this door for you. Six POKéMON, a MEGA STONE, and every one of them raised to beat your type.|The CHAMPION's seat is mine.|But I'm not beating a worn-out team. Hold still.",
  "LetsGo": "{RIVAL}: There. Full strength. No excuses, for either of us.|This is the one that counts!",
  "Defeat": "Everything I had…\nAnd it still wasn't enough.",
  "PostBattle": "{RIVAL}: … … …|I've lost count of how many times that makes.|Fine. Go in there and take the title, {PLAYER}.|Then keep it warm, because I'm coming to take it from you.|…Go on. I'll be watching.",
 },
}


# Ordinary people who talk about the player's type: `typeline LINE_…` in their script (src/monotype_lines.c).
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
 "NORMAN_WAIT": "DAD: {T} types, hm? One type means one set of weak points, and every TRAINER will know them. {W} types above all.|Don't hide from that. Prepare for it.",
 "NORMAN_BEATEN": "DAD: I tell my challengers about the TRAINER who came through here with only {T} types.|They never believe the part where I lost.",
 "NORMAN_CHAMPION": "DAD: The CHAMPION uses {T} types, and took a BADGE from this GYM on the way.|…I may have mentioned whose child that is. Once or twice.",
 "SCOTT": "SCOTT: Hold on. Are those all {T} types?|A TRAINER with a theme! I like that. I'll remember you.",
 "WALLY_VERDANTURF": "WALLY: Your {T} types were so strong… and they never took their eyes off you.|I want RALTS to trust me like that.",
 "WALLY_FORTREE": ("PSYCHIC",
  "WALLY: I think about your {T} types a lot. They're the worst thing KIRLIA could ever face.|So that's what we train for now. Every single day.",
  "WALLY: I think about your {T} types a lot. One type, and you never gave up on it.|I want to be that sure of my POKéMON, too.",
  "WALLY: KIRLIA should have the edge on your {T} types. I know that.|But I lost anyway, didn't I? So it isn't the type. It's me. I can fix me."),
 "WALLY_MOSSDEEP": "WALLY: People here talk about a TRAINER who only uses {T} types.|I tell them, 'I know! That's who helped me catch my first POKéMON.'",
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
 "QUEST_MOVE_ASK": "One type? Then every foe knows your weak spot. {W} types must be a nightmare for you.|Unless… Show me a POKéMON of yours with an attack that isn't a {T}-type move. Then I'll believe you can cope.",
 "QUEST_MOVE_WAIT": "An attack that isn't a {T}-type move. TMs are the quickest way. Show me when one of yours knows one.",
 "QUEST_MOVE_DONE": "An attack of another type, on a {T}-type team! Now a {W} type has to think twice.|That's how a specialist survives. Take these.",
 "QUEST_MOVE_THANKS": "One type of POKéMON, many types of moves. Remember that when you meet {W} types.",
 "QUEST_LEVEL_ASK": "I raised {T} types for forty years. People told me they would never be strong.|Humor an old TRAINER. When one of yours reaches Lv. 40, come and show me.",
 "QUEST_LEVEL_WAIT": "Lv. 40. It takes patience. {T} types are worth it.",
 "QUEST_LEVEL_DONE": "Ah… Look at that. Strong, and proud of it.|That's what {T} types become when someone believes in them. These are for you.",
 "QUEST_LEVEL_THANKS": "Keep raising them. {T} types repay every hour you give.",
 "QUEST_SIX_ASK": "I've heard of you! The TRAINER with nothing but {T} types!|Can you really fill a whole party with them? Six different ones? I have to see that.",
 "QUEST_SIX_WAIT": "Six different {T} types, side by side. I'll be right here!",
 "QUEST_SIX_DONE": "Six different {T} types, side by side! It IS true!|I'll be telling this story for years. Please, take this.",
 "QUEST_SIX_THANKS": "Six {T} types… Even {M} would be impressed.",
 "EXCHANGE_OFFER": "I'm one of PROF. BIRCH's aides. He studies every POKéMON you catch that isn't a {T} type.|Send him three of those, and he'll send you a {T} type from his LAB. Which one is up to him!",
 "EXCHANGE_EXPLAIN": "I'm one of PROF. BIRCH's aides. He studies every POKéMON you catch that isn't a {T} type.|Once three of those are in your PC, send them to him through me. He'll send back a {T} type.",
 "DEN_MENTOR": "{M}: I keep an eye on the totems here. They make fine training partners.|Bring me a BOTTLE CAP and I'll Hyper Train one of your {T} types: one stat, raised to its very best.|The den leaves one some days. Once you're CHAMPION, the GYM LEADERS give them for rematches, and a GOLD one when all eight have lost.",
 "DEN_SIGN": "TOTEM DEN|Once a day, a totem {T} type comes out of this cave to test a TRAINER with three BADGES.|Beat it or catch it, and it leaves a gift.",
 "NURSE": "Oh! Every one of your POKéMON is a {T} type?|We don't see that often. We'll take extra good care of them.",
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
  "The newest thing here? Whispers that a {T}-type TRAINER came to knock BRAWLY off his board.",
  "A TRAINER with only {T} types… That could get trendy here. Everything does.",
  "{T} types against BRAWLY's FIGHTING types? If you win, DEWFORD will talk about it for a week."),
 "SLATEPORT": "My, a whole collection of {T} types! How lovely.|I should start one myself… and there goes my money again.",
 "MAUVILLE": ("ELECTRIC",
  "We get all sorts, but a {T}-type specialist? WATTSON won't be laughing for long.",
  "We get all sorts, but a TRAINER with only {T} types is a new one.",
  "We get all sorts. But {T} types, in WATTSON's GYM? You're braver than most."),
 "VERDANTURF": "They say the air here is good for {T} types, too.|…Actually, I just made that up. But yours do look happy.",
 "FALLARBOR": "A {T}-type TRAINER, are you? I hear {M} started out the same way.|One type, and a great deal of stubbornness.",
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
}

# Scenes rewritten for the story pass: map -> text label (after "MAP_Text_") -> dialogue.
# Maxie and Archie are wrong but sincere: each thinks he is making room to live.
SCENES = {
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
 },
 "MtPyre_Summit": {
  "MaxieSilence": "MAXIE: {PLAYER}…|… … … … … …\n… … … … … …|We have returned the ORBS. Both of them.|I told myself that more land meant more room to live. I never asked what it would cost.|HOENN nearly paid that price. You stopped it. Not I.",
  "ArchieSorry": "ARCHIE: Don't look at me like that, kid. I know.|I wanted to give the sea's POKéMON a bigger home. I nearly took everyone else's to do it.|TEAM AQUA is done with all that. We'll find another way to help the sea. A slower one.|…Thanks. For stopping us.",
 },
}

# Words as wide as the longest thing each placeholder can stand for, to wrap by.
STAND_INS = {"{PLAYER}": "PLAYERX", "{RIVAL}": "RIVALXX", "{T}": "TYPEXXXX", "{M}": "MENTORXXX", "{W}": "WEAKXXXX"}


def wrap(text: str) -> list[list[str]]:
    """Boxes ('|' between them) of wrapped lines; a newline written in the text is kept."""
    boxes = []
    for box in text.split("|"):
        lines = []
        for part in box.split("\n"):
            for token, stand_in in STAND_INS.items():
                part = part.replace(token, stand_in)
            lines += textwrap.wrap(part, WIDTH, break_long_words=False)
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
    return "\n".join(out) + "\n"


def main() -> None:
    (REPO / "src/data/monotype_boss_text.h").write_text(header())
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


if __name__ == "__main__":
    main()
