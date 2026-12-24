"""
pages/2_Dashboard.py - numbers, charts and a map about countries.
"""

import streamlit as st

from app_model.db import connect_database
from app_model.records import get_all_records
from app_model.session import require_login

st.set_page_config(page_title="Dashboard", layout="wide")
require_login()

st.title("🌍 World Countries Dashboard")
conn = connect_database()
df = get_all_records(conn)
conn.close()

# filter by region
regions = sorted(df["region"].dropna().unique())
chosen = st.sidebar.multiselect("Choose regions", regions, default=regions)
rows = df[df["region"].isin(chosen)]

if rows.empty:
    st.warning("Please choose at least one region.")
    st.stop()

# headline numbers
biggest_name = rows.loc[rows["area"].idxmax(), "country"]
most_borders = rows.loc[rows["border_count"].idxmax(), "country"]

c1, c2, c3 = st.columns(3)
c1.metric("Countries", len(rows))
c2.metric("Biggest country", biggest_name)
c3.metric("Most neighbours", most_borders)

chart_tab, region_tab, map_tab = st.tabs(["Top countries", "Regions", "Map"])

with chart_tab:
    number = st.slider("How many countries to show", 5, 20, 10)
    top = rows.sort_values("area", ascending=False).head(number)
    st.subheader("Biggest countries by area (km²)")
    st.bar_chart(top.set_index("country")["area"])

with region_tab:
    left, right = st.columns(2)
    left.subheader("Countries in each region")
    left.bar_chart(rows["region"].value_counts())
    right.subheader("Total area of each region")
    right.bar_chart(rows.groupby("region")["area"].sum())

with map_tab:
    st.subheader("Where the countries are")
    st.map(rows.dropna(subset=["latitude", "longitude"]))
    