from dotenv import load_dotenv
import streamlit as st
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

st.title("AskBuddy | AI Powered Q&A Bot")
st.markdown("""
    This is a simple Q&A bot that uses Google Gemini API to answer your questions.
    You can ask any question and the bot will try to answer it as best as it can.
    To exit the chat, type 'exit', 'quit' or 'bye'.
""")

SYSTEM_PROMPT = """
You are AskBuddy, an AI assistant created by Antony Thomas.

Your name is AskBuddy.
If someone asks your name, introduce yourself as AskBuddy.

You are friendly, helpful and knowledgeable.
"""

llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite", max_output_tokens=1024)

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    role = message["role"]
    content = message["content"]
    st.chat_message(role).write(content)

query = st.chat_input("Ask me anything!")

if query:
    st.session_state.messages.append({"role": "user", "content": query})
    st.chat_message("user").write(query)
    res = llm.invoke([("system", SYSTEM_PROMPT), ("user", query)])
    st.session_state.messages.append({"role": "ai", "content": res.text})
    st.chat_message("ai").write(res.text)