print("🤖 ChatBot: Hello! Type 'bye' to exit.")

while True:
    user_input = input("You: ").lower()

    if user_input in ["hello", "hi", "hey"]:
        print("🤖 ChatBot: Hello! How can I help you?")

    elif "your name" in user_input:
        print("🤖 ChatBot: I am a simple rule-based chatbot.")

    elif "how are you" in user_input:
        print("🤖 ChatBot: I'm fine and ready to help you!")

    elif user_input in ["bye", "exit", "quit"]:
        print("🤖 ChatBot: Goodbye!")
        break

    else:
        print("🤖 ChatBot: Sorry, I don't understand that.")