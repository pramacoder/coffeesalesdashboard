import pandas as pd
import sqlite3
import os

csv_file = 'Coffe_sales.csv'
db_file = 'coffee_sales.db'

print(f"Reading {csv_file}...")
df = pd.read_csv(csv_file)

print(f"Connecting to {db_file}...")
conn = sqlite3.connect(db_file)

print("Importing data to 'transactions' table...")
df.to_sql('transactions', conn, if_exists='replace', index=False)

conn.close()
print("Data has been successfully imported to SQLite database!")
