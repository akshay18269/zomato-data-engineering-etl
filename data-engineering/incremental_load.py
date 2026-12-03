
import pandas as pd
import pyodbc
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

# Read incoming data
new_df = pd.read_csv("incoming_data/new_restaurants.csv")

print("Incoming records:", len(new_df))

# Connect to SQL Server
connection = pyodbc.connect(connection_string, timeout=15)
cursor = connection.cursor()

# Check only the incoming Restaurant IDs
if not new_df.empty:
    ids = new_df["RestaurantID"].tolist()
    placeholders = ",".join("?" for _ in ids)

    query = f"""
        SELECT RestaurantID
        FROM Zomato_Cleaned
        WHERE RestaurantID IN ({placeholders})
    """

    cursor.execute(query, ids)
    existing_ids = {row[0] for row in cursor.fetchall()}
else:
    existing_ids = set()

cursor.close()
connection.close()

# Keep only new records
new_records = new_df[
    ~new_df["RestaurantID"].isin(existing_ids)
]

print("New records:", len(new_records))

# Insert only new records
if not new_records.empty:
    engine = create_engine(
        "mssql+pyodbc:///?odbc_connect="
        + quote_plus(connection_string)
    )

    new_records.to_sql(
        "Zomato_Cleaned",
        engine,
        if_exists="append",
        index=False
    )

    engine.dispose()
    print("New records inserted successfully!")
else:
    print("No new records found.")

print("Incremental loading completed!")
