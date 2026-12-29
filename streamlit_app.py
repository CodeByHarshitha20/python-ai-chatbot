
import streamlit as st

st.set_page_config(
    page_title="My Python Chatbot",
    page_icon="🤖"
)

st.title("🤖 My Python Chatbot")
st.write("Welcome! Ask me about Python, functions, or APIs.")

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

    else:
        return "I am still learning. Try asking about Python or APIs."


if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

user_message = st.chat_input("Type your message...")

if user_message:
    st.session_state.messages.append({
        "role": "user",
        "content": user_message
    })

    with st.chat_message("user"):
        st.write(user_message)

    bot_reply = get_reply(user_message)

    st.session_state.messages.append({
        "role": "assistant",
        "content": bot_reply
    })

    with st.chat_message("assistant"):
        st.write(bot_reply)
