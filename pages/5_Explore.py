"""
pages/5_Explore.py - choose a country, see it on a map and compare it.
"""

import pandas as pd
import streamlit as st

from app_model.db import connect_database
from app_model.records import get_all_records
from app_model.session import require_login

st.set_page_config(page_title="Explore", layout="wide")
require_login()

st.title("🧭 Explore a Country")
conn = connect_database()
df = get_all_records(conn)
conn.close()

names = sorted(df["country"])
country = st.selectbox("Choose a country", names)
row = df[df["country"] == country].iloc[0]

capital = row["capital"]
if pd.isna(capital):
    capital = "No capital"

c1, c2, c3 = st.columns(3)
c1.metric("Capital", capital)
c2.metric("Area (km²)", f"{row['area']:,.0f}")
c3.metric("Neighbours", int(row["border_count"]))

st.subheader(f"{country} on the map")
st.map(df[df["country"] == country], zoom=3)

st.subheader("Compare with another country")
other = st.selectbox("Second country", names, index=1)
both = df[df["country"].isin([country, other])]
st.bar_chart(both.set_index("country")["area"])
st.dataframe(both[["country", "capital", "region", "area", "border_count"]], hide_index=True)