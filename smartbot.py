import random
import datetime

# Color formatting for terminal
def color_text(text, color_code):
    return f"\033[{color_code}m{text}\033[0m"

print(color_text("Hello! I’m SmartBot 🤖. What’s your name?", "96"))
user_name = input("You: ").strip().title()

print(color_text(f"Nice to meet you, {user_name}! Type 'bye' to exit.", "93"))

# Pre-made response sets
greetings = [
    f"Hello {user_name}, how’s your day going?",
    f"Hey {user_name}, great to see you again!",
    "Hi there! Ready to chat?"
]

jokes = [
    "Why did the computer go to the doctor? Because it caught a virus! 💻🤒",
    "Why do Java developers wear glasses? Because they can’t C#! 🤓",
    "I told my computer I needed a break... it froze. 🥶"
]

while True:
    user_input = input(color_text(f"{user_name}: ", "92")).lower()

    if any(word in user_input for word in ["hi", "hello", "hey"]):
        print(color_text("SmartBot: " + random.choice(greetings), "95"))

    elif "time" in user_input:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        print(color_text(f"SmartBot: The current time is {current_time}.", "94"))

    elif "joke" in user_input:
        print(color_text("SmartBot: " + random.choice(jokes), "93"))

    elif "your name" in user_input or "who are you" in user_input:
        print(color_text("SmartBot: I’m SmartBot, version 2.0 — cooler than the rest 😎", "96"))

    elif "bye" in user_input or "exit" in user_input:
        print(color_text(f"SmartBot: Goodbye {user_name}! Stay awesome! 👋", "91"))
        break

    else:
        witty_replies = [
            "Hmm… interesting. Tell me more.",
            "That’s deep… are you a philosopher?",
            "Oh wow, I never thought about it that way!",
            "Processing... Done! But I still don’t get it 😅"
        ]
        print(color_text("SmartBot: " + random.choice(witty_replies), "92"))
