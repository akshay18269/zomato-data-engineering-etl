
import pyodbc

server = r"AKSHAY\SQLEXPRESS"
database = "Zomato"

connection = pyodbc.connect(
    "DRIVER={ODBC Driver 18 for SQL Server};"
    f"SERVER={server};"
    f"DATABASE={database};"
    "Trusted_Connection=yes;"
    "TrustServerCertificate=yes;",
    timeout=10
)

query = """
WITH DuplicateCounts AS (
    SELECT SUM(Cnt - 1) AS DuplicateRows
    FROM (
        SELECT COUNT(*) AS Cnt
        FROM Zomato_Cleaned
        GROUP BY RestaurantID
        HAVING COUNT(*) > 1
    ) AS D
)
SELECT
    COUNT(*) AS TotalRows,
    SUM(CASE WHEN RestaurantName IS NULL THEN 1 ELSE 0 END)
        AS MissingNames,
    SUM(CASE WHEN Rating < 0 OR Rating > 5 THEN 1 ELSE 0 END)
        AS InvalidRatings,
    SUM(CASE WHEN Price_range NOT IN (1, 2, 3, 4) THEN 1 ELSE 0 END)
        AS InvalidPrices,
    (SELECT ISNULL(DuplicateRows, 0) FROM DuplicateCounts)
        AS DuplicateIDs
FROM Zomato_Cleaned;
"""

cursor = connection.cursor()
cursor.execute(query)

result = cursor.fetchone()

print("\n===== DATA QUALITY REPORT =====")
print("Total rows:", result[0])
print("Missing restaurant names:", result[1] or 0)
print("Invalid ratings:", result[2] or 0)
print("Invalid price ranges:", result[3] or 0)
print("Duplicate Restaurant IDs:", result[4] or 0)

cursor.close()
connection.close()

print("\nData quality validation completed!")
