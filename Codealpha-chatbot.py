# chatbot.py

import datetime

print("🤖 Smart Chatbot (type 'bye' to exit)")
print("Type 'help' to see what I can do.\n")

name = ""

while True:
    user = input("You: ").lower()

    # Exit
    if user == "bye":
        print("Bot: Goodbye! Have a great day 😊")
        break

    # Help menu
    elif user == "help":
        print("""
Bot Commands:
- hello
- what is your name
- ask time
- my name is ___
- add numbers
- how are you
- bye
""")

    # Greetings
    elif "hello" in user or "hi" in user:
        print("Bot: Hello there! 👋")

    # Bot name
    elif "your name" in user:
        print("Bot: I am a Python Chatbot created by Sri.")

    # User name memory
    elif "my name is" in user:
        name = user.replace("my name is", "").strip()
        print(f"Bot: Nice to meet you, {name}!")

    elif "who am i" in user:
        if name:
            print(f"Bot: You are {name} 😊")
        else:
            print("Bot: I don't know your name yet. Tell me using 'my name is ___'.")

    # Time
    elif "time" in user:
        now = datetime.datetime.now()
        print("Bot: Current time is", now.strftime("%H:%M:%S"))

    # Simple addition
    elif "add" in user:
        try:
            nums = user.replace("add", "").split()
            total = sum(int(n) for n in nums)
            print("Bot: The sum is", total)
        except:
            print("Bot: Please give numbers like 'add 5 10 20'")

    # How are you
    elif "how are you" in user:
        print("Bot: I'm doing great! Thanks for asking.")

    # Default reply
    else:
        print("Bot: Sorry, I didn't understand that. Type 'help'.")