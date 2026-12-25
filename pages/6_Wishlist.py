"""
pages/6_Wishlist.py - my travel wishlist with a map.
"""

import streamlit as st

from app_model.db import connect_database
from app_model.records import get_all_records
from app_model.session import require_login
from app_model.wishlist import Wishlist

st.set_page_config(page_title="Wishlist", layout="wide")
require_login()

st.title("🧳 My Travel Wishlist")
conn = connect_database()
df = get_all_records(conn)
wishlist = Wishlist(conn, st.session_state["username"])

country = st.selectbox("Where do you want to go?", sorted(df["country"]))
if st.button("➕ Add to my wishlist"):
    wishlist.add(country)

saved = wishlist.get_all()
if not saved:
    st.info("Your wishlist is empty. Add your first country.")
    st.stop()

visited = [name for name, done in saved if done == 1]
st.progress(len(visited) / len(saved), text=f"Visited {len(visited)} of {len(saved)}")

places = df[df["country"].isin([name for name, done in saved])].copy()
places["color"] = places["country"].apply(lambda n: "#22c55e" if n in visited else "#ef4444")
st.map(places, color="color")
st.caption("🟢 visited   🔴 still to visit")

choice = st.selectbox("Choose a saved country", [name for name, done in saved])
left, right = st.columns(2)
if left.button("✅ I visited it"):
    wishlist.mark_visited(choice)
    st.rerun()
if right.button("🗑️ Remove"):
    wishlist.remove(choice)
    st.rerun()