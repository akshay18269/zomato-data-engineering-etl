# Zomato SQL Analysis & Data Engineering ETL Pipeline

## Project Overview

This project combines SQL-based business analysis with a Python-based ETL pipeline using Zomato restaurant data.

The objective is to clean and process restaurant data, store it in Microsoft SQL Server, automate data loading, validate data quality, and extract useful business insights using SQL queries.

## Key Features

- SQL-based business analysis
- ETL pipeline development using Python
- Data extraction from SQL Server and CSV files
- Data cleaning and transformation using Pandas
- Incremental data loading
- SQL Server database integration
- Data quality validation
- Automated pipeline execution
- Execution logging

## Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python |
| Data Processing | Pandas |
| Database | Microsoft SQL Server |
| SQL Tools | SQL Server Management Studio (SSMS) |
| Database Connectivity | PyODBC, SQLAlchemy |
| Automation | Windows Task Scheduler |
| Monitoring | Python Logging |
| Version Control | Git, GitHub |

## ETL Pipeline Architecture

```mermaid
flowchart TD
    A["Restaurant Data in SQL Server"]
    B["Country-Code.csv"]
    C["New Restaurant CSV"]

    A --> D["Extract Restaurant Data"]
    B --> E["Extract Country Data"]
    C --> F["Incremental Loading"]

    D --> G["Transform and Clean Data"]
    G --> F
    E --> H["Transform Country Data"]
    H --> I[("Country_Code_Cleaned")]
    F --> J[("Zomato_Cleaned")]

    I --> K["Data Quality Validation"]
    J --> K
    K --> L["Execution Logs"]

    M["Windows Task Scheduler"] -.-> N["Execute main.py"]
    N -.-> D
    N -.-> E
    N -.-> F
    N -.-> K
```

## Data Engineering Workflow

### 1. Extract
- Extract restaurant records from SQL Server.
- Read country reference data from CSV.
- Read incoming restaurant records from a separate CSV file.

### 2. Transform
- Remove duplicate records.
- Remove completely empty rows.
- Clean column names.
- Prepare datasets for database loading.

### 3. Load
- Load cleaned restaurant data into `Zomato_Cleaned`.
- Load country reference data into `Country_Code_Cleaned`.
- Use incremental loading to insert only previously unseen RestaurantIDs.

### 4. Data Quality Validation

The pipeline checks:

- Total number of records.
- Missing restaurant names.
- Invalid restaurant ratings.
- Invalid price ranges.
- Duplicate RestaurantIDs.

### 5. Automation and Logging

- Windows Task Scheduler executes the pipeline daily at 2:00 AM.
- Python logging records pipeline execution details.
- Log files are stored in the `logs` folder.

## SQL Analysis

Business questions explored:

1. Total restaurants by country.
2. Average restaurant rating by city.
3. Online delivery availability percentage.
4. Restaurant cost distribution.
5. Cities with the highest restaurant count.
6. Top-rated restaurant in each city using `ROW_NUMBER()`.
7. Running total of restaurants by country.
8. Restaurants priced above their city's average.

### SQL Concepts Used

- SELECT, WHERE, GROUP BY, HAVING
- INNER JOIN
- Aggregate Functions
- Window Functions: ROW_NUMBER, RANK, DENSE_RANK
- Common Table Expressions (CTEs)
- Correlated Subqueries
- Subqueries

## Database Tables

| Table | Purpose |
|---|---|
| Zomato_Cleaned | Stores cleaned restaurant records |
| Country_Code_Cleaned | Stores country reference information |

The two tables are related through the `CountryCode` column.

## Project Structure

```text
zomato-sql-project/
│
├── data/
│   ├── Country-Code.csv
│   └── Zomato_Dataset.csv
│
├── data-engineering/
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   ├── validate.py
│   ├── extract_country.py
│   ├── transform_country.py
│   ├── load_country.py
│   ├── incremental_load.py
│   └── requirements.txt
│
├── incoming_data/
│   └── new_restaurants.csv
│
├── logs/
│
├── sql/
│
├── main.py
├── schema-diagram.md
└── README.md
```

## How to Run the Project

### Prerequisites

- Python installed
- Microsoft SQL Server
- SQL Server Management Studio
- ODBC Driver 18 for SQL Server

### Step 1: Clone the repository

```bash
git clone https://github.com/akshay18269/zomato-sql-project-main.git
```

### Step 2: Navigate to the project folder

```bash
cd zomato-sql-project-main
```

### Step 3: Install dependencies

```bash
pip install pandas pyodbc sqlalchemy
```

### Step 4: Configure SQL Server

Update the SQL Server connection details in the Python scripts according to your local SQL Server instance.

### Step 5: Execute the ETL pipeline

```bash
python main.py
```

### Step 6: Verify the results

Check the SQL Server tables and the `logs` folder to verify data loading, validation, and execution details.

## Incremental Loading Demonstration

A separate `incoming_data/new_restaurants.csv` file is used to simulate newly arriving restaurant records.

The incremental loading script checks incoming RestaurantIDs against the existing SQL Server table and inserts only records that are not already present.

This demonstrates how incremental loading avoids inserting duplicate records when the pipeline runs again.

**Note:** The incoming records are sample test data created for demonstration. This project does not currently connect to a live Zomato data feed.

## Learning Outcomes

- Understanding end-to-end ETL pipeline development.
- Working with Python and SQL Server together.
- Performing data cleaning and transformation.
- Implementing incremental data loading.
- Validating database records using SQL.
- Automating Python scripts with Windows Task Scheduler.
- Monitoring pipeline execution using logging.


## Project Screenshots

### 1. ETL Pipeline Execution
![ETL Execution](images/etl-execution.png)

### 2. SQL Server Database Tables
![SQL Server Tables](images/sql-server-tables.png)

### 3. Data Quality Validation
![Data Quality Report](images/data-quality-report.png)

### 4. ETL Architecture
![ETL Architecture](images/etl-architecture.png)