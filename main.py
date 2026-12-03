
import subprocess
import sys
import logging
from datetime import datetime

# Create log file
log_file = f"logs/etl_{datetime.now():%Y-%m-%d}.log"

logging.basicConfig(
    filename=log_file,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    force=True
)

steps = [
    "data-engineering/extract.py",
    "data-engineering/transform.py",
    "data-engineering/incremental_load.py",
    "data-engineering/extract_country.py",
    "data-engineering/transform_country.py",
    "data-engineering/load_country.py",
    "data-engineering/validate.py"
]

logging.info("ETL PIPELINE STARTED")

try:
    for step in steps:
        print(f"\nRunning: {step}")
        logging.info("Starting: %s", step)

        subprocess.run(
            [sys.executable, step],
            check=True
        )

        logging.info("Completed successfully: %s", step)

    logging.info("ETL PIPELINE COMPLETED SUCCESSFULLY")
    print("\nETL PIPELINE COMPLETED SUCCESSFULLY!")

except subprocess.CalledProcessError as error:
    logging.exception("ETL PIPELINE FAILED at: %s", error.cmd)
    print("\nETL PIPELINE FAILED. Check the logs folder.")

