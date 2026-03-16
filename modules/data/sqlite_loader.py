import sqlite3
import pandas as pd

def load_actions(path):

    conn = sqlite3.connect(path)

    df = pd.read_sql(
        "SELECT * FROM M365Analytics",
        conn
    )

    df["DateSubmitted"] = pd.to_datetime(df["DateSubmitted"])

    return df