print("================================")
print("       SIMPLE AI CHATBOT")
print("================================")
print("Bot: Hello! I am your chatbot.")
print("Bot: Type 'bye' to exit.")

while True:
    user = input("\nYou: ").lower().strip()

    if user in ["hello", "hi", "hey"]:
        print("Bot: Hello! How can I help you?")

    elif "how are you" in user:
        print("Bot: I am doing great! How about you?")

    elif "your name" in user:
        print("Bot: My name is SimpleBot.")

    elif "who created you" in user:
        print("Bot: I was created using Python.")

    elif "help" in user:
        print("Bot: Sure! Ask me anything about greetings, my name or Python.")

    elif "python" in user:
        print("Bot: Python is a popular programming language.")

    elif "thank" in user:
        print("Bot: You're welcome!")

    elif "bye" in user:
        print("Bot: Goodbye! Have a great day!")
        break

    else:
        print("Bot: Sorry, I don't understand that.")
