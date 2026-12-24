import pandas as pd

from app_model.bot import CountryBot

df = pd.DataFrame({
    "country": ["Pakistan", "India", "Niger", "Nigeria"],
    "capital": ["Islamabad", "New Delhi", "Niamey", "Abuja"],
    "region": ["Asia", "Asia", "Africa", "Africa"],
    "subregion": ["Southern Asia", "Southern Asia", "Western Africa", "Western Africa"],
    "area": [800, 3000, 1200, 900],
    "border_count": [4, 6, 7, 3],
})
bot = CountryBot(df)


def test_capital():
    assert "Islamabad" in bot.answer("capital of Pakistan?")

def test_similar_names():
    assert "Abuja" in bot.answer("capital of Nigeria")

def test_neighbours():
    assert "6" in bot.answer("neighbours of India")

def test_compare():
    assert "**India** is bigger" in bot.answer("compare Pakistan and India")

def test_biggest_in_region():
    assert "Niger" in bot.answer("biggest in Africa")

def test_smallest():
    assert "Pakistan" in bot.answer("smallest country")

def test_how_many():
    assert "**2**" in bot.answer("how many countries in Asia")

def test_unknown_question():
    assert "Try" in bot.answer("hello")