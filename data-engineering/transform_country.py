import pandas as pd

# Read extracted country data
df = pd.read_csv("data-engineering/country_raw.csv")

print("Original country data shape:", df.shape)

# Remove duplicate records
df = df.drop_duplicates()

# Remove completely empty rows
df = df.dropna(how="all")

# Clean column names
df.columns = df.columns.str.strip()

# Save transformed data
df.to_csv(
    "data-engineering/country_cleaned.csv",
    index=False
)

print("Country data transformation completed!")
print("Cleaned country data shape:", df.shape)
print(df.head())