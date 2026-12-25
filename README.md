# World Countries App
A Streamlit app to explore countries: login, data, dashboard, map and chatbot.

## Install
pip install -r requirements.txt

## Run
python fetch_data.py
python load_data.py
streamlit run main.py

## Structure
- main.py: register and log in
- pages/: Data, Dashboard, Manage, Chatbot, Explore
- app_model/: database, users, records, chatbot class
- DATA/: countries data

## Tests
python -m pytest

## AI use
I used Claude to help write code, including the dashboard, Explore page, chatbot and tests.
## More datasets
Weather (Open-Meteo) and books (Open Library). Run: python fetch_extra.py