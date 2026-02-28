import streamlit as st
from chatbot import chat
from dotenv import load_dotenv
import openai

load_dotenv()
st.title("Chatbot with Memory")

if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "system", "content": "You are a helpful assistant."}]

for message in st.session_state.messages:
    if message["role"] == "system":
        continue
    with st.chat_message(message["role"]):
        st.write(message["content"])

if prompt := st.chat_input("Enter a message:"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    response = openai.chat.completions.create(model="gpt-4o-mini", messages=st.session_state.messages)
    st.session_state.messages.append({"role": "assistant", "content": response.choices[0].message.content})
    st.chat_message("assistant").write(response.choices[0].message.content)