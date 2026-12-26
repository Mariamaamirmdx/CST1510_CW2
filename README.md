# World Countries App

A Streamlit app to explore countries, weather and books, with login and an AI chatbot.

Online: https://mariamaamirmdx-cst1510-cw2-main-vmpcv7.streamlit.app

## Install
```
pip install -r requirements.txt
```

## Run
```
python fetch_data.py
python load_data.py
python fetch_extra.py
streamlit run main.py
```
Register first, then log in.

## AI chatbot (optional)
Copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and add your Groq key.
Never upload the real key.

## Structure
- `main.py`: register and log in
- `pages/`: the app pages
- `app_model/`: database, users, chatbot, wishlist, AI
- `DATA/`: CSV data files

## Tests
```
python -m pytest
```
13 tests: chatbot, wishlist and AI helper.
## AI use
I used AI to help  fix  my code, and to help me  structure my report."
