import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset

providers = pd.read_csv("Data SETS/providers_data.csv")

# Count provider types

provider_counts = providers["Type"].value_counts()

print(provider_counts)

# Plot chart

plt.figure(figsize=(8,5))

sns.countplot(
    x="Type",
    data=providers
)

plt.title("Provider Type Distribution")
plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("charts/provider_type_distribution.png")

plt.show()
# ==========================
# Receiver Type Distribution
# ==========================

receivers = pd.read_csv("Data SETS/receivers_data.csv")

receiver_counts = receivers["Type"].value_counts()

print("\nReceiver Types")
print(receiver_counts)

plt.figure(figsize=(8,5))

sns.countplot(
    x="Type",
    data=receivers
)

plt.title("Receiver Type Distribution")
plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("charts/receiver_type_distribution.png")

plt.show()