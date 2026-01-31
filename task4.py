print("Chatbot started (type bye to exit)")

while True:
    msg = input("You: ").lower()

    if msg == "hello":
        print("Bot: Hi!")
    elif msg == "how are you":
        print("Bot: I'm fine, thanks")
    elif msg == "bye":
        print("Bot: Bye, take care")
        break
    else:
        print("Bot: I don't understand")
