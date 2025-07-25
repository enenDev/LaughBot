# ui.py

import streamlit as st
from laughbot import generate_response

st.set_page_config(page_title="Nitesh's LaughBot 🤖", layout="centered")
st.title("😂 Nitesh's LaughBot - Your Sarcastic Sidekick")

# Initialize session state for chat history
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Input from user
user_input = st.chat_input("Say something funny or get roasted...")

# Display chat messages
for message in st.session_state.chat_history:
    role, text = message.split(":", 1)
    with st.chat_message(role.strip().lower()):
        st.markdown(text.strip())

# Handle user input
if user_input:
    # Display user message
    with st.chat_message("user"):
        st.markdown(user_input)

    # Add user input to chat history
    st.session_state.chat_history.append(f"User: {user_input}")

    # Get bot response
    with st.chat_message("assistant"):
        with st.spinner("Laughing at your message..."):
            response = generate_response(st.session_state.chat_history)
            st.markdown(response)

    # Add bot response to chat history
    st.session_state.chat_history.append(f"LaughBot: {response}")
