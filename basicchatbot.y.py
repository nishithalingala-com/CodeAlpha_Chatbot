while True:
    user = input("You: ").lower()

    if any(word in user for word in ["hello", "hi", "hey"]):
        print("Bot: Hey there! 😊")

    elif "how are you" in user:
        print("Bot: I'm doing great! What about you?")

    elif "your name" in user:
        print("Bot: I'm your Python chatbot 😄")

    elif "thanks" in user:
        print("Bot: You're welcome!")

    elif "bye" in user:
        print("Bot: Goodbye! 👋")
        break

    else:
        print("Bot: Sorry, I didn't understand that.")