"""
bot.py - my chatbot class. It answers questions from the countries data.
"""

import pandas as pd


class CountryBot:
    def __init__(self, df):
        self.df = df

    def find_countries(self, q):
        """Country names written in the question (longest names first)."""
        found = []
        for name in sorted(self.df["country"], key=len, reverse=True):
            word = " " + name.lower() + " "
            if word in q:
                found.append(name)
                q = q.replace(word, " ")
        return found

    def filter_place(self, q):
        """Keep only one region or subregion if the question names it."""
        for column in ["subregion", "region"]:
            for place in self.df[column].dropna().unique():
                if " " + place.lower() + " " in q:
                    return self.df[self.df[column] == place]
        return self.df

    def get_row(self, name):
        return self.df[self.df["country"] == name].iloc[0]

    def answer(self, question):
        q = question.lower().replace("?", " ").replace(".", " ").replace(",", " ")
        q = " " + q + " "
        found = self.find_countries(q)

        if len(found) >= 2:
            first = self.get_row(found[0])
            second = self.get_row(found[1])
            bigger = first if first["area"] > second["area"] else second
            return (f"⚖️ {found[0]}: {first['area']:,.0f} km². "
                    f"{found[1]}: {second['area']:,.0f} km². "
                    f"**{bigger['country']}** is bigger.")

        if len(found) == 1:
            name = found[0]
            row = self.get_row(name)
            capital = "not listed" if pd.isna(row["capital"]) else row["capital"]
            if "capital" in q:
                return f"🏙️ The capital of {name} is **{capital}**."
            if "area" in q or "big" in q:
                return f"📏 {name} is **{row['area']:,.0f} km²**."
            if "neighbour" in q or "border" in q:
                return f"🤝 {name} has **{int(row['border_count'])}** neighbours."
            return (f"🌍 **{name}** is in {row['region']}. Capital: {capital}. "
                    f"Area: {row['area']:,.0f} km².")

        data = self.filter_place(q)
        if "surprise" in q or "random" in q:
            row = data.sample(1).iloc[0]
            return f"🎲 Discover **{row['country']}** in {row['region']}!"
        if "top" in q:
            top = data.sort_values("area", ascending=False).head(5)
            return "🏅 Top 5 by area: " + ", ".join(top["country"])
        if "average" in q:
            return f"📊 Average area: **{data['area'].mean():,.0f} km²**."
        if "most neighbours" in q or "most borders" in q:
            row = data.loc[data["border_count"].idxmax()]
            return f"🤝 **{row['country']}** has the most neighbours."
        if "biggest" in q or "largest" in q:
            return f"🏆 **{data.loc[data['area'].idxmax(), 'country']}** is the biggest."
        if "smallest" in q:
            return f"🐜 **{data.loc[data['area'].idxmin(), 'country']}** is the smallest."
        if "how many" in q:
            return f"🔢 I found **{len(data)}** countries."
        return ("🤔 Try: capital of Japan, compare Pakistan and India, "
                "top 5 in Asia, average area in Europe, or surprise me.")