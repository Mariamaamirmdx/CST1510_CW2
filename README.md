# World Countries App

A Streamlit web application for exploring, visualising and managing data about 249 countries, with weather and books dashboards. It is for students and travellers who want to filter data, update records in a SQLite database and ask a chatbot questions.

**Online:** https://mariamaamirmdx-cst1510-cw2-main-vmpcv7.streamlit.app

**Data:** countries from https://github.com/mledoze/countries (fetched by `fetch_data.py`), weather from Open-Meteo and books from Open Library (fetched by `fetch_extra.py`).

## Run it

```
python -m pip install -r requirements.txt
python fetch_data.py        # get the countries data
python fetch_extra.py       # get the weather and books data
python load_data.py         # put the countries in the database
streamlit run main.py       # start the app
```

Register first, then log in.

To use AI in the chatbot, copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and put your key in it (never upload that file).

## What is in it

| File | Job |
|---|---|
| `fetch_data.py`, `fetch_extra.py` | get the data |
| `load_data.py` | copies the countries into the database |
| `main.py`, `pages/` | the Streamlit app |
| `app_model/` | database, users, data, login, wishlist, chatbot, AI |
| `test_*.py` | 13 tests |

## Test it

```
python -m pytest
```

## AI use
i used ai to teach me and fix some of my errors and fix spelling error also to structure my report
