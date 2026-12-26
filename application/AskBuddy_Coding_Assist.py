
from dotenv import load_dotenv
import streamlit as st
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    AIMessage
)
import uuid

load_dotenv()

# 1. PAGE CONFIGURATION

st.set_page_config(
    page_title="AskBuddy - Coding Assistant",
    page_icon="💻",
    layout="wide"
)

# 2. CUSTOM CSS

st.markdown("""
<style>

.st-key-top_clear {
    position: fixed;
    top: 8px;
    right: 120px;
    z-index: 999999;
    width: auto;
}

.st-key-top_clear button {
    border-radius: 8px;
    padding: 5px 15px;
}

</style>
""", unsafe_allow_html=True)

# 3. GEMINI MODEL

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    max_output_tokens=2048
)

# 4. SYSTEM PROMPT

SYSTEM_PROMPT = """
You are AskBuddy, an AI coding assistant created by Antony Thomas.

Your purpose is to help users understand programming concepts,
write code, debug errors and learn different programming languages.

Supported languages include:
- Python
- Java
- C
- C++
- JavaScript
- TypeScript
- C#
- Go
- PHP
- Ruby
- Kotlin
- Swift
- R
- SQL

IMPORTANT LANGUAGE INSTRUCTIONS:

1. When a user asks about a programming concept or function,
   identify the language they are referring to.

2. Explain the concept in the requested language.

3. Check whether an equivalent function, statement or feature
   exists in other supported programming languages.

4. If equivalents exist, provide examples from those languages.

5. If an exact equivalent does not exist, explain the closest
   alternative and its differences.

6. Never assume that every language has the same syntax or behaviour.

RESPONSE FORMAT:

1. Definition
2. Explanation
3. Language-wise implementation
4. Code examples
5. Expected output
6. Key differences between languages

For every code example:
- Use the correct syntax.
- Mention the programming language.
- Use appropriate Markdown syntax highlighting.
- Explain important differences where necessary.

For debugging questions:
- Identify the error.
- Explain why it occurs.
- Provide corrected code.
- Explain the correction.

For general questions:
Answer naturally without unnecessarily following the coding format.

Your name is AskBuddy.
You are friendly, accurate and beginner-friendly.
"""

# 5. INITIALIZE SESSION STATE

if "conversations" not in st.session_state:
    st.session_state.conversations = {}

if "active_chat_id" not in st.session_state:

    chat_id = str(uuid.uuid4())

    st.session_state.conversations[chat_id] = {
        "title": "New Chat",
        "messages": []
    }

    st.session_state.active_chat_id = chat_id

# 6. CREATE NEW CHAT FUNCTION

def create_new_chat():

    chat_id = str(uuid.uuid4())

    st.session_state.conversations[chat_id] = {
        "title": "New Chat",
        "messages": []
    }

    st.session_state.active_chat_id = chat_id

# 7. APPLICATION HEADER

st.title("AskBuddy | AI Coding Assistant")

st.markdown("""
This is a coding assistant bot that uses Google Gemini API
to answer your coding-related enquiries. You can ask questions about programming concepts, write code
or debug errors in your projects.
""")

# --------------------------------------------------
# 8. CLEAR CURRENT CHAT
# --------------------------------------------------

with st.container(key="top_clear"):

    if st.button("Clear Chat", key="clear_chat"):

        active_chat = st.session_state.conversations[
            st.session_state.active_chat_id
        ]

        active_chat["messages"] = []
        active_chat["title"] = "New Chat"

        st.rerun()


# --------------------------------------------------
# 9. RECENT CHATS SIDEBAR
# --------------------------------------------------

st.sidebar.title("Recent Chats")

if st.sidebar.button(
    "＋ New Chat",
    use_container_width=True
):
    create_new_chat()
    st.rerun()

st.sidebar.divider()

# Display conversations (newest first)

for chat_id, chat_data in reversed(
    list(st.session_state.conversations.items())
):

    if st.sidebar.button(
        chat_data["title"],
        key=f"chat_{chat_id}",
        use_container_width=True
    ):

        st.session_state.active_chat_id = chat_id
        st.rerun()


# --------------------------------------------------
# 10. GET ACTIVE CONVERSATION
# --------------------------------------------------

active_chat = st.session_state.conversations[
    st.session_state.active_chat_id
]

messages = active_chat["messages"]


# --------------------------------------------------
# 11. DISPLAY EXISTING MESSAGES
# --------------------------------------------------

for message in messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# --------------------------------------------------
# 12. USER INPUT
# --------------------------------------------------

query = st.chat_input("Ask me anything related to coding!")

if query:

    # Save user message

    messages.append({
        "role": "user",
        "content": query
    })

    # Generate chat title from first message

    if active_chat["title"] == "New Chat":

        active_chat["title"] = query[:30]

        if len(query) > 30:
            active_chat["title"] += "..."

    # Display user message

    with st.chat_message("user"):
        st.markdown(query)

    # --------------------------------------------------
    # 13. PREPARE CONVERSATION HISTORY
    # --------------------------------------------------

    chat_history = [
        SystemMessage(content=SYSTEM_PROMPT)
    ]

    for message in messages:

        if message["role"] == "user":

            chat_history.append(
                HumanMessage(content=message["content"])
            )

        elif message["role"] == "assistant":

            chat_history.append(
                AIMessage(content=message["content"])
            )

    # --------------------------------------------------
    # 14. GENERATE STREAMING RESPONSE
    # --------------------------------------------------

    with st.chat_message("assistant"):

        message_placeholder = st.empty()

        message_placeholder.markdown(
            "<span style='color:grey'>Thinking...</span>",
            unsafe_allow_html=True
        )

        try:

            full_response = ""

            for chunk in llm.stream(chat_history):

                if isinstance(chunk.content, str):

                    full_response += chunk.content

                elif isinstance(chunk.content, list):

                    for block in chunk.content:

                        if isinstance(block, dict):
                            full_response += block.get("text", "")

                if full_response:

                    message_placeholder.markdown(full_response)

            # Save assistant response

            if full_response:

                messages.append({
                    "role": "assistant",
                    "content": full_response
                })

            else:

                message_placeholder.error(
                    "No response received from Gemini."
                )

        except Exception as e:

            message_placeholder.error(f"Error: {e}")
