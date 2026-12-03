
import pandas as pd

# Read extracted raw data
df = pd.read_csv("zomato_raw.csv")

print("Original data shape:", df.shape)

# Remove duplicate rows
df = df.drop_duplicates()

# Remove rows where all columns are empty
df = df.dropna(how="all")

# Remove extra spaces from column names
df.columns = df.columns.str.strip()

# Save cleaned data
df.to_csv("data-engineering/zomato_cleaned.csv", index=False)

print("Data transformation completed!")
print("Cleaned data shape:", df.shape)
print(df.head())
