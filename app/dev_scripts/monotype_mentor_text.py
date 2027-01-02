"""The mentors' dialogue: python3 app/dev_scripts/monotype_mentor_text.py > app/src/monotype/data/mentor_text.h

Six scenes per mentor, in the order of src/monotype/mentor.c: Oldale (before Route 103), Rustboro (badge 1),
Slateport (badge 2, before Route 110), Mauville (badge 5, before Route 119), Lilycove (badge 6), Ever Grande.
Each scene is a list of text boxes; this script wraps them to the message box (test/monotype/mentor.c measures the
result in pixels). Each scene ends just before the gift, so its last box leads into it:
TM of the type, the type's item, strong TM of the type (these two the other way round for Dragon and Fairy), two
coverage TMs, three Full Restores.

Oldale's box before the gift says where TEXT SPEED and BATTLE SPEED are set (ANI-037). It stays after the box about
ROXANNE: the boxes about ROUTE 103 and ROXANNE are counted from the start.

Once a scene's rival fight is won the game says less (mentor.c, ShortenMentorScene): Oldale's drops its fourth box,
the one about ROUTE 103; the others keep only the first box and the last, so both must make sense on their own.
"""
import os
import re
import textwrap

from monotype_boss_text import balance

WIDTH = 34  # characters a message box line holds in the worst case; {PLAYER} counts as 7

M = {}
M["NORMAL"] = ("WHITNEY", [
 ["Hi! You're {PLAYER}, right? PROF. BIRCH said you'd come!", "I'm WHITNEY! Everybody back home is into POKéMON, so I got into it too.", "NORMAL types are the cutest. They're also way tougher than they look!", "Your rival's waiting on ROUTE 103. It's just a friendly match, so no crying, okay?", "Then comes ROXANNE's GYM in RUSTBORO. ROCK types! NORMAL moves just bounce off them. Rude! Catch a BUNEARY on ROUTE 116 and teach it LOW SWEEP. MUNCHLAX can learn WATER PULSE! The POKé MART sells both!", "Oh, and if it all feels slow, TEXT SPEED and BATTLE SPEED in OPTION can go super FAST!", "Here! This TM teaches SWIFT. It never misses. Cute AND reliable!"],
 ["WHITNEY: You got a BADGE! Yay! I knew you would!", "Oh! And with that BADGE, any of your POKéMON can CUT trees. Nobody has to learn it! Every BADGE is like that.", "Um, bad news. Your rival picked FIGHTING types. On purpose. Isn't that mean?!", "FIGHTING is the one thing NORMAL types hate. I cried the first time, too.", "So hit first and hit hard! Tie this on your favorite. It makes NORMAL moves stronger."],
 ["WHITNEY: {PLAYER}! Over here!", "Your rival's up on ROUTE 110, and this time they're not holding back.", "Know what I do when somebody won't go down? I flatten them!", "This TM is BODY SLAM. Big, heavy, and sometimes they can't move after. Tee hee!"],
 ["WHITNEY: Five BADGES?! You're really good at this!", "Your rival's on ROUTE 119 with those FIGHTING types again. Ugh.", "NORMAL moves won't scare them. So we cheat a little! Not really cheat.", "ZEN HEADBUTT is a PSYCHIC move, and lots of NORMAL types learn it. Smack 'em in the head!"],
 ["WHITNEY: LILYCOVE! I love the DEPARTMENT STORE here.", "Oh, and your rival's in town. They think they've got you figured out.", "They say ARCEUS shaped the whole world, and it's a NORMAL type. So who's plain now?", "Here's PLAY ROUGH. FIGHTING types can't stand it. It's adorable!"],
 ["WHITNEY: The POKéMON LEAGUE… Oh no, I'm going to cry.", "No! I'm not crying! You're crying!", "Your rival's at the door with five POKéMON and a MEGA STONE. Five!", "Waaah! Just win, okay?! You and your NORMAL types are the best ever! Take these!"],
])
M["FIGHTING"] = ("CHUCK", [
 ["WAHAHAH! So you're {PLAYER}! BIRCH told me you'd be a scrawny one!", "I'm CHUCK! I train under a waterfall every day. My wife says that's why I'm never home!", "FIGHTING types don't need tricks. They need training! Then more training!", "Your rival wants a match on ROUTE 103. A friendly one. Bah! Fight like you mean it!", "After that, ROXANNE's GYM in RUSTBORO. ROCK types! Your fists break rocks! Teach MUD SHOT to a MAKUHITA from ROUTE 116! TIMBURR can learn THIEF. Not super effective, but it hits hard! The POKé MART sells both!", "If you hate waiting like I do, punch up TEXT SPEED and BATTLE SPEED under OPTION!", "Take this TM! LOW SWEEP! Kick their legs out and they can't run from you!"],
 ["CHUCK: A BADGE! WAHAHAH! That's one!", "And a BADGE is power! Any of your POKéMON can CUT now, no lessons needed. Every BADGE works the same!", "Now listen. Your rival went and picked FAIRY types. Pretty little things.", "They hit FIGHTING types like a waterfall hits a fool. I should know!", "So punch harder! Tie on this BLACK BELT. It worked for me for forty years!"],
 ["CHUCK: {PLAYER}! You've put on some muscle! Good!", "Your rival's on ROUTE 110 and done playing nice. About time!", "A real fighter takes a hit and comes back stronger. Here's how!", "DRAIN PUNCH! Hit them, and take their strength for yourself! WAHAHAH!"],
 ["CHUCK: Five BADGES! My wife would say you train more than I do!", "Your rival's FAIRY types are on ROUTE 119. Fists alone won't do it there.", "Even I know when to change my stance. Don't tell anyone!", "POISON JAB! FAIRY types hate POISON. Most FIGHTING types can learn it. Jab, jab, jab!"],
 ["CHUCK: LILYCOVE! Good sea air! Good for the lungs!", "Your rival's here, strutting about. They want the CHAMPION's seat as bad as you do.", "They say ZAMAZENTA stood alone against an army and never took a step back. That's a FIGHTING type!", "One more for those FAIRY types. IRON HEAD! Use your skull! WAHAHAH!"],
 ["CHUCK: The LEAGUE! Look at you, {PLAYER}!", "When I met you, I could have thrown you with one arm. Now? Two arms. Maybe.", "Your rival's at the door. Five POKéMON and a MEGA STONE. A real fight at last!", "I've got nothing left to teach. So take these, and go hit something! WAHAHAHAH!"],
])
M["FLYING"] = ("FALKNER", [
 ["You must be {PLAYER}. PROF. BIRCH wrote to me about you.", "I'm FALKNER. My father trained bird POKéMON, and I mean to honor his name.", "People say a jolt of electricity clips a FLYING type's wings. I won't allow that insult.", "Your rival waits on ROUTE 103. It's a friendly match. Treat it as a first flight.", "Then ROXANNE's GYM in RUSTBORO. Her ROCK types ground birds. GLIGAR can learn MUD SHOT, and HAWLUCHA, from ROUTE 116, LOW SWEEP. The POKé MART sells both TMs.", "Should you want a swifter pace, OPTION holds your TEXT SPEED and your BATTLE SPEED.", "Take this TM. AERIAL ACE. It strikes from above and it does not miss."],
 ["FALKNER: Your first BADGE. Well flown.", "That BADGE lets any of your POKéMON use CUT. None of them must learn it. Each BADGE opens its own move that way.", "I have news. Your rival chose ELECTRIC types, to prove that insult true.", "I've heard it my whole life. I've proven it wrong my whole life.", "Strike before they do. This SHARP BEAK gives FLYING moves more force."],
 ["FALKNER: {PLAYER}. You've come far already.", "Your rival is on ROUTE 110, and no longer holding back.", "My father had a saying. A bird that beats its wings twice needs no second chance.", "This TM is DUAL WINGBEAT. Two strikes in one. Use it in my father's name."],
 ["FALKNER: Five BADGES. My father would have liked you.", "Your rival's ELECTRIC types are on ROUTE 119. Wings alone will not win it.", "A bird that fears the ground will never own the sky.", "DIG. Many FLYING types can learn it, strange as it sounds. ELECTRIC types have no answer."],
 ["FALKNER: LILYCOVE. The wind is good here.", "Your rival is in town, and certain of victory. They want the title as you do.", "They say LUGIA calms storms with one beat of its wings. No bolt has ever brought it down.", "EARTH POWER. One more answer to their thunder. Fly well."],
 ["FALKNER: The POKéMON LEAGUE. This is as high as it goes.", "Your rival waits at the door, with five POKéMON and a MEGA STONE.", "I wanted to prove my father's birds were the best. You have done it for me.", "I have nothing more to teach you, {PLAYER}. Take these. Now soar."],
])
M["POISON"] = ("JANINE", [
 ["Fwahaha! You walked right past me, {PLAYER}! A ninja is never seen!", "I'm JANINE! My father is KOGA of the ELITE FOUR. One day I'll surpass him!", "POISON types don't win fast. They win for certain. Remember that!", "Your rival waits on ROUTE 103. It's a friendly match, so no dirty tricks. Not many.", "Then ROXANNE's GYM in RUSTBORO. ROCK types! POISON barely scratches them. My trick: MAGICAL LEAF on BULBASAUR, WATER PULSE on a NIDORAN♀, or MUD SHOT on an EKANS. The POKé MART sells all three!", "A ninja never dawdles, so check TEXT SPEED and BATTLE SPEED under OPTION!", "This TM is VENOSHOCK. On a poisoned foe it hits twice as hard. My father's favorite!"],
 ["JANINE: A BADGE! Not bad. I had mine younger, though.", "A ninja secret: that BADGE lets any of your POKéMON use CUT. Nobody has to learn it. Every BADGE works like that!", "Bad news from my spies. Okay, from PROF. BIRCH. Your rival chose PSYCHIC types.", "They read your moves before you make them. A ninja's worst enemy!", "So strike hard while you can. This POISON BARB sharpens every POISON move."],
 ["JANINE: Behind you, {PLAYER}! Fwahaha!", "Your rival is on ROUTE 110, and the lessons are over.", "Father says: when the foe is strong, make your poison stronger.", "SLUDGE BOMB! The strongest POISON move I can hand you this early. Don't tell Father."],
 ["JANINE: Five BADGES! Father had six at your age. I asked.", "Your rival's PSYCHIC types are on ROUTE 119. POISON moves will barely touch them.", "A ninja fights from the shadows. So bring a shadow!", "SHADOW BALL. Many POISON types learn it, and PSYCHIC types fear it."],
 ["JANINE: LILYCOVE. So many places to hide!", "Your rival is in town and very sure of themselves. They want to be CHAMPION, too.", "They say ETERNATUS fell from the sky and poisoned a whole land. Even Father went quiet at that.", "DARK PULSE. A second blade for those PSYCHIC types. A ninja always carries two."],
 ["JANINE: The LEAGUE. My father stood in a hall like this one.", "Your rival is at the door with five POKéMON and a MEGA STONE. No more hiding.", "I said I'd surpass my father. I think you'll get there first, {PLAYER}.", "I'm not jealous! Take these and go! Fwahaha!"],
])
M["GROUND"] = ("CLAY", [
 ["You {PLAYER}? BIRCH said you'd be along. Ain't much to look at, are ya.", "Name's CLAY. I run mines. I dig things up and I sell 'em. That's about it.", "GROUND types are like good dirt. Folks walk all over 'em, till the day it shakes.", "Your rival's on ROUTE 103. Friendly match. Don't make a mess of it.", "Then ROXANNE's GYM in RUSTBORO. ROCK types. Your GROUND moves eat rock for breakfast. Teach DRILBUR METAL CLAW. POKé MART's got it. SANDSHREW learns it by itself by level 12. Free of charge.", "I don't pay for dawdlin', so go look at TEXT SPEED and BATTLE SPEED in OPTION.", "Here. TM for MUD SHOT. Slows 'em down. Time's money, kid."],
 ["CLAY: A BADGE. Hrmph. That's one.", "That BADGE ain't just shiny. Any of your POKéMON can CUT now, no learnin' required. Every BADGE works that way.", "Now here's the rub. Your rival went and picked WATER types.", "Water turns good ground to mud. Always has. Ain't no use cryin' about it.", "So hit 'em before it rains. This SOFT SAND puts weight behind GROUND moves."],
 ["CLAY: {PLAYER}. You're still standin'. Good.", "Your rival's up ROUTE 110, and playtime's over.", "In my line of work, when somethin' won't budge, you go under it.", "TM for DIG. Go under, come up swingin'. Simple. I like simple."],
 ["CLAY: Five BADGES. You're turnin' a profit, kid.", "Rival's on ROUTE 119 with them WATER types. I'll be straight with ya.", "I dug through every TM I own. Ain't one a GROUND type can learn that beats WATER.", "So take ROCK SLIDE. Hits hard, makes 'em flinch. When you can't outsmart 'em, bury 'em."],
 ["CLAY: LILYCOVE. Too much water for my likin'.", "Your rival's in town, talkin' big. Wants the CHAMPION's chair. So do you, I reckon.", "They say LANDORUS makes the fields grow wherever it lands. Folks call it the Guardian of the Fields.", "Still no trick for WATER. So get stronger. SWORDS DANCE. Twice the muscle. Go on, take it."],
 ["CLAY: The LEAGUE. Hrmph. Never thought I'd walk a kid this far.", "Your rival's at the door. Five POKéMON, one MEGA STONE. They mean business.", "You never had a fair deal against that WATER, and you never once complained.", "That's worth more'n any mine I own. Take these, {PLAYER}. Go dig up a title."],
])
M["ROCK"] = ("BROCK", [
 ["{PLAYER}? I'm BROCK. PROF. BIRCH asked me to look after you.", "I used to lead a GYM. These days I raise POKéMON, and I cook. Have you eaten?", "ROCK types are like me. Rock-hard and patient. They take a hit and stay standing.", "Your rival's waiting on ROUTE 103. It's a friendly match. Take your time with it.", "Then ROXANNE's GYM in RUSTBORO. She trains ROCK types too, and rock against rock is slow work. GEODUDE can learn MUD SHOT. CRANIDOS can learn THIEF: not super effective, but it hits well. The POKé MART sells both.", "If you're in a hurry, TEXT SPEED and BATTLE SPEED are under OPTION, but never rush a meal.", "This TM is ROCK TOMB. It slows the other POKéMON down, and ROCK types need that."],
 ["BROCK: Your first BADGE! I'm proud of you.", "That BADGE also lets any of your POKéMON use CUT. None of them has to learn it. Every BADGE works like that.", "There's something you should know. Your rival chose STEEL types.", "Steel cuts stone. That's a hard truth, and I won't pretend it isn't.", "But willpower matters more. Hold on to this HARD STONE. It adds force to ROCK moves."],
 ["BROCK: {PLAYER}! You look tired. Sit down a minute.", "Your rival is on ROUTE 110 and isn't going easy anymore.", "When I had ten brothers and sisters to feed, I learned one thing. Do the job right, once.", "ROCK SLIDE. It hits hard and it might make them flinch. Do it right."],
 ["BROCK: Five BADGES. You've grown, and so have your POKéMON.", "Your rival's STEEL types are on ROUTE 119. ROCK moves will bounce right off.", "A good breeder knows what every POKéMON can really do. ROCK types can do this.", "DIG. Most of yours can learn it, and STEEL has no defense against the ground."],
 ["BROCK: LILYCOVE. I picked up groceries. Want some stew later?", "Your rival's in town, and very confident. They want to be CHAMPION, same as you.", "They say DIANCIE makes diamonds with its bare hands, deep underground. A ROCK type, shining like that.", "EARTH POWER. One more answer for STEEL. And eat something first."],
 ["BROCK: The POKéMON LEAGUE. I remember my first time here.", "Your rival's at the door with five POKéMON and a MEGA STONE.", "You took every hit this region had, and you're still standing. That's a ROCK-type TRAINER.", "I've got nothing left to teach you, {PLAYER}. Just these, and some stew for after."],
])
M["BUG"] = ("BUGSY", [
 ["Whoa! Are you {PLAYER}? PROF. BIRCH told me all about your study!", "I'm BUGSY! I never lose when it comes to BUG POKéMON. My research will make me the authority!", "Did you know BUG types grow up faster than any other? Nobody sees them coming!", "Your rival's on ROUTE 103 for a friendly match. Take notes! I always do.", "Then ROXANNE's GYM in RUSTBORO! ROCK types crush BUG types! But SURSKIT can learn WATER PULSE, and GRUBBIN MUD SHOT. The POKé MART sells both. I checked!", "Research tip, both TEXT SPEED and BATTLE SPEED in OPTION can be set to FAST!", "Here! This TM is BUG BITE. It even eats the other POKéMON's BERRY. Amazing, right?"],
 ["BUGSY: A BADGE! That goes in my notes!", "Fun fact! With that BADGE, any of your POKéMON can use CUT without learning it. Every BADGE works like that!", "I found something out. Your rival picked FLYING types.", "Birds eat bugs. I've studied it a lot. It's, um, really bad for us.", "But research beats instinct! Sprinkle on this SILVER POWDER. It powers up BUG moves."],
 ["BUGSY: {PLAYER}! I have a new finding!", "Your rival's on ROUTE 110, and they're done going easy.", "My finding: a bug that can't be seen can't be eaten. So attack from far away!", "SIGNAL BEAM! It's a beam of weird light, and sometimes it confuses them. Write that down!"],
 ["BUGSY: Five BADGES! My notes on you fill a whole book!", "Your rival's birds are on ROUTE 119. BUG moves hardly hurt them.", "So I studied what does. Guess what falls on birds? Rocks!", "ROCK SLIDE! Not many BUG types learn it, so check who can. That's proper research!"],
 ["BUGSY: LILYCOVE! I caught three new specimens on the way!", "Your rival's in town. They want to be CHAMPION. So do you, right?", "Scientists rebuilt GENESECT from a fossil three hundred million years old. The first hunter was a BUG type!", "VOLT SWITCH! It zaps a bird and swaps you out safely. I tested it forty times."],
 ["BUGSY: The POKéMON LEAGUE! I've only read about it!", "Your rival's at the door with five POKéMON and a MEGA STONE.", "I said I was the authority on BUG POKéMON. I think you know more than me now.", "I'm writing that down, too. Take these, {PLAYER}! Go prove my research right!"],
])
M["GHOST"] = ("MORTY", [
 ["{PLAYER}. Good, you came. I saw this meeting some time ago.", "I'm MORTY. I train in the dark, so that I can see what others can't.", "GHOST types can't be hit by what they don't believe in. There's a lesson in that.", "Your rival is on ROUTE 103. A friendly match. I've seen how it ends. I won't spoil it.", "Then ROXANNE's GYM in RUSTBORO. Her ROCK types do not fear ghosts. GREAVARD can learn MUD SHOT. SHUPPET can learn ICY WIND: not super effective, but it hits well. The POKé MART sells both. I've seen it work.", "In one vision you grew impatient, so remember TEXT SPEED and BATTLE SPEED under OPTION.", "This TM is HEX. It hits twice as hard if the foe is already suffering."],
 ["MORTY: Your first BADGE. As I saw.", "That BADGE lets any of your POKéMON use CUT. None need learn it. Every BADGE opens its move the same way.", "I also saw this. Your rival has chosen DARK types.", "You can't haunt something that already lives in the dark. They'll bite right through us.", "It is not hopeless. Carry this SPELL TAG. It strengthens every GHOST move."],
 ["MORTY: {PLAYER}. You're right on time.", "Your rival waits on ROUTE 110. They've stopped holding back. I saw that, too.", "In my training I learned that a shadow is strongest thrown from a distance.", "SHADOW BALL. The best a GHOST can do. It will carry you a long way."],
 ["MORTY: Five BADGES. The future gets clearer.", "Your rival's DARK types are on ROUTE 119. GHOST moves won't frighten them.", "What does the dark fear? I meditated on it for a week.", "Light. DAZZLING GLEAM. Not many GHOST types learn it. Find the ones that do."],
 ["MORTY: LILYCOVE. The sea is loud here. I can't see far.", "Your rival is in town. They want the CHAMPION's title. I can't see which of you gets it.", "They say GIRATINA was cast out to a world on the other side of this one. I've looked for it for years.", "BRICK BREAK. A plain, solid blow. Even the dark feels it."],
 ["MORTY: The POKéMON LEAGUE. This is where my sight ends.", "Your rival is at the door, with five POKéMON and a MEGA STONE.", "I've spent my life trying to see what comes next. With you, I'd rather just watch.", "Take these, {PLAYER}. Show me something I haven't seen."],
])
M["STEEL"] = ("JASMINE", [
 ["…Um. Are you {PLAYER}? PROF. BIRCH asked me to help you.", "I'm JASMINE. I look after a lighthouse back home. I'm not very good at talking.", "STEEL types are… very kind. They take the hits so nobody else has to.", "Your rival is on ROUTE 103. It's only a friendly match. Please don't be nervous.", "Then ROXANNE's GYM in RUSTBORO… ROCK types. PAWNIARD can learn LOW SWEEP. HONEDGE can learn SHOCK WAVE. It isn't super effective, but… it hits well. The POKé MART sells both. …Please be careful.", "…Um, if things feel slow, you can change TEXT SPEED and BATTLE SPEED in OPTION.", "…This TM is METAL CLAW. Sometimes it makes the user stronger. I hope it helps."],
 ["JASMINE: …You got a BADGE. I'm glad.", "Um… that BADGE lets any of your POKéMON use CUT. None of them has to learn it. Every BADGE is like that.", "Um… I have to tell you something. Your rival chose FIRE types.", "Fire melts steel. I get a little scared just thinking about it.", "…But you're braver than I am. Please take this METAL COAT. It makes STEEL moves stronger."],
 ["JASMINE: …{PLAYER}. Hello again.", "Your rival is on ROUTE 110. They… aren't going easy on you now.", "When the lighthouse POKéMON was sick, I learned something. A steady light reaches farther than a bright one.", "…FLASH CANNON. It's a steady light. Please use it well."],
 ["JASMINE: Five BADGES… That's wonderful.", "Your rival's FIRE types are on ROUTE 119. STEEL moves won't do much to them.", "I asked my STEELIX what to do. It… dropped a boulder.", "…So, ROCK SLIDE. Many STEEL types can learn it. FIRE types don't like it at all."],
 ["JASMINE: LILYCOVE has a lighthouse, too. …I like it here.", "Your rival is in town. They want to be the CHAMPION. …So do you, I think.", "They say DIALGA's heart beats, and time moves forward. A STEEL type. …Isn't that lovely?", "…DIG. One more for the FIRE types. I'm sorry I can't do more."],
 ["JASMINE: …The POKéMON LEAGUE. It's so big.", "Your rival is at the door with five POKéMON and a MEGA STONE.", "I was scared for you every single time. You never needed me to be.", "…Thank you, {PLAYER}. Please take these. I'll be watching. Quietly."],
])
M["FIRE"] = ("BLAINE", [
 ["Hah! {PLAYER}, is it? BIRCH said you'd come! I'm BLAINE, the hotheaded quiz master!", "Quiz time! What burns without a match and never needs a rest? …A FIRE type! And me!", "FIRE types don't wait around. They burn through any plan. Remember that!", "Your rival's on ROUTE 103. A friendly match! Warm-up question, so to speak. Hah!", "Riddle! What beats FIRE in RUSTBORO? ROXANNE's ROCK types! So don't use FIRE! Teach CHARMANDER METAL CLAW, or catch a NUMEL on ROUTE 116 and teach it MUD SHOT. The POKé MART sells both!", "Bonus tip for hotheads, TEXT SPEED and BATTLE SPEED in OPTION both crank up to FAST!", "Take this TM! FLAME CHARGE! Every hit makes you faster. You'd better have BURN HEAL! …For them!"],
 ["BLAINE: A BADGE! Correct answer!", "Quiz! What does a BADGE do? It lets any of your POKéMON use a field move like CUT, without learning it! Correct!", "Next question! What did your rival pick to beat you? …ROCK types! Hah!", "You can't burn a rock. I tried once. Lost my eyebrows AND my house.", "So burn hotter! This CHARCOAL makes FIRE moves stronger. No quiz needed!"],
 ["BLAINE: {PLAYER}! Pop quiz!", "Where's your rival? ROUTE 110! Are they going easy? Wrong! Not anymore!", "My fiery POKéMON incinerate all challengers. Yours should, too!", "FLAMETHROWER! The answer to nearly everything! Hah!"],
 ["BLAINE: Five BADGES! Top of the class!", "Your rival's ROCK types are on ROUTE 119. Fire won't crack them. Trick question!", "What beats a rock that fire can't burn? Think! …Give up?", "The ground under a rock! DIG! Plenty of FIRE types learn it. Full marks!"],
 ["BLAINE: LILYCOVE! Too damp! Terrible for my complexion!", "Your rival's in town, sure they've won already. They want the title, same as you!", "Quiz! What rises from its own ashes on rainbow wings? …HO-OH! A FIRE type! Hah!", "Bonus answer for those rocks! BRICK BREAK! Smash them to gravel!"],
 ["BLAINE: The POKéMON LEAGUE! Final exam!", "Your rival's at the door! Five POKéMON! One MEGA STONE! No multiple choice!", "Last question. Who's the hottest TRAINER I ever taught? …Don't answer. I know.", "Hah! Take these, {PLAYER}! Go and burn the place down! …Not really!"],
])
M["WATER"] = ("MISTY", [
 ["So you're {PLAYER}! PROF. BIRCH said you'd be cute. He lied a little.", "I'm MISTY, the tomboyish mermaid! I've trained WATER types since I could swim.", "WATER types are steady. They almost never have a bad day. Unlike me.", "Your rival's on ROUTE 103. It's a friendly match, so don't you dare lose it!", "Then ROXANNE's GYM in RUSTBORO. ROCK types. Splash them! But her LILEEP is part GRASS, so WATER barely tickles it. For that one, teach PSYDUCK LOW SWEEP, or TOTODILE METAL CLAW. The POKé MART sells both.", "And if you're as impatient as me, set TEXT SPEED and BATTLE SPEED to FAST in OPTION!", "This TM is WATER PULSE. Sometimes it confuses them. I love that part."],
 ["MISTY: A BADGE! See? I told you.", "And that BADGE means any of your POKéMON can CUT. Nobody has to learn it! Every BADGE works that way.", "Now don't panic. Your rival picked GRASS types. Just to annoy us, I bet!", "Plants drink water. It makes me so mad I could scream!", "So hit harder than they can drink! This MYSTIC WATER powers up WATER moves."],
 ["MISTY: {PLAYER}! You're late! …Okay, I'm early.", "Your rival's on ROUTE 110, and they've quit being nice.", "My policy is an all-out offensive with WATER types! It's never failed. Much.", "SCALD! Boiling water! It can even burn them. Serves them right!"],
 ["MISTY: Five BADGES! Not bad. I mean it this time.", "Your rival's GRASS types are on ROUTE 119. Water just makes them grow.", "You know what plants can't stand? A cold snap!", "ICE BEAM! Most WATER types can learn it. Freeze those weeds solid!"],
 ["MISTY: LILYCOVE! Finally, a real beach!", "Your rival's in town and awfully smug. They want to be CHAMPION, too, you know.", "They say PALKIA can bend space itself, and it lives where no one can reach. A WATER type!", "SIGNAL BEAM! One more for the GRASS types. Some of ours learn it. Look for them!"],
 ["MISTY: The POKéMON LEAGUE. Wow. I'm not getting emotional!", "Your rival's at the door with five POKéMON and a MEGA STONE.", "I've taught a lot of swimmers. None of them made it this far out.", "Take these, {PLAYER}. And if you lose, I'll never forgive you! Go!"],
])
M["GRASS"] = ("ERIKA", [
 ["Oh! You must be {PLAYER}. Forgive me, I had dozed off. The weather is so lovely.", "I am ERIKA. I arrange flowers, and I raise GRASS POKéMON. I would never collect any that are unattractive.", "GRASS types heal, drain and outlast. One must never rush them.", "Your rival waits on ROUTE 103. A friendly match. How pleasant.", "Then ROXANNE's GYM in RUSTBORO. ROCK types. Do teach a BUDEW MUD SHOT. GROOKEY can learn THIEF. It is not super effective, but it hits well. The POKé MART sells both.", "Should you ever wish to hurry, TEXT SPEED and BATTLE SPEED may be found under OPTION.", "Please accept this TM. MAGICAL LEAF. It never misses. Rather elegant, I think."],
 ["ERIKA: A BADGE. How wonderful. Congratulations.", "That BADGE lets any of your POKéMON use CUT, without learning it. Every BADGE opens its move like that.", "Oh, dear. I am told your rival has chosen BUG types.", "Insects do eat leaves. It is the way of the garden, however unkind.", "Still, a healthy plant survives. Do take this MIRACLE SEED. It strengthens GRASS moves."],
 ["ERIKA: {PLAYER}. Oh! I nearly fell asleep again.", "Your rival is on ROUTE 110, and I hear they have stopped being gentle.", "In flower arranging, one strong stem holds up all the rest.", "ENERGY BALL. Let it be your strong stem. Use it with grace."],
 ["ERIKA: Five BADGES. You have bloomed, {PLAYER}.", "Your rival's BUG types wait on ROUTE 119. They will chew through GRASS moves.", "I asked my gardener what he does about insects. He said birds.", "AERIAL ACE. A few GRASS types may learn it. Do find out which."],
 ["ERIKA: LILYCOVE. The sea breeze makes me sleepy… Pardon me.", "Your rival is in town, and quite sure of the title. As are you, I hope.", "They say ZARUDE heals the whole forest it swings through. A GRASS type, of course. How lovely.", "ROCK SLIDE. It is not graceful. Against BUG types it need not be."],
 ["ERIKA: The POKéMON LEAGUE. Oh, my. I am wide awake.", "Your rival is at the door, with five POKéMON and a MEGA STONE.", "I have tended many gardens. I have never watched one grow like you did.", "Please take these, {PLAYER}. And do come to tea when you are CHAMPION."],
])
M["ELECTRIC"] = ("LT. SURGE", [
 ["Hey, kid! You {PLAYER}? BIRCH said you'd show! I'm LT. SURGE, the Lightning American!", "I tell you what, electric POKéMON saved me during the war! They zapped my enemies into paralysis!", "ELECTRIC types have one weakness. One! That's the best deal in the business!", "Your rival's on ROUTE 103. Friendly match. A drill, soldier! Don't go easy anyway!", "Then ROXANNE's GYM in RUSTBORO! Her GEODUDE is part GROUND. Your bolts do NOTHING to it! Plan B: SNARL on ELECTRIKE, DRAINING KISS on PIKACHU! Not super effective, but they hit! The POKé MART sells both!", "Move it, soldier, TEXT SPEED and BATTLE SPEED in OPTION go all the way to FAST!", "Here! TM for SHOCK WAVE! It never misses! Go get 'em, baby!"],
 ["LT. SURGE: A BADGE! Now you're talking!", "Listen up! That BADGE lets ANY of your POKéMON use CUT! No training needed! Every BADGE works like that!", "Listen up! Your rival picked GROUND types. The one weakness! Smart kid. I hate that!", "You can't shock dirt! I tried in the war! Nothing!", "So hit everything else twice as hard! Hang on to this MAGNET! More juice for ELECTRIC moves!"],
 ["LT. SURGE: {PLAYER}! Ten-hut!", "Your rival's on ROUTE 110, and the drill's over! Live fire from here on!", "In the war we had a rule. Bring the biggest gun you've got!", "THUNDERBOLT! That's the big gun! Light 'em up, baby!"],
 ["LT. SURGE: Five BADGES! You're officer material, kid!", "Your rival's GROUND types are dug in on ROUTE 119. Lightning does zip to them!", "A good soldier packs for the enemy he's got. Dirt hates the cold!", "ICE FANG! Not many ELECTRIC types can learn it. Find your biters!"],
 ["LT. SURGE: LILYCOVE! Shore leave! Hah, just kidding!", "Your rival's in town, cocky as a general. Wants that CHAMPION title bad. So do you!", "They say ZEKROM's tail is a generator, and it flies inside the thunderclouds. A real ELECTRIC type!", "SCALD! Hose 'em down! A few of yours can learn it! One more for the dirt!"],
 ["LT. SURGE: The POKéMON LEAGUE! Front line, kid!", "Your rival's at the gate! Five POKéMON and a MEGA STONE! That's a real army!", "I never said this to a rookie. You're the best I ever trained.", "Take these, {PLAYER}! Now go electrify 'em! That's an order!"],
])
M["PSYCHIC"] = ("SABRINA", [
 ["{PLAYER}. I knew you would come. I had a vision of your arrival.", "I am SABRINA. I have had psychic powers since I was a child. I bent a spoon, and never stopped.", "PSYCHIC types end a battle before the foe understands it began.", "Your rival is on ROUTE 103. A friendly match. I dislike fighting, but you may enjoy it.", "Then ROXANNE's GYM in RUSTBORO, and her ROCK types. I see a DROWZEE with LOW SWEEP, and a HATENNA with MAGICAL LEAF. The POKé MART sells both. You will need them.", "You will soon want TEXT SPEED and BATTLE SPEED, which are waiting under OPTION.", "Take this TM. PSYBEAM. It may leave them confused. I foresee you using it often."],
 ["SABRINA: Your first BADGE. I saw it last week.", "That BADGE lets any of your POKéMON use CUT. None of them must learn it. Every BADGE works that way.", "I also saw this. Your rival has chosen GHOST types.", "A mind cannot hold what has no body. I do not like them. I admit that.", "Strike first. This TWISTED SPOON will sharpen your PSYCHIC moves. It was mine."],
 ["SABRINA: {PLAYER}. You are four minutes early.", "Your rival is on ROUTE 110. They no longer hold back.", "Power is not noise. It is aim. I learned that the day I stopped breaking windows.", "PSYSHOCK. A thought made solid. It strikes where they are weakest."],
 ["SABRINA: Five BADGES. Exactly as I saw.", "Your rival's GHOST types are on ROUTE 119. Your PSYCHIC moves will do, but not enough.", "To fight a ghost, I looked into the dark. I did not enjoy it.", "SHADOW BALL. Most PSYCHIC types can learn it. Turn their own shadow on them."],
 ["SABRINA: LILYCOVE. So many loud minds here.", "Your rival is in town. They are certain they will be CHAMPION. I cannot see which of you is right.", "MEWTWO was made by people who wanted the strongest mind in the world. They got it. It did not thank them.", "DARK PULSE. One more answer to the GHOST types. I would rather not touch it again."],
 ["SABRINA: The POKéMON LEAGUE. My visions stop at that door.", "Your rival waits there, with five POKéMON and a MEGA STONE.", "I see the future. It has been a long time since I looked forward to it.", "…Take these, {PLAYER}. Surprise me."],
])
M["ICE"] = ("PRYCE", [
 ["Hm. So you are {PLAYER}. BIRCH said you would be young. They always are.", "I am PRYCE. I have been with POKéMON for some fifty years. I have seen a great deal of winter.", "ICE types have many weaknesses. So do people. What matters is what they endure.", "Your rival waits on ROUTE 103. A friendly match. Even a small frost teaches something.", "Then ROXANNE's GYM in RUSTBORO. ROCK types, and rock breaks ice. Teach WATER PULSE to a SENTRET, or MUD SHOT to a SWINUB. The POKé MART sells both.", "I like a slow pace, but you may change TEXT SPEED and BATTLE SPEED in OPTION.", "Take this TM. ICY WIND. It slows the foe. Old men appreciate that."],
 ["PRYCE: A BADGE. Hm. A beginning.", "That BADGE lets any of your POKéMON use CUT, without learning it. Every BADGE does the same for its move.", "I must tell you. Your rival has chosen STEEL types.", "Ice shatters on steel. I have watched it happen more often than I care to say.", "Then be the cold that cracks iron. This NEVER-MELT ICE will strengthen your ICE moves."],
 ["PRYCE: {PLAYER}. You have not quit. Good.", "Your rival is on ROUTE 110, and no longer gentle.", "POKéMON have many experiences in their lives, just as we do. I, too, have suffered much.", "ICE BEAM. One clean strike, after a long wait. That is how winter wins."],
 ["PRYCE: Five BADGES. You endure well, for your age.", "Your rival's STEEL types are on ROUTE 119. ICE moves will not move them.", "In a hard winter, an animal goes under the ground. There is sense in it.", "DIG. Some ICE types can learn it. STEEL has no answer to it."],
 ["PRYCE: LILYCOVE. Too warm. My knees prefer it, I admit.", "Your rival is in town, and sure of the title. The young are always sure.", "They say KYUREM is what was left behind when a greater dragon split in two. It waits, frozen, to be whole.", "BRICK BREAK. A plain blow. Steel remembers it."],
 ["PRYCE: The POKéMON LEAGUE. Hm. I was here once, long ago.", "Your rival is at the door, with five POKéMON and a MEGA STONE.", "I have taught for fifty years. Most gave up by the first snow. You did not.", "Take these, {PLAYER}. Winter is over. Go."],
])
M["DRAGON"] = ("CLAIR", [
 ["So you're {PLAYER}. BIRCH begged me to train you. I agreed, as a favor.", "I am CLAIR, the world's best DRAGON master. I can hold my own even against the ELITE FOUR.", "DRAGON types are slow to raise. Once they're grown, nothing is stronger. Don't waste them.", "Your rival is on ROUTE 103. A friendly match. I don't believe in those. Win it.", "Then ROXANNE's GYM in RUSTBORO. ROCK types. DRUDDIGON can learn METAL CLAW, and DRATINI WATER PULSE. The POKé MART sells both. Buy them. Don't argue.", "Don't dawdle, TEXT SPEED and BATTLE SPEED are under OPTION, and I expect you to use them.", "Take this TM. BREAKING SWIPE. It weakens the foe's ATTACK. Don't thank me."],
 ["CLAIR: A BADGE. Fine. That's the least I expected.", "That BADGE lets any of your POKéMON use CUT. None of them needs to learn it. Every BADGE works that way.", "Now listen. Your rival has chosen ICE types.", "The one thing dragons fear. I lost to it once. I am not going to discuss it.", "So don't lose. DRAGON CLAW. Clean and reliable. It is what I'd use."],
 ["CLAIR: {PLAYER}. You're still here. Hmph.", "Your rival is on ROUTE 110. No more lessons. Good. Lessons bore me.", "A dragon doesn't roar first. It simply strikes.", "Carry this DRAGON FANG. It sharpens every DRAGON move."],
 ["CLAIR: Five BADGES. …Not bad. Don't let it go to your head.", "Your rival's ICE types are on ROUTE 119. They'll freeze you solid if you only bring dragon moves.", "I asked my cousin LANCE what he does about ICE types. He was insufferable about it.", "ROCK SLIDE. Many DRAGON types learn it. It shatters ice."],
 ["CLAIR: LILYCOVE. Hmph. Crowded.", "Your rival is in town, saying they'll be CHAMPION. As if that seat weren't yours.", "RAYQUAZA has lived above the clouds for hundreds of millions of years. It answers to no one. I respect that.", "IRON HEAD. One more for the ICE types. I expect you to use it properly."],
 ["CLAIR: The POKéMON LEAGUE. I should have been CHAMPION here. I'm aware.", "Your rival is at the door with five POKéMON and a MEGA STONE.", "I don't say this. Ever. You're better than I was at your age.", "Take these and go, {PLAYER}, before I change my mind."],
])
M["DARK"] = ("KAREN", [
 ["You're {PLAYER}? BIRCH said you'd be interesting. We'll see.", "I'm KAREN. I was one of the ELITE FOUR, back home. I love DARK types.", "I find their wild, tough image so appealing. And they fight dirty. I like that best.", "Your rival's on ROUTE 103. A friendly match. Be as unfriendly as you like.", "Then ROXANNE's GYM in RUSTBORO. She hides behind ROCK types. Teach SCRAGGY LOW SWEEP: it cracks them. Or teach MUD SHOT to a NICKIT. The POKé MART sells both.", "If waiting bores you, TEXT SPEED and BATTLE SPEED under OPTION are yours to play with.", "Here. SNARL. It cuts the foe's power while it hurts them. Rude, isn't it?"],
 ["KAREN: A BADGE. Good. I'd have been bored otherwise.", "That BADGE lets any of your POKéMON use CUT. Nobody has to learn it. Every BADGE works like that.", "Your rival picked FIGHTING types. Straight punches, all heart, no tricks.", "It's the one thing that works on us. Annoying.", "So make them miss the chance. BLACK GLASSES. DARK moves hit harder through them."],
 ["KAREN: {PLAYER}. You kept me waiting. I don't mind.", "Your rival's on ROUTE 110, and finally taking you seriously.", "People ask me which POKéMON are strong. I tell them that's only what selfish people see.", "DARK PULSE. It's the best I have for you. Use it on the ones you like least."],
 ["KAREN: Five BADGES. You do have what it takes.", "Your rival's FIGHTING types are on ROUTE 119. DARK moves won't slow them down.", "So hit them from where they can't punch. Above.", "AERIAL ACE. Plenty of DARK types learn it. It never misses, either."],
 ["KAREN: LILYCOVE. I like a town with a little night life.", "Your rival's here, telling everyone they'll be CHAMPION. Cute.", "YVELTAL takes the life around it when its own runs out. People call that evil. I call it honest.", "PLAY ROUGH. Sweet name. FIGHTING types find it less sweet."],
 ["KAREN: The POKéMON LEAGUE. I've stood on the other side of that door.", "Your rival's waiting. Five POKéMON, one MEGA STONE. They mean it.", "Strong POKéMON, weak POKéMON. Truly skilled TRAINERS win with their favorites.", "You did, all the way here. I like that. Take these, {PLAYER}. Go get them."],
])
M["FAIRY"] = ("VALERIE", [
 ["Oh, if it isn't {PLAYER}. PROF. BIRCH said a young TRAINER would come fluttering along.", "I am VALERIE. I make kimono. I have always wished to be a POKéMON myself.", "The FAIRY types are elusive. They look fluffy and tender. The DRAGONS know better.", "Your rival waits on ROUTE 103. A friendly match. How charming.", "Then ROXANNE's GYM in RUSTBORO. ROCK types, unyielding. MAGICAL LEAF for a FLABéBé, WATER PULSE for a CLEFFA. The POKé MART sells both. Petals and rain wear down stone.", "If the hours drift too slowly, TEXT SPEED and BATTLE SPEED are tucked away under OPTION.", "A gift. DRAINING KISS. It takes their strength and makes it yours. Delicate, no?"],
 ["VALERIE: A BADGE. It suits you.", "That BADGE lets any of your POKéMON use CUT, without learning it. Every BADGE is like that.", "Ah, but a small cloud. Your rival has chosen POISON types.", "Poison wilts every flower. Even I find them difficult to love.", "A little light, then. DAZZLING GLEAM. Poison shrugs it off, but BRAWLY's FIGHTING types will not."],
 ["VALERIE: {PLAYER}. You arrived like a petal on the wind.", "Your rival is on ROUTE 110, and has stopped being gentle.", "When I design, the smallest charm is the one I save for last.", "This FAIRY FEATHER. Let it lift your FAIRY moves."],
 ["VALERIE: Five BADGES. You are becoming something lovely.", "Your rival's POISON types wait on ROUTE 119. FAIRY moves will not trouble them.", "The mind is stronger than any venom. I am almost sure I read that.", "PSYCHIC. Many FAIRY types can learn it. A most refined answer."],
 ["VALERIE: LILYCOVE. The sea is the same blue as my favorite silk.", "Your rival is in town, and says the CHAMPION's seat is theirs. How bold.", "XERNEAS shares its life with the whole forest, then sleeps as a tree for a thousand years. I envy it terribly.", "DIG. It is not elegant. POISON types deserve no elegance."],
 ["VALERIE: The POKéMON LEAGUE. Such a serious place.", "Your rival is at the door, with five POKéMON and a MEGA STONE.", "I wished to become a POKéMON. Watching you with yours, I think I understand them a little now.", "Take these, {PLAYER}. Go, and be dazzling."],
])

# After the second trial, the practice fight (src/monotype/practice.c): what they say as they appear, and after
# the Mega Evolution. The words about the button are the same for all (data/scripts/monotype_trials.inc).
MEGA = {
    "NORMAL": ("WHITNEY: {PLAYER}! That's a MEGA RING! You have to try it. Right now!", "WHITNEY: Eeee! So cute AND so strong! I'm jealous!"),
    "FIGHTING": ("CHUCK: WAHAHAH! A MEGA RING! Don't just wear it. Try it now!", "CHUCK: WAHAHAH! Now THAT is muscle! Years of training in one second!"),
    "FLYING": ("FALKNER: A MEGA RING. Don't wait for a real storm. Try it now.", "FALKNER: Magnificent. I have never seen wings rise like that."),
    "POISON": ("JANINE: Fwahaha! A MEGA RING! A ninja tests a new blade first. Try it now!", "JANINE: Whoa! Father never showed me one that strong! Fwahaha!"),
    "GROUND": ("CLAY: Hrmph. A MEGA RING. No sense ownin' a tool you ain't tried. Do it now.", "CLAY: Hrmph. Now that's what I call a return on investment."),
    "ROCK": ("BROCK: {PLAYER}, a MEGA RING! Let's try it together, right now.", "BROCK: Did you see that? Rock-solid. You two were made for it."),
    "BUG": ("BUGSY: A MEGA RING!! I've only read about them! Try it now, please!", "BUGSY: It changed shape right there! I'm going to need a bigger notebook!"),
    "GHOST": ("MORTY: I saw this ring in a vision. Try it now. I want to watch.", "MORTY: Yes. That is the shape I saw. Even I felt a chill."),
    "STEEL": ("JASMINE: …A MEGA RING. Um… would you try it now? I'd like to see.", "JASMINE: …Oh. It shone brighter than my lighthouse."),
    "FIRE": ("BLAINE: Hah! A MEGA RING! Practical exam! Try it right now!", "BLAINE: Correct!! Full marks! I felt the heat from over here!"),
    "WATER": ("MISTY: A MEGA RING?! Well, don't just stare at it. Try it now!", "MISTY: Okay, WOW. That's a WATER type at high tide!"),
    "GRASS": ("ERIKA: Oh! A MEGA RING. That woke me up. Do try it now.", "ERIKA: How splendid. I have never seen anything bloom so fast."),
    "ELECTRIC": ("LT. SURGE: A MEGA RING! New weapon, soldier! Test fire it, now!", "LT. SURGE: BOOM, baby! Now that's what I call full power!"),
    "PSYCHIC": ("SABRINA: The ring. I foresaw it. You are about to try it. Now.", "SABRINA: Its mind just grew tenfold. I heard it from here."),
    "ICE": ("PRYCE: Hm. A MEGA RING. At my age one does not wait. Try it now.", "PRYCE: Hm! In fifty years I have seen few winters so fierce."),
    "DRAGON": ("CLAIR: A MEGA RING. Hmph. Don't make me wait. Try it now.", "CLAIR: …Hmph. That was actually impressive. Don't quote me."),
    "DARK": ("KAREN: A MEGA RING. You're not putting that away untried. Now.", "KAREN: Mm. Wild, tough and gorgeous. Just how I like them."),
    "FAIRY": ("VALERIE: A MEGA RING! How it sparkles. Do try it on at once.", "VALERIE: Oh, what a transformation. No kimono could compare."),
}

def wrap_box(box: str) -> str:
    box = box.replace("{PLAYER}", "PLAYERX").replace(" SPEED", "~SPEED")  # an option's name stays on one line
    lines = balance(textwrap.wrap(box, WIDTH, break_long_words=False, break_on_hyphens=False), WIDTH)
    lines = [line.replace("PLAYERX", "{PLAYER}").replace("~SPEED", " SPEED") for line in lines]
    out = lines[0]
    for i, line in enumerate(lines[1:], 1):
        out += ("\\n" if i == 1 else "\\l") + line
    return out

# Named in Oldale's box for learning the row's TM move by itself: the table has nothing to sell for it (TXT-048).
# tests/unit/monotype/mentor.c holds the level and the move against the learnset.
LEARNS_ITSELF = {"GROUND": {"SANDSHREW"}}


def check_roxanne(type_name: str, box: str) -> None:
    """Oldale's box about ROXANNE names exactly the Pokémon and the TMs of the generated table (data/gym_advice.h,
    monotype_gym_advice.py), and the type's LEARNS_ITSELF. A Pokémon of hers is written "her LILEEP" and doesn't count."""
    here = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
    read = lambda path: open(os.path.join(here, path), encoding="utf-8").read()
    row = re.search(r"\[TYPE_%s\] =\n    \{\n(.*)" % type_name, read("src/monotype/data/gym_advice.h"))[1]
    table = {name for pick in re.findall(r"SPECIES_(\w+), ITEM_TM_(\w+)", row) for name in pick}
    table |= LEARNS_ITSELF.get(type_name, set())
    known = set(re.findall(r"SPECIES_(\w+)", read("include/constants/species.h"))) | set(re.findall(r"F\((\w+)\)", read("include/constants/tms_hms.h")))
    text = re.sub(r"\bher [A-Z]+", "", box, flags=re.I).replace("é", "E").replace("♀", "_F").replace("♂", "_M")
    words = re.findall(r"\w+", text)
    said = {name for n in (1, 2, 3) for i in range(len(words)) if (name := "_".join(words[i:i + n])) in known}
    assert said == table, f"{type_name}: Oldale's box about ROXANNE says {sorted(said)}, the table {sorted(table)}"


if __name__ == "__main__":
    print("// Generated by dev_scripts/monotype_mentor_text.py: edit the dialogue there.")
    for type_name, (name, scenes) in M.items():
        assert len(scenes) == 6, type_name
        assert [i for i, box in enumerate(scenes[0]) if "ROUTE 103" in box] == [3], f"{type_name}: ROUTE 103 goes in Oldale's fourth box"
        check_roxanne(type_name, scenes[0][4])
        print(f"#define MENTOR_NAME_{type_name} \"{name}\"")
        print(f"static const u8 *const sMentorScenes_{type_name}[] =\n{{")
        for scene in scenes:
            print('    COMPOUND_STRING("' + "\\p".join(wrap_box(box) for box in scene) + '"),')
        print("};")
        print(f"static const u8 *const sMentorMega_{type_name}[] =\n{{")
        for box in MEGA[type_name]:
            print(f'    COMPOUND_STRING("{wrap_box(box)}"),')
        print("};")
