
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load Dataset
df = pd.read_csv("scraped_books.csv")

# Clean Price
df["Price"] = pd.to_numeric(
    df["Price"].astype(str).str.replace(
        r"[^0-9.]", "", regex=True
    ),
    errors="coerce"
)

sns.set_theme(style="whitegrid")

# 1. Rating Distribution
plt.figure(figsize=(9, 5))
sns.countplot(data=df, x="Rating")
plt.title("Book Rating Distribution", fontsize=16)
plt.xlabel("Rating")
plt.ylabel("Number of Books")
plt.tight_layout()
plt.savefig("visual_rating.png", dpi=300)
plt.show()

# 2. Price Distribution
plt.figure(figsize=(9, 5))
sns.histplot(df["Price"], bins=25, kde=True)
plt.title("Book Price Distribution", fontsize=16)
plt.xlabel("Price (£)")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("visual_price.png", dpi=300)
plt.show()

# 3. Top 10 Expensive Books
top10 = df.nlargest(10, "Price")

plt.figure(figsize=(12, 6))
sns.barplot(data=top10, x="Price", y="Title")
plt.title("Top 10 Expensive Books", fontsize=16)
plt.tight_layout()
plt.savefig("visual_top10.png", dpi=300)
plt.show()

# 4. Rating vs Price
plt.figure(figsize=(9, 5))
sns.boxplot(data=df, x="Rating", y="Price")
plt.title("Book Price by Rating", fontsize=16)
plt.xlabel("Rating")
plt.ylabel("Price (£)")
plt.tight_layout()
plt.savefig("visual_rating_price.png", dpi=300)
plt.show()

# 5. Availability Analysis
plt.figure(figsize=(8, 5))
sns.countplot(data=df, x="Availability")
plt.title("Book Availability Analysis", fontsize=16)
plt.xticks(rotation=15)
plt.tight_layout()
plt.savefig("visual_availability.png", dpi=300)
plt.show()

print("DATA VISUALIZATION COMPLETED!")
print("Total Books:", len(df))
print("All 5 charts saved successfully!")
