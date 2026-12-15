"""The bosses' type lines and the rival's dialogue: python3 dev_scripts/monotype_boss_text.py

Writes src/data/monotype_boss_text.h (the line a boss says just before the battle, src/monotype_lines.c)
and rewrites the rival's text in the six maps they fight in. Edit the dialogue here and run it again.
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


# Words as wide as the longest thing each placeholder can stand for, to wrap by.
STAND_INS = {"{PLAYER}": "PLAYERX", "{RIVAL}": "RIVALXX", "{T}": "TYPEXXXX"}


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
    return "\\p".join(out).replace("{T}", "{STR_VAR_1}")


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
    for map_name, texts in RIVAL.items():
        path = REPO / "data/maps" / map_name / "scripts.inc"
        script = path.read_text()
        for key, text in texts.items():
            names = key.split("/") if "/" in key else ["May" + key, "Brendan" + key]
            for name in names:
                label = f"{map_name}_Text_{name}:\n"
                start = script.index(label) + len(label)
                end = re.compile(r"^(?!\t\.string)", re.M).search(script, start).start()
                script = script[:start] + rival_text(text) + script[end:]
        path.write_text(script)


if __name__ == "__main__":
    main()
