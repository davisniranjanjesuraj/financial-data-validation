import sqlite3
import pandas as pd

conn = sqlite3.connect("finance.db")

df = pd.read_csv("../data/sample_transactions.csv")
df.to_sql("transactions", conn, if_exists="replace", index=False)

conn.close()
print("Database initialized successfully.")
