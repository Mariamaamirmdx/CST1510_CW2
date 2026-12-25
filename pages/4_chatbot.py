"""
pages/4_chatbot.py - my data answers first, AI answers the rest.
"""

import os

import streamlit as st

from app_model.ai import ask_ai
from app_model.bot import CountryBot
from app_model.db import connect_database
from app_model.records import get_all_records
from app_model.session import require_login

st.set_page_config(page_title="Chatbot", page_icon="🌍", layout="wide")
require_login()


def find_api_key():
    key = os.environ.get("AI_API_KEY")
    if key:
        return key
    try:
        return st.secrets["AI_API_KEY"]
    except Exception:
        return None


conn = connect_database()
df = get_all_records(conn)
conn.close()
bot = CountryBot(df)
api_key = find_api_key()

st.title("✨ Globe Buddy 🌍")
st.caption("My data answers first. AI helps with the rest.")

if "chat" not in st.session_state:
    st.session_state["chat"] = []

for message in st.session_state["chat"]:
    st.chat_message(message["role"]).write(message["content"])

question = st.chat_input("Ask me something...")
if question:
    st.chat_message("user").write(question)
    reply = bot.answer(question)
    source = "📚 From my data"
    if reply.startswith("🤔") and api_key:
        with st.spinner("Thinking..."):
            reply = ask_ai(question, df, api_key, st.session_state["chat"])
        source = "✨ From AI"
    answer = f"{reply}\n\n*{source}*"
    st.chat_message("assistant").write(answer)
    st.session_state["chat"] += [
        {"role": "user", "content": question},
        {"role": "assistant", "content": answer},
    ]

if st.button("🧹 Clear chat"):
    st.session_state["chat"] = []
    st.rerun()