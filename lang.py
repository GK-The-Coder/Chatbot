import streamlit as st
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os

from langchain_core.messages import HumanMessage, AIMessage

st.set_page_config(page_title="Groq Chatbot")
st.title("💬 Groq LLM Chatbot")

load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")


@st.cache_resource
def load_model():
    return ChatGroq(
        api_key=GROQ_API_KEY,
        model="openai/gpt-oss-20b",
        temperature=0.7
    )

model = load_model()

# Initialize memory
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display old messages
for msg in st.session_state.messages:
    if isinstance(msg, HumanMessage):
        with st.chat_message("user"):
            st.markdown(msg.content)
    else:
        with st.chat_message("assistant"):
            st.markdown(msg.content)

# Chat input
prompt = st.chat_input("Type your message...")

if prompt:

    # Store user message
    st.session_state.messages.append(HumanMessage(content=prompt))

    with st.chat_message("user"):
        st.markdown(prompt)

    # Send full history to model
    with st.chat_message("assistant"):
        response = model.invoke(st.session_state.messages)
        st.markdown(response.content)

    # Store AI response
    st.session_state.messages.append(AIMessage(content=response.content))


# Footer
st.markdown(
"""
<hr>
<div style='text-align: center; font-size: 14px;'>
© 2026 GK-The-Coder. All Rights Reserved.
</div>
""",
unsafe_allow_html=True
)
