# Zomato Data Engineering Project

## 1. Project Overview

This project implements an ETL pipeline using Python, Pandas, and Microsoft SQL Server to extract, clean, load, and validate Zomato restaurant data.

The pipeline also supports incremental loading, automated execution, and logging.

## 2. ETL Pipeline Architecture

```mermaid
flowchart TD
    A["Restaurant Data in SQL Server"]
    B["Country-Code.csv"]
    C["new_restaurants.csv"]

    A --> D["Extract Restaurant Data"]
    B --> E["Extract Country Data"]
    C --> G["Incremental Loading"]

    D --> F["Transform Restaurant Data"]
    F --> G

    E --> H["Transform Country Data"]
    H --> I["Load Country Data"]

    G --> J[("Zomato_Cleaned")]
    I --> K[("Country_Code_Cleaned")]

    J --> L["Data Quality Validation"]
    K --> L

    L --> M["ETL Logs"]

    N["Windows Task Scheduler"]
    N -.-> O["Runs main.py Daily"]
    O -.-> D
    O -.-> E
    O -.-> G
    O -.-> I
    O -.-> L
```

## 3. ETL Process

### Extract
- Extract restaurant data from SQL Server.
- Read country information from Country-Code.csv.
- Read newly arriving restaurant records from incoming_data/new_restaurants.csv.

### Transform
- Remove duplicate records.
- Remove completely empty rows.
- Clean column names.
- Prepare cleaned datasets for loading.

### Load
- Load cleaned restaurant records into Zomato_Cleaned.
- Use incremental loading to insert only new RestaurantIDs.
- Load country reference data into Country_Code_Cleaned.

### Validate
- Check total record count.
- Check missing restaurant names.
- Check invalid ratings.
- Check invalid price ranges.
- Check duplicate RestaurantIDs.

## 4. Database Schema

### Country_Code_Cleaned

| Column | Description |
|---|---|
| Country Code | Primary key |
| Country | Country name |

### Zomato_Cleaned

| Column | Description |
|---|---|
| RestaurantID | Primary key |
| RestaurantName | Restaurant name |
| CountryCode | Foreign key |
| City | Restaurant city |
| Address | Restaurant address |
| Locality | Restaurant locality |
| LocalityVerbose | Detailed locality |
| Cuisines | Cuisine types |
| Currency | Currency |
| Has_Table_booking | Table booking availability |
| Has_Online_delivery | Online delivery availability |
| Is_delivering_now | Current delivery availability |
| Switch_to_order_menu | Menu switching option |
| Price_range | Price category |
| Votes | Number of votes |
| Average_Cost_for_two | Average cost for two |
| Rating | Restaurant rating |

## 5. Table Relationship

```text
Country_Code_Cleaned
        |
        | Country Code (PK)
        |
        | 1
        |
        | Many
        |
Zomato_Cleaned
        |
        └── CountryCode (FK)
```

## 6. Automation and Monitoring

- Windows Task Scheduler runs main.py daily at 2:00 AM.
- Python logging records pipeline execution details.
- Log files are stored in the logs folder.
- Failed pipeline steps are recorded in the log.

## 7. Technologies Used

- Python
- Pandas
- SQL Server
- SQL
- PyODBC
- SQLAlchemy
- Windows Task Scheduler
- Python Logging
- Git and GitHub
