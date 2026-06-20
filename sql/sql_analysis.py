import sqlite3
import pandas as pd

conn = sqlite3.connect("database/food_wastage.db")

query = """
SELECT
    City,
    COUNT(*) AS Provider_Count
FROM providers
GROUP BY City
ORDER BY Provider_Count DESC
LIMIT 10;
"""

result = pd.read_sql_query(query, conn)

print(result)

conn.close()