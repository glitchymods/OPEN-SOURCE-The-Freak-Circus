# The Freak Circus: Behind the Curtain — fan-made AU route
# Uses the original MC name/pronoun setup and character definitions.
label au_circus_start:
    $ au_trust_pierrot = 0
    $ au_trust_harlequin = 0
    $ au_clue = 0
    scene black
    with dissolve
    centered "THE FREAK CIRCUS: BEHIND THE CURTAIN"
    pause 1.0
    narrator "In this version, the invitation arrives before the first performance."
    narrator "A black envelope waits beneath your door. Its paper smells faintly of rain and sawdust."
    mc "My name is on it... and I never told anyone where I live."
    "Inside is a single ticket and a note: 'Come backstage. The show has already begun.'"
    menu:
        "What do you do with the ticket?"
        "Keep it. I want answers.":
            $ au_clue += 1
            narrator "You slip the ticket into your pocket. Curiosity has always been louder than caution."
        "Burn it. This is a bad idea.":
            narrator "The flame curls blue around the paper. By morning, the ticket is back beneath your door."
            $ au_clue += 1
    scene black
    with fade
    "That evening, the circus stands at the edge of town. No posters announced its arrival. Yet every tent is lit."
    mc "I don't remember this place being here yesterday."
    "A figure waits beside the entrance: Pierrot, still as a painted sign."
    p "You came. I was beginning to think the letter had frightened you away."
    mc "You sent it?"
    p "I delivered it. That is not quite the same thing."
    menu:
        "How do you answer Pierrot?"
        "Ask him what the circus wants from you.":
            $ au_trust_pierrot += 1
            p "A question deserves an honest answer. Unfortunately, I don't have one yet."
        "Tell him you don't trust him.":
            p "Good. Trust should never be given away at the entrance."
        "Ask whether he is in danger too.":
            $ au_trust_pierrot += 2
            p "...That is not what people usually ask me. Thank you."
    "A laugh drifts from the striped tent. Harlequin steps into the lantern light."
    a "Pierrot, you're keeping our guest outside. How terribly rude."
    mc "You both seem to know why I'm here."
    a "We know why the letter chose you. The reason is still a mystery."
    menu:
        "Who do you follow?"
        "Pierrot, toward the quiet tent.":
            $ au_trust_pierrot += 1
            jump au_pierrot_scene
        "Harlequin, toward the bright tent.":
            $ au_trust_harlequin += 1
            jump au_harlequin_scene
        "Neither. Search the ticket booth.":
            $ au_clue += 2
            jump au_ticket_scene

label au_pierrot_scene:
    "Pierrot leads you to a narrow tent filled with empty chairs. Every chair faces a mirror."
    p "The mirrors show what the audience expects to see. Not always what is there."
    mc "And what do you see?"
    p "Someone who keeps choosing to stay, even when the exit is open."
    menu:
        "What do you tell him?"
        "Maybe I want to understand you.":
            $ au_trust_pierrot += 2
            p "Then I will try not to hide everything behind a smile."
        "I'm only here for the truth.":
            $ au_clue += 1
            p "Then look carefully. The truth is rarely center stage."
    jump au_convergence

label au_harlequin_scene:
    "Harlequin takes you through a corridor of painted scenery. Behind each flat is a different version of the same circus."
    a "A stage is a promise. It says: for a little while, you may believe something impossible."
    mc "And backstage?"
    a "Backstage is where we decide what the audience is allowed to believe."
    menu:
        "Do you play along?"
        "Ask what he is hiding.":
            $ au_clue += 1
            $ au_trust_harlequin += 1
            a "Excellent. You might be more interesting than the others."
        "Tell him the act is convincing.":
            $ au_trust_harlequin += 2
            a "Careful. Compliments are another kind of contract."
    jump au_convergence

label au_ticket_scene:
    "The ticket booth is empty, but a ledger lies open. Your name appears beside three dates: yesterday, tonight, and tomorrow."
    mc "Tomorrow hasn't happened yet."
    "A gloved hand closes the ledger. The Jester stands on the other side of the booth."
    j "And yet you are already late for it."
    mc "What does that mean?"
    j "It means you should stop reading things that haven't decided to be true."
    $ au_clue += 1
    jump au_convergence

label au_convergence:
    scene black
    with dissolve
    "A bell rings once. Across the grounds, every performer stops moving."
    "Columbina stands beneath the central spotlight, holding a second envelope."
    co "The first letter brought you here. This one decides whether you leave."
    mc "Why me?"
    co "Because the circus has begun repeating the same night. Someone must remember a different ending."
    if au_clue >= 2:
        "You recognize the dates from the ledger. The loop is written into the circus's schedule."
    if au_trust_pierrot >= 2:
        p "I will tell you what I know. Even if it costs me my place here."
    if au_trust_harlequin >= 2:
        a "If we change the show, we change all of us. I hope you understand that."
    menu:
        "The final bell is waiting. What will you do?"
        "Ask everyone to break the cycle together.":
            jump au_ending_together
        "Take the ledger and escape alone.":
            jump au_ending_escape
        "Step into the spotlight and demand the truth.":
            jump au_ending_truth
        "Stay after the others leave and listen to the empty tent.":
            jump au_ending_secret

label au_ending_together:
    scene black
    with fade
    "For the first time, the performers stand together without taking their marks."
    mc "No more rehearsing the same pain. We choose what happens next."
    if au_trust_pierrot >= 1 and au_trust_harlequin >= 1:
        "Pierrot and Harlequin exchange a wary look, then stand beside you."
        "The bell rings again. This time, it sounds like the end of a performance."
        centered "ENDING: A NEW KIND OF SHOW"
    else:
        "The silence holds, but not everyone is ready to trust one another. The cycle breaks unevenly."
        centered "ENDING: THE HALF-RAISED CURTAIN"
    return

label au_ending_escape:
    scene black
    with fade
    "You take the ledger and run. The exit appears exactly where the ticket promised it would."
    "Outside, dawn is breaking. The circus is gone. In your pocket, the ledger turns to a blank page."
    mc "At least this time, tomorrow belongs to me."
    centered "ENDING: THE EMPTY ROAD"
    return

label au_ending_truth:
    scene black
    with fade
    "You step into the spotlight. The painted stars above you begin to peel away."
    mc "Who is writing this show? Who keeps sending us back?"
    "The answer comes from the seats, from the mirrors, and from the voice that has followed you since the first letter."
    "The circus is not a prison built around its performers. It is a story that refuses to reach its final page."
    centered "ENDING: THE RINGMASTER'S TRUTH"
    return

label au_ending_secret:
    scene black
    with fade
    "After midnight, you return to the ticket booth. The ledger is open to a page that was not there before."
    if au_clue >= 3:
        "Every repeated date has been crossed out. Beneath them is a new line, written in your handwriting: 'The next show is ours.'"
        centered "SECRET ENDING: THE AUTHOR'S SEAT"
    else:
        "The page is blank. A familiar laugh echoes from somewhere behind the curtains."
        centered "ENDING: ONE MORE PERFORMANCE"
    return
