"""Get weather and books data and save them as CSV files."""

import pandas as pd
import requests

CITIES = {"Faisalabad": (31.42, 73.08), "Lahore": (31.55, 74.34),
          "Karachi": (24.86, 67.01), "Islamabad": (33.69, 73.05)}
GENRES = ["fantasy", "romance", "history", "science"]


def get_json(url, params):
    """Ask the API. Returns None if something goes wrong."""
    try:
        response = requests.get(url, params=params, timeout=30)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as error:
        print("Could not get the data:", error)
        return None


weather = []
for city, (lat, lon) in CITIES.items():
    data = get_json("https://api.open-meteo.com/v1/forecast",
                    {"latitude": lat, "longitude": lon, "past_days": 92,
                     "forecast_days": 1, "timezone": "auto",
                     "daily": "temperature_2m_max,precipitation_sum"})
    if data:
        df = pd.DataFrame(data["daily"])
        df["city"] = city
        weather.append(df)

books = []
for genre in GENRES:
    data = get_json("https://openlibrary.org/search.json",
                    {"q": f"subject:{genre}", "limit": 100,
                     "fields": "title,first_publish_year,edition_count"})
    if data:
        df = pd.DataFrame(data["docs"])
        df["genre"] = genre
        books.append(df)

if weather:
    table = pd.concat(weather).dropna()
    table = table.rename(columns={"time": "date", "temperature_2m_max": "max_temp",
                                  "precipitation_sum": "rain_mm"})
    table.to_csv("DATA/weather.csv", index=False)
    print("Weather rows:", len(table))

if books:
    table = pd.concat(books).dropna()
    table.to_csv("DATA/books.csv", index=False)
    print("Book rows:", len(table))