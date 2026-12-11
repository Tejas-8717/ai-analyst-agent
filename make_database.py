import re
import pandas as pd
import sqlite3
import os

df = pd.read_excel("data/Successful_Candidates_PowerBI_Ready.xlsx", sheet_name="SuccessfulCandidates")
print(df.shape)
print(df.columns.tolist())

conn = sqlite3.connect("election.db")
df.to_sql("successful_candidates", conn, if_exists="replace", index=False)
result = pd.read_sql("SELECT COUNT(*) AS total_seats FROM successful_candidates", conn)
print(result)
conn.close()