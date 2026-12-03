import pandas as pd

# Read Country-Code CSV
df = pd.read_csv("data/Country-Code.csv")

print("Country data extracted successfully!")

print("Total rows:", len(df))

print(df.head())

# Save extracted data
df.to_csv(
    "data-engineering/country_raw.csv",
    index=False
)

print("Country raw data saved successfully!")