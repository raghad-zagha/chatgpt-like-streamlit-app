import streamlit as st
from datetime import datetime

st.set_page_config(
    page_title="Local Chat App",
    page_icon="💬",
    layout="centered"
)

# Function to generate simple local responses
def get_mock_response(user_message):
    message = user_message.lower()

    if "hello" in message or "hi" in message:
        return "Hello! How can I help you today?"

    elif "how are you" in message:
        return "I'm just a local Python assistant, but I'm working well!"

    elif "streamlit" in message:
        return "Streamlit is a Python library used to build interactive web apps easily."

    elif "python" in message:
        return "Python is a popular programming language used for data science, web apps, automation, and more."

    elif "time" in message:
        current_time = datetime.now().strftime("%H:%M:%S")
        return f"The current local time is {current_time}."

    elif "name" in message:
        return "My name is Local Chat Assistant."

    elif "thank" in message:
        return "You're welcome!"

    elif "bye" in message:
        return "Goodbye! Have a great day."

    else:
        return "This is a simulated local response. No external LLM or API was used."


st.title("💬 ChatGPT-like App Using Streamlit")
st.write("This is a simple local chat application without using any external LLM or API.")

# Create messages list if it does not exist
if "messages" not in st.session_state:
    st.session_state.messages = []

# Show previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# User input
user_input = st.chat_input("Type your message here...")

if user_input:
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.write(user_input)

    assistant_response = get_mock_response(user_input)

    st.session_state.messages.append({
        "role": "assistant",
        "content": assistant_response
    })

    with st.chat_message("assistant"):
        st.write(assistant_response)

with st.sidebar:
    st.header("About This App")
    st.write("This app simulates a ChatGPT-style conversation.")
    st.write("It uses:")
    st.write("- Streamlit")
    st.write("- st.chat_message")
    st.write("- st.chat_input")
    st.write("- st.session_state")
    st.write("No external LLM or API is used.")

    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()