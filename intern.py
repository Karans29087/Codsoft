# Rule-Based Chatbot

print("🤖 Chatbot: Hello! I am a simple rule-based chatbot.")
print("Type 'bye' to end the conversation.\n")

while True:
    user = input("You: ").lower().strip()

    if user in ["hello", "hi", "hey"]:
        print("Chatbot: Hello! How can I help you?")

    elif "how are you" in user:
        print("Chatbot: I'm doing great! Thanks for asking.")

    elif "your name" in user:
        print("Chatbot: My name is RuleBot.")

    elif "help" in user:
        print("Chatbot: I can answer simple questions like greetings, time, date, and my name.")

    elif "time" in user:
        from datetime import datetime
        print("Chatbot: Current time is", datetime.now().strftime("%H:%M:%S"))

    elif "date" in user:
        from datetime import datetime
        print("Chatbot: Today's date is", datetime.now().strftime("%d-%m-%Y"))

    elif "thank" in user:
        print("Chatbot: You're welcome!")

    elif user in ["bye", "exit", "quit"]:
        print("Chatbot: Goodbye! Have a nice day.")
        break

    else:
        print("Chatbot: Sorry, I don't understand that. Please try another question.")