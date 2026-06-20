import sqlite3
import pandas as pd

conn = sqlite3.connect("database/food_wastage.db")
print("\nQUERY 1 - Top Provider Cities")
print("="*60)

query1 = """
SELECT
    City,
    COUNT(*) AS Provider_Count
FROM providers
GROUP BY City
ORDER BY Provider_Count DESC
LIMIT 10;
"""

print(pd.read_sql_query(query1, conn))
print("\nQUERY 2 - Top Receiver Cities")
print("="*60)

query2 = """
SELECT
    City,
    COUNT(*) AS Receiver_Count
FROM receivers
GROUP BY City
ORDER BY Receiver_Count DESC
LIMIT 10;
"""

print(pd.read_sql_query(query2, conn))
print("\nQUERY 3 - Provider Type Contribution")
print("="*60)

query3 = """
SELECT
    Provider_Type,
    SUM(Quantity) AS Total_Quantity
FROM food_listings
GROUP BY Provider_Type
ORDER BY Total_Quantity DESC;
"""

print(pd.read_sql_query(query3, conn))
print("\nQUERY 3 - Provider Type Contribution")
print("="*60)

query3 = """
SELECT
    Provider_Type,
    SUM(Quantity) AS Total_Quantity
FROM food_listings
GROUP BY Provider_Type
ORDER BY Total_Quantity DESC;
"""

print(pd.read_sql_query(query3, conn))
print("\nQUERY 4 - Total Food Quantity")
print("="*60)

query4 = """
SELECT
    SUM(Quantity) AS Total_Food
FROM food_listings;
"""

print(pd.read_sql_query(query4, conn))
print("\nQUERY 5 - Most Common Food Type")
print("="*60)

query5 = """
SELECT
    Food_Type,
    COUNT(*) AS Count
FROM food_listings
GROUP BY Food_Type
ORDER BY Count DESC;
"""

print(pd.read_sql_query(query5, conn))
print("\nQUERY 6 - City with Highest Food Listings")
print("="*60)

query6 = """
SELECT
    Location,
    COUNT(*) AS Listings
FROM food_listings
GROUP BY Location
ORDER BY Listings DESC
LIMIT 10;
"""

print(pd.read_sql_query(query6, conn))
print("\nQUERY 7 - Claims Per Food Item")
print("="*60)

query7 = """
SELECT
    Food_ID,
    COUNT(*) AS Claim_Count
FROM claims
GROUP BY Food_ID
ORDER BY Claim_Count DESC
LIMIT 10;
"""

print(pd.read_sql_query(query7, conn))
print("\nQUERY 8 - Claim Status Distribution")
print("="*60)

query8 = """
SELECT
    Status,
    COUNT(*) AS Total
FROM claims
GROUP BY Status;
"""

print(pd.read_sql_query(query8, conn))
print("\nQUERY 9 - Claim Status Percentage")
print("="*60)

query9 = """
SELECT
    Status,
    ROUND(
        COUNT(*)*100.0/
        (SELECT COUNT(*) FROM claims),
        2
    ) AS Percentage
FROM claims
GROUP BY Status;
"""

print(pd.read_sql_query(query9, conn))
print("\nQUERY 10 - Top Receivers")
print("="*60)

query10 = """
SELECT
    Receiver_ID,
    COUNT(*) AS Claims
FROM claims
GROUP BY Receiver_ID
ORDER BY Claims DESC
LIMIT 10;
"""

print(pd.read_sql_query(query10, conn))
print("\nQUERY 11 - Top Providers")
print("="*60)

query11 = """
SELECT
    Provider_ID,
    SUM(Quantity) AS Total_Quantity
FROM food_listings
GROUP BY Provider_ID
ORDER BY Total_Quantity DESC
LIMIT 10;
"""

print(pd.read_sql_query(query11, conn))
print("\nQUERY 12 - Most Claimed Meal Type")
print("="*60)

query12 = """
SELECT
    Meal_Type,
    COUNT(*) AS Claims
FROM food_listings f
JOIN claims c
ON f.Food_ID = c.Food_ID
GROUP BY Meal_Type
ORDER BY Claims DESC;
"""

print(pd.read_sql_query(query12, conn))
print("\nQUERY 13 - Donation by Provider Type")
print("="*60)

query13 = """
SELECT
    Provider_Type,
    SUM(Quantity) AS Total_Donation
FROM food_listings
GROUP BY Provider_Type
ORDER BY Total_Donation DESC;
"""

print(pd.read_sql_query(query13, conn))
print("\nQUERY 14 - Demand by City")
print("="*60)

query14 = """
SELECT
    r.City,
    COUNT(*) AS Total_Claims
FROM claims c
JOIN receivers r
ON c.Receiver_ID = r.Receiver_ID
GROUP BY r.City
ORDER BY Total_Claims DESC
LIMIT 10;
"""

print(pd.read_sql_query(query14, conn))
print("\nQUERY 15 - Average Food Quantity")
print("="*60)

query15 = """
SELECT
    ROUND(AVG(Quantity),2)
    AS Average_Quantity
FROM food_listings;
"""

print(pd.read_sql_query(query15, conn))
conn.close()
