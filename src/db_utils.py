import sqlite3
import pandas as pd

def fetch_db_transactions():
    conn = sqlite3.connect("database/finance.db")
    df = pd.read_sql_query("SELECT * FROM transactions", conn)
    conn.close()
    return df
