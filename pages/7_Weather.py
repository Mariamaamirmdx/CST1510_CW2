import streamlit as st

from app_model.extra_data import get_table
from app_model.session import require_login

require_login()
st.title("🌦️ Weather Dashboard")

df = get_table("weather")
city = st.selectbox("Choose a city", sorted(df["city"].unique()))
rows = df[df["city"] == city]

c1, c2 = st.columns(2)
c1.metric("Average max temperature (°C)", round(rows["max_temp"].mean(), 1))
c2.metric("Total rain (mm)", round(rows["rain_mm"].sum(), 1))

st.subheader(f"Temperature in {city}")
st.line_chart(rows.set_index("date")["max_temp"])
st.subheader("Total rain in each city (mm)")
st.bar_chart(df.groupby("city")["rain_mm"].sum())