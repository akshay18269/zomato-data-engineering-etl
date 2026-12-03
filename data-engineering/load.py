
import pandas as pd
from sqlalchemy import create_engine
from urllib.parse import quote_plus

# SQL Server connection
server = r"AKSHAY\SQLEXPRESS"
database = "Zomato"

connection_string = (
    "DRIVER={ODBC Driver 18 for SQL Server};"
    f"SERVER={server};"
    f"DATABASE={database};"
    "Trusted_Connection=yes;"
    "TrustServerCertificate=yes;"
)

engine = create_engine(
    "mssql+pyodbc:///?odbc_connect="
    + quote_plus(connection_string)
)

# Read cleaned restaurant data
new_df = pd.read_csv("data-engineering/zomato_cleaned.csv")

# Get existing restaurant IDs
existing_df = pd.read_sql(
    "SELECT RestaurantID FROM Zomato_Cleaned",
    engine
)

# Keep only records with new IDs
new_records = new_df[
    ~new_df["RestaurantID"].isin(existing_df["RestaurantID"])
]

print("Records in cleaned CSV:", len(new_df))
print("New records to insert:", len(new_records))

# Insert only new records
if not new_records.empty:
    new_records.to_sql(
        "Zomato_Cleaned",
        engine,
        if_exists="append",
        index=False
    )
    print("New records inserted successfully!")
else:
    print("No new records found.")

print("Loading completed!")

