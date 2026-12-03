import pandas as pd
from sqlalchemy import create_engine
from urllib.parse import quote_plus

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
    "mssql+pyodbc:///?odbc_connect=" +
    quote_plus(connection_string)
)

df = pd.read_csv("data-engineering/country_cleaned.csv")

df.to_sql(
    "Country_Code_Cleaned",
    engine,
    if_exists="replace",
    index=False
)

print("Country data loaded successfully!")
print("Rows loaded:", len(df))