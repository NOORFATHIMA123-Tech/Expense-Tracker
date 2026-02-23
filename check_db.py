import sqlite3
import pandas as pd

con = sqlite3.connect("db/expenses.db")

df = pd.read_sql_query("""
SELECT t.tx_date, t.description, t.amount, c.name as category
FROM transactions t
LEFT JOIN categories c ON c.id = t.category_id
""", con)

con.close()

print(df)