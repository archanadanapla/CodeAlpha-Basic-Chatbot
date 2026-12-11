def get_bot_reply(user_input: str) -> str:
    cleaned = user_input.strip().lower()

    if cleaned in ("hello", "hi", "hey"):
        return "Hi!"
    elif cleaned in ("how are you", "how are you?", "how r u"):
        return "I'm fine, thanks!"
    elif cleaned in ("bye", "goodbye", "exit", "quit"):
        return "Goodbye!"
    else:
        return "I'm not sure how to respond to that. Try saying 'hello', 'how are you', or 'bye'."


def run_chatbot():
    print("=== Basic Chatbot ===")
    print("Type 'bye' to end the conversation.\n")

    while True:
        user_message = input("You: ")
        reply = get_bot_reply(user_message)
        print(f"Bot: {reply}\n")

        if user_message.strip().lower() in ("bye", "goodbye", "exit", "quit"):
            break


if __name__ == "__main__":
    run_chatbot()