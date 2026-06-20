import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load datasets

providers = pd.read_csv("Data SETS/providers_data.csv")
receivers = pd.read_csv("Data SETS/receivers_data.csv")
food = pd.read_csv("Data SETS/food_listings_data.csv")
claims = pd.read_csv("Data SETS/claims_data.csv")

sns.set_style("whitegrid")
plt.figure(figsize=(8,5))

sns.countplot(
    x="Food_Type",
    data=food
)

plt.title("Food Type Distribution")
plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("charts/food_type_distribution.png")

plt.show()
plt.figure(figsize=(8,5))

sns.countplot(
    x="Meal_Type",
    data=food
)

plt.title("Meal Type Distribution")
plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("charts/meal_type_distribution.png")

plt.show()
# =====================================
# City vs Food Listings
# =====================================

plt.figure(figsize=(12,6))

food["Location"].value_counts().head(10).plot(
    kind="bar"
)

plt.title("Top 10 Cities by Food Listings")
plt.xlabel("City")
plt.ylabel("Number of Listings")

plt.tight_layout()

plt.savefig("charts/city_vs_food_listings.png")

plt.show()


# =====================================
# Provider Type vs Quantity
# =====================================

provider_quantity = food.groupby(
    "Provider_Type"
)["Quantity"].sum()

plt.figure(figsize=(8,5))

provider_quantity.plot(
    kind="bar"
)

plt.title("Provider Type vs Quantity")
plt.ylabel("Total Quantity")

plt.tight_layout()

plt.savefig("charts/provider_type_vs_quantity.png")

plt.show()


# =====================================
# Food Type vs Quantity
# =====================================

food_quantity = food.groupby(
    "Food_Type"
)["Quantity"].sum()

plt.figure(figsize=(8,5))

food_quantity.plot(
    kind="bar"
)

plt.title("Food Type vs Quantity")
plt.ylabel("Total Quantity")

plt.tight_layout()

plt.savefig("charts/food_type_vs_quantity.png")

plt.show()


# =====================================
# Meal Type vs Quantity
# =====================================

meal_quantity = food.groupby(
    "Meal_Type"
)["Quantity"].sum()

plt.figure(figsize=(8,5))

meal_quantity.plot(
    kind="bar"
)

plt.title("Meal Type vs Quantity")
plt.ylabel("Total Quantity")

plt.tight_layout()

plt.savefig("charts/meal_type_vs_quantity.png")

plt.show()
# =====================================
# City + Provider Type + Quantity
# =====================================

city_provider = pd.pivot_table(
    food,
    values="Quantity",
    index="Location",
    columns="Provider_Type",
    aggfunc="sum"
)

plt.figure(figsize=(12,8))

sns.heatmap(
    city_provider,
    annot=True,
    fmt=".0f",
    cmap="YlGnBu"
)

plt.title("City vs Provider Type vs Quantity")

plt.tight_layout()

plt.savefig("charts/city_provider_quantity_heatmap.png")

plt.show()
# =====================================
# Food Type + Meal Type + Quantity
# =====================================

food_meal = pd.pivot_table(
    food,
    values="Quantity",
    index="Food_Type",
    columns="Meal_Type",
    aggfunc="sum"
)

plt.figure(figsize=(10,6))

sns.heatmap(
    food_meal,
    annot=True,
    fmt=".0f",
    cmap="coolwarm"
)

plt.title("Food Type vs Meal Type vs Quantity")

plt.tight_layout()

plt.savefig("charts/food_meal_quantity_heatmap.png")

plt.show()
# =====================================
# Claim Status Distribution
# =====================================

plt.figure(figsize=(6,6))

claims["Status"].value_counts().plot(
    kind="pie",
    autopct="%1.1f%%"
)

plt.title("Claim Status Distribution")

plt.ylabel("")

plt.tight_layout()

plt.savefig("charts/claim_status_distribution.png")

plt.show()
# =====================================
# Top Receivers
# =====================================

top_receivers = claims.groupby(
    "Receiver_ID"
).size().sort_values(
    ascending=False
).head(10)

plt.figure(figsize=(10,5))

top_receivers.plot(kind="bar")

plt.title("Top 10 Receivers")
plt.ylabel("Claims")

plt.tight_layout()

plt.savefig("charts/top_receivers.png")

plt.show()
# =====================================
# Top Providers
# =====================================

top_providers = food.groupby(
    "Provider_ID"
)["Quantity"].sum().sort_values(
    ascending=False
).head(10)

plt.figure(figsize=(10,5))

top_providers.plot(kind="bar")

plt.title("Top 10 Providers")
plt.ylabel("Quantity")

plt.tight_layout()

plt.savefig("charts/top_providers.png")

plt.show()