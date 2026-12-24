"""
fetch_data.py - Week 8: get data from an API and save it as DATA/raw.csv.

Run it:  python fetch_data.py
"""

from pathlib import Path

import pandas as pd
import requests

# ---- Settings: the only part i change for my own data -----------------

URL = "https://raw.githubusercontent.com/mledoze/countries/master/countries.json"
PARAMS = {}
RECORDS_KEY = None      # the reply is already a list of countries

RENAME = {              # ugly column name -> short column name
    "name_common": "country",
    "cca3": "code",
}
KEEP = ["code", "country", "capital", "region", "subregion",
        "area", "latitude", "longitude", "border_count"]
MUST_HAVE = ["country", "area"]   # drop any row that is empty in these columns

RAW_FILE = Path(__file__).parent / "DATA" / "raw.csv"

# ---- The functions --------------------------------------------------------


def get_data(url, params):
    """Ask the API for data. Returns the JSON reply, or None if something went wrong."""
    try:
        response = requests.get(url, params=params, timeout=30)
        response.raise_for_status()          # turns 404, 500 ... into an error
        return response.json()
    except requests.RequestException as error:
        print("Could not get the data:", error)
        return None


def make_table(data, records_key):
    """Turn the JSON reply into a pandas table."""
    records = data[records_key] if records_key else data
    return pd.json_normalize(records, sep="_")   # nested names become name_common


def tidy_data(df):
    """Rename, keep and clean the columns."""
    df = df.rename(columns=RENAME)
    # Extra cleaning for countries: some values come as lists, so take the first item
    df["capital"] = df["capital"].str[0]
    df["latitude"] = df["latlng"].str[0]
    df["longitude"] = df["latlng"].str[1]
    # my own column: how many countries share a border with this one
    df["border_count"] = df["borders"].str.len()
    df = df[df["area"] > 0]
    df = df[KEEP]
    df = df.dropna(subset=MUST_HAVE)
    return df


def save_data(df, path):
    """Save the table as a CSV file."""
    path.parent.mkdir(exist_ok=True)
    df.to_csv(path, index=False)
    print(f"Saved {len(df)} rows to {path}")


if __name__ == "__main__":
    data = get_data(URL, PARAMS)
    if data is not None:
        table = make_table(data, RECORDS_KEY)
        table = tidy_data(table)
        print(table.head())
        save_data(table, RAW_FILE)