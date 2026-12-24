"""
pages/4_chatbot.py - chat page. The answers come from my CountryBot class.
"""

import streamlit as st

from app_model.bot import CountryBot
from app_model.db import connect_database
from app_model.records import get_all_records
from app_model.session import require_login

st.set_page_config(page_title="Chatbot", page_icon="🌍", layout="wide")
require_login()

conn = connect_database()
bot = CountryBot(get_all_records(conn))
conn.close()

st.title("✨ Globe Buddy 🌍")
st.caption("Ask me about the countries of the world 💬")

if "chat" not in st.session_state:
    st.session_state["chat"] = []

question = st.chat_input("Ask me something...")
c1, c2, c3 = st.columns(3)
if c1.button("⚖️ Pakistan vs India"):
    question = "compare Pakistan and India"
if c2.button("🏅 Top 5 in Asia"):
    question = "top 5 in Asia"
if c3.button("🎲 Surprise me"):
    question = "surprise me"

if question:
    st.session_state["chat"].append(("user", question))
    st.session_state["chat"].append(("assistant", bot.answer(question)))

for role, text in st.session_state["chat"]:
    st.chat_message(role).write(text)

if st.button("🧹 Clear chat"):
    st.session_state["chat"] = []
    st.rerun()