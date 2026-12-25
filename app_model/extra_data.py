"""Load an extra CSV into the database and read it back."""

from pathlib import Path

import pandas as pd

from app_model.db import connect_database

DATA_FOLDER = Path(__file__).parent.parent / "DATA"


def get_table(name):
    """name is 'weather' or 'books'."""
    conn = connect_database()
    df = pd.read_csv(DATA_FOLDER / f"{name}.csv")
    df.to_sql(name, conn, if_exists="replace", index=False)
    result = pd.read_sql(f"SELECT * FROM {name}", conn)
    conn.close()
    return result