import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load Dataset
df = pd.read_csv("scraped_books.csv")

# Data Overview
print("\n===== DATASET OVERVIEW =====")
print(df.head())

print("\nDataset Shape:", df.shape)
print("\nDataset Information:")
print(df.info())

print("\nMissing Values:")
print(df.isnull().sum())

# Convert Price into Numeric
df["Price"] = pd.to_numeric(
    df["Price"].astype(str).str.replace(r"[^0-9.]", "", regex=True),
    errors="coerce"
)
# Statistical Analysis
print("\n===== STATISTICAL SUMMARY =====")
print(df.describe())

print("\nAverage Price:", df["Price"].mean())
print("Maximum Price:", df["Price"].max())
print("Minimum Price:", df["Price"].min())
print("Average Rating:", df["Rating"].mean())

# Rating Distribution
plt.figure(figsize=(8, 5))
sns.countplot(data=df, x="Rating")
plt.title("Book Rating Distribution")
plt.savefig("rating_distribution.png")
plt.show()

# Price Distribution
plt.figure(figsize=(8, 5))
sns.histplot(df["Price"], bins=20, kde=True)
plt.title("Book Price Distribution")
plt.savefig("price_distribution.png")
plt.show()

# Top 10 Expensive Books
top_books = df.nlargest(10, "Price")

plt.figure(figsize=(12, 6))
sns.barplot(data=top_books, x="Price", y="Title")
plt.title("Top 10 Expensive Books")
plt.tight_layout()
plt.savefig("top_10_books.png")
plt.show()

print("\nEDA ANALYSIS COMPLETED SUCCESSFULLY!")