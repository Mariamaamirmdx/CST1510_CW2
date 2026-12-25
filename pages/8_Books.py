import streamlit as st

from app_model.extra_data import get_table
from app_model.session import require_login

require_login()
st.title("📚 Books Dashboard")

df = get_table("books")
genre = st.selectbox("Choose a genre", sorted(df["genre"].unique()))
rows = df[df["genre"] == genre]

c1, c2 = st.columns(2)
c1.metric("Books", len(rows))
c2.metric("Oldest year", int(rows["first_publish_year"].min()))

st.subheader("10 books with the most editions")
st.bar_chart(rows.nlargest(10, "edition_count").set_index("title")["edition_count"])
st.subheader("Average editions in each genre")
st.bar_chart(df.groupby("genre")["edition_count"].mean())