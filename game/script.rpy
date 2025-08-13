define s = Character ("Scaramouche")
define k = Character ("Kazuha")
define o = Character ("???")
define n = Character(None, what_prefix="", what_suffix="")

image k1:
    "Images/kazuha.png"
    zoom 0.5
    yoffset 70

image s1:
    "Images/scara.png"
    zoom 0.5
    yoffset 100

image ruangTamu = "images/room.png"
image 1 = "images/adegan1.png"
image luar = "images/luar.png"
image jembatan = "images/Tak berjudul278_20250813143954.png"

init:
    transform shiver:
        linear 0.05 xoffset -5
        linear 0.05 xoffset 5
        repeat 5

init:
    transform jump:
        linear 0.1 yoffset -15
        linear 0.1 yoffset 0
        linear 0.05 yoffset -5
        linear 0.05 yoffset 0

label start:
    scene ruangTamu
    show k1 
    with fade
    n "2.34 a.m. The EDM is chewing through his brain. His friends are lost in chaos, and he stuck in the corner wondering why he came."
    show k1 at jump
    k "It's getting boring.."
    menu:
        "Steps outside for air":
            jump choice1
        "Try to find his friends":
            jump choice2
        "Stay and endure the music":
            jump choice3

label choice1:
    scene luar with fade
    show k1 at jump
    k "Better."
    n "The cold air was a relief."
    n "He light a cigarettes and send a quick text to the group chat: Outside."
    show k1 at jump
    k "Doubt they'll read it."
    n "A voice cut in."
    o "Not feeling the party?"
    n "He turned his head—"
    hide k1
    show s1 with fade
    n "Oh."
    show k1 at left
    show s1 at right
    with fade
    n "Pale skin like moonlight. dark eyes, sheer black top under a short, soft jacket, black jeans. The stranger look like he stepped straight out monochrome film reel."
    n "And he's.. beautiful. ethereally so."
    menu: 
        "Too many people. Not my scene.":
            jump choice4
        "Only if you're not here too rob me.":
            jump choice5
        "Just need some air":
            jump choice6
        
label choice4:
    show k1 at left, jump
    k "Too many people."
    n "Kazuha letting the words fall out without thinking."
    k "Not my scene."
    n "The stranger tilt his head, studying at him like he's trying to decided whether i'm a liar or lost cause."
    n "Then, instead of teasing him, he just... smiles. Warmly."
    show s1 at right, jump
    o "Yeah. I figured."
    o "You've got that look — the 'rather be anywhere else' look."
    n "The stranger voice was calm, a little too smooth for someone i've just met."
    n "It's make the cold air feel... less cold."
    show k1 at left, jump
    k "guilty as charged."
    show s1 at right, jump
    o "Well... lucky for you, i'm much better company than a crowd."
    n "It's sound line promise."
    show k1 at left, jump
    k "Guess you're not a crowd person either?"
    show s1 at right, jump
    o "Oh, i am. But i'm more of a.. one-on-one person. Quality over quantity."
    n "He steps a little closer, enough for Kazuha to catch a faint, warm scent on him — subtle but impossible to ignore."
    show k1 at left, jump
    k "That's... nice."
    show s1 at right, jump
    o "Nice' isn't the word i was going for."
    o "Tell me, do you notice what i'm wearing?"
    n "Kazuha hesitate before inhaling again. It's floral, maybe, but not too sweet — something light that still lingers in the air between them."
    show k1 at left, jump
    k "It's suit you,"
    n "The stranger tilt his head, his smile almost shy this time."
    show s1 at right, jump
    o "Careful. You keep saying things like that and i'll think you like me."
    scene jembatan
    n "...."
    n "The quiet between them.. comfortable. Kazuha didn't expect that."
    n "Thay walk side-by-side without speaking, the muffled chaos of the party fading into the background."
    show s1 at right, jump
    o "You know... most people tell me their name by now."
    show k1 at left, jump
    k "You first,"
    show s1 at right, jump
    o "Hm. You don't trust me yet."
    show k1 at left, jump
    k "Not exactly."
    show s1 at right, jump
    o "Then i guess i'll have to earn it."
    n "We walk without speaking for a while."
    n "The noises of the party afdes behind them, replaced by the rhrythmic creak of the bridge under they steps."
    show 1 with fade
    n "The stranger leans against the railing, the moonlight catching in his hair."
    o "So.. you came out here to escape the crowd. Did you find what are you looking for?"
    k "Maybe."
    k "Peace, i guess. And now... maybe curiosity."
    o "Curiosity can be dangerous, you know."
    k "So can ignore it."
    n "...."
    o "You know... you don't look like you belong in that party."
    k "And you do?"
    o "No. But i'm not looking for somewhere to belong."
    n "His eyes hold Kazuha's for a long, unbroken moment."
    n "Then he leans forward just slightly — not forcing, just {i}inviting{/i}."
    n "The air smells faintly of the river, but the parfume on him is stronger — it cuts through the night like it belongs here."
    o "You're staring."
    k "I do."
    n "Kazuha's hand brushing against him — slow, testing — and when he didn't pull away, Kazuha leans in."
    n "He leans in, slow enough to give him time to stop him, but he don't."
    n "They lips meet in a kiss that's neither rushed nor hesitant — just quiet and grounding, like the night itself."
    n "When they finally part, Kazuha's breath is warm against his skin."
    o "It's Scaramouche."
    n "kazuha blinks."
    k "That your real name?"
    s "Depends on what you call real."
    s "I never get your name."
    k "kazuha."
    k "Kaedehara Kazuha."
    n "Scaramouche repeated his name like he's tasting it."
    s "Guess you're not so shy after all, {i}Kazuha.{/i}"

label choice5:
    n "Kazuha letting a grin curl at the edge of his lips."
    show k1 at left, jump
    k "Only if you're not here to rob me."
    n "The stranger blinks once, then bursts into a short, amused laugh — the kind of laugh that says 'I like you already.'"
    show s1 at right, jump
    o "Bold assumption."
    o "And if i am here to rob you?"
    n "There's a playful glint in his eyes. The kind that make you think he'd pickpocket your wallet just to hand it back latter."
    show k1 at left, jump
    k "Then i hope you at least make it worth my time."
    show s1 at right, jump
    o "Trust me. I always do."
    n "He leans forward just a fraction, the world narrowing until the scent of him slides into Kazuha's senses — intoxicating, deliberate."
    show k1 at left, jump
    k "Is that supposed to distract me?"
    show s1 at right, jump
    o "Is it working?"
    show k1 at left, jump
    k "Maybe."
    show s1 at right, jump
    o "Good."
    n "Kazuha pretend to study him for a moment, then take in another slow breath."
    show k1 at left, jump 
    k "Something floral, with spice. And maybe a little arrogance."
    show s1 at right, jump
    o "Mm, close. You missed the part where it's supposed to drive you crazy."
    show k1 at left, jump
    k "Supposed to?"
    show s1 at right, jump
    o "You tell me, pretty boy."

label choice6:
    show k1 at left, jump
    k "Just need some air."
    n "Kazuha keep his voice short, the kind of tone that usually keeps people from asking more questions."
    n "But this one doesn't back off."
    show s1 at right, jump
    o "Mhm. Sure. And here i thought you came out to meet me."
    show k1 at left, jump 
    k "You're awfullt confident for someone i've known for thirty seconds."
    show s1 at right, jump
    o "You didn't walk away. That's confidence is enough."
    n "Kazuha glance away, trying to ignore the faint scent between them — not strong, but enough to catch his attention."
    show k1 at left, jump
    k "You wear a cologne?"
    show s1 at right, jump
    o "I do. Suprised you noticed."
    show k1 at left, jump
    k "It's hard to miss."
    n "It's subtle — not something that demands attention, but the kind that creeps into your senses before you realize it's there."
    show k1 at left, jump
    k "You could get in trouble wearing something that distracting."
    n "The stranger chuckles."
    show s1 at right, jump
    s "Maybe i like trouble."
    show k1 at left, jump
    k "That so?"
    show s1 at right, jump
    o "That so. Now.. are you going to keep standing all the way over there, or are you going to let me keep distracting you?"
    
    

