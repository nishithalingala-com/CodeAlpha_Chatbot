print("\n🤖 Smart Chatbot (type 'bye' to exit)\n")

while True:
    user = input("You: ").lower()

    if "hello" in user:
        print("Bot: Hey there! 😊")
    elif "how are you" in user:
        print("Bot: I'm doing great! What about you?")
    elif "your name" in user:
        print("Bot: I'm your Python chatbot 😄")
    elif "thanks" in user:
        print("Bot: You're welcome!")
    elif user == "bye":
        print("Bot: Bye! Have a great day 👋")
        break
    else:
        print("Bot: Hmm... I didn't get that 🤔")
