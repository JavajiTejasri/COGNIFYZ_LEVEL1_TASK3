import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("dataset.csv")

# Count restaurants by price range
price_counts = df['Price range'].value_counts().sort_index()

print("Restaurants by Price Range:")
print(price_counts)

# Calculate percentage
percentage = (price_counts / price_counts.sum()) * 100

print("\nPercentage Distribution:")
print(percentage)

# Plot graph
price_counts.plot(kind='bar')

plt.title("Restaurant Distribution by Price Range")
plt.xlabel("Price Range")
plt.ylabel("Number of Restaurants")

plt.tight_layout()

# Save graph
plt.savefig("price_range_distribution.png")

plt.show()