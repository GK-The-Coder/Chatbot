import streamlit as st
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os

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

if "messages" not in st.session_state:
    st.session_state.messages = []


for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])


prompt = st.chat_input("Type your message...")

if prompt:
    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        response = model.invoke(prompt)
        st.markdown(response.content)

    st.session_state.messages.append(
        {"role": "assistant", "content": response.content}
    )

    st.markdown(
    """
    <hr>
    <div style='text-align: center; font-size: 14px;'>
        © 2026 GK-The-Coder. All Rights Reserved.
    </div>
    """,
    unsafe_allow_html=True
)
