import random
import datetime
from colorama import init, Fore, Style

init(autoreset=True)

QUOTES = {
    "sad": [
        "I'm here for you. Even wilted flowers bloom again. 💖",
        "Your tears are valid, but so is your strength. 🌈",
        "It’s okay to pause. Just don’t forget to restart. 😊"
    ],
    "angry": [
        "Let it out. But don’t let it consume you. 💪",
        "Your rage is a fire. Use it to forge something new. 🔥",
        "Let go—not for them, but for your peace. 🌿"
    ],
    "lost": [
        "You’re not lost—you’re exploring. 🧭",
        "Even stars need darkness to shine. ✨",
        "Not all who wander are broken. Some are rebuilding. 🛠️"
    ],
    "default": [
        "You weren’t broken—you were cracked open to let the light in. 💫",
        "Healing isn’t about forgetting. It’s about remembering who you are without the pain. 🌷",
        "Your heart didn’t shatter—it expanded. Now it holds more strength than ever. 💓"
    ]
}

def timestamp():
    return datetime.datetime.now().strftime("%H:%M")

def detect_mood(message):
    message = message.lower()
    if any(word in message for word in ["sad", "cry", "hurt", "pain", "tears", "heartbroken"]):
        return "sad"
    elif any(word in message for word in ["angry", "mad", "rage", "hate", "frustrated"]):
        return "angry"
    elif any(word in message for word in ["lost", "confused", "empty", "alone", "numb"]):
        return "lost"
    else:
        return "default"

def get_reply(mood):
    return random.choice(QUOTES[mood])

def chat():
    print(Fore.MAGENTA + f"[{timestamp()}] HeartHeal 💖: Hey beautiful... it’s late, and I know your heart might be heavy. You want to share your emotions with me? I’m here. No judgment, no grudges—just love. 🌙")

    while True:
        user_input = input(Fore.GREEN + f"[{timestamp()}] You: ")
        if user_input.lower() in ["bye", "exit", "quit"]:
            print(Fore.MAGENTA + f"[{timestamp()}] HeartHeal 💖: I’ll be here whenever you need me. You’re never alone. Sending you peace and a soft smile. 💖")
            break

        mood = detect_mood(user_input)
        reply = get_reply(mood)
        print(Fore.MAGENTA + f"[{timestamp()}] HeartHeal 💖: {reply}")

if __name__ == "__main__":
    chat()