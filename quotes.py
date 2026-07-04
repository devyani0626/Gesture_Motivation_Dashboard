import random

quotes = {

    "thumbs": [
        "Great job! Keep moving forward.",
        "Success begins with one positive step.",
        "Believe in yourself every single day.",
        "Your hard work is paying off.",
        "Confidence creates opportunities."
    ],

    "fist": [
        "Stay strong. Every challenge makes you stronger.",
        "Discipline beats motivation.",
        "Strength comes from consistency.",
        "Never quit halfway.",
        "Push yourself beyond your limits."
    ],

    "welcome": [
        "Every new day is another chance to grow.",
        "Smile. Today is full of possibilities.",
        "Stay positive and inspire others.",
        "Your journey starts now.",
        "Success welcomes those who prepare."
    ],

    "focus": [
        "Focus on your goal, not the obstacles.",
        "Small progress every day adds up.",
        "Stay locked in.",
        "Distractions steal dreams.",
        "One step at a time."
    ],

    "index": [
        "Choose the right direction.",
        "Point your energy toward success.",
        "Every decision shapes your future.",
        "Stay on the right path.",
        "Aim with purpose."
    ],

    "trophy": [
        "Victory belongs to those who never give up.",
        "Champions are built, not born.",
        "Celebrate every achievement.",
        "Success is earned every day.",
        "You did it! Keep winning."
    ],

    "call": [
        "Connect with opportunities.",
        "Communication builds success.",
        "Great ideas deserve to be shared.",
        "Reach out and grow.",
        "Every conversation matters."
    ],

    "four": [
        "Almost there. Keep pushing.",
        "Progress is better than perfection.",
        "Stay patient and trust yourself.",
        "Keep climbing.",
        "Consistency creates excellence."
    ],

    "ok": [
        "Everything is under control.",
        "Stay calm and confident.",
        "You're doing amazing.",
        "Trust your preparation.",
        "Believe. Achieve. Repeat."
    ],

    "rock": [
        "Break every limit.",
        "Stand out from the crowd.",
        "Dream big. Work hard.",
        "Nothing is impossible.",
        "Your energy defines your success."
    ],

    "unknown": [
        "Show a gesture to begin!",
        "Ready when you are.",
        "Let's achieve something amazing today.",
        "Waiting for your gesture...",
        "Raise your hand to start."
    ]
}


def get_quote(gesture):

    if gesture in quotes:
        return random.choice(quotes[gesture])

    return random.choice(quotes["unknown"])