import pandas as pd

providers = pd.read_csv("Data SETS/providers_data.csv")
receivers = pd.read_csv("Data SETS/receivers_data.csv")
food = pd.read_csv("Data SETS/food_listings_data.csv")
claims = pd.read_csv("Data SETS/claims_data.csv")

print("Providers:", providers.duplicated().sum())
print("Receivers:", receivers.duplicated().sum())
print("Food:", food.duplicated().sum())
print("Claims:", claims.duplicated().sum())