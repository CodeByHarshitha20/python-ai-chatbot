import json
import os

FILE_NAME = "chat_history.json"

# Load previous conversations
if os.path.exists(FILE_NAME):
    try:
        with open(FILE_NAME, "r") as file:
            conversation_history = json.load(file)
    except (json.JSONDecodeError, OSError):
        conversation_history = []
else:
    conversation_history = []


def save_history():
    with open(FILE_NAME, "w") as file:
        json.dump(conversation_history, file, indent=4)


def get_reply(message):
    message = message.lower()

    if "hello" in message or "hi" in message:
        return "Hello! How can I help you?"

    elif "python" in message:
        return "Python is a beginner-friendly programming language."

    elif "function" in message:
        return "A function is a reusable block of code."

    elif "api" in message:
        return "An API allows two software applications to communicate."

    elif "bye" in message:
        return "Goodbye! Have a great day."

    else:
        return "I am still learning. Try asking about Python or APIs."


print("Welcome to My Python Chatbot!")
print("Type 'history' to see previous chats.")
print("Type 'bye' to exit.")

while True:
    user_message = input("\nYou: ")

    # Handle empty input
    if not user_message.strip():
        print("Bot: Please enter a message.")
        continue

    if user_message.lower() == "bye":
        print("Bot: Goodbye!")
        break

    elif user_message.lower() == "history":
        print("\nPrevious Conversations:")

        for item in conversation_history:
            print(item["role"], ":", item["content"])

        continue

    else:
        bot_reply = get_reply(user_message)
        print("Bot:", bot_reply)

        conversation_history.append({
            "role": "user",
            "content": user_message
        })

        conversation_history.append({
            "role": "assistant",
            "content": bot_reply
        })

        save_history()

print("\nConversation saved successfully!")
