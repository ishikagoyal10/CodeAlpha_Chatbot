def chatbot():
    print("Chatbot: Hello! Type 'bye' to exit.")

    while True:
        user = input("You: ").strip().lower()

        if user == "hello":
            print("Chatbot: Hi!")
        elif user == "hi":
            print("Chatbot: Hello!")
        elif user == "how are you":
            print("Chatbot: I'm fine, thanks!")
        elif user == "bye":
            print("Chatbot: Goodbye!")
            break
        else:
            print("Chatbot: Sorry, I didn't understand that.")

if __name__ == "__main__":
    chatbot()