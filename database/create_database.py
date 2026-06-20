import pandas as pd
import sqlite3

# Load datasets

providers = pd.read_csv("Data SETS/providers_data.csv")
receivers = pd.read_csv("Data SETS/receivers_data.csv")
food = pd.read_csv("Data SETS/food_listings_data.csv")
claims = pd.read_csv("Data SETS/claims_data.csv")

# Create database

conn = sqlite3.connect("database/food_wastage.db")

# Store tables

providers.to_sql(
    "providers",
    conn,
    if_exists="replace",
    index=False
)

receivers.to_sql(
    "receivers",
    conn,
    if_exists="replace",
    index=False
)

food.to_sql(
    "food_listings",
    conn,
    if_exists="replace",
    index=False
)

claims.to_sql(
    "claims",
    conn,
    if_exists="replace",
    index=False
)

conn.close()

print("Database Created Successfully")