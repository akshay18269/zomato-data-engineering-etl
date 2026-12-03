
import pyodbc
import pandas as pd

server = r"AKSHAY\SQLEXPRESS"
database = "Zomato"

connection_string = (
    "DRIVER={ODBC Driver 18 for SQL Server};"
    f"SERVER={server};"
    f"DATABASE={database};"
    "Trusted_Connection=yes;"
    "TrustServerCertificate=yes;"
)

try:
    connection = pyodbc.connect(connection_string)
    print("SQL Server connected successfully!")

    query = "SELECT * FROM [Zomato_dataset]"
    df = pd.read_sql(query, connection)

    print(df.head())

    df.to_csv("zomato_raw.csv", index=False)
    print("Data extracted successfully!")

    connection.close()

except Exception as e:
    print("Connection error:", e)
 