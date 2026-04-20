from logger import get_logger

logger = get_logger()
import time
import schedule
from extract import get_data
from transform import split_data
from load import load_data
from db import connect_db

def run_pipeline():
    logger.info("Pipeline started")

    products = get_data()
    if not products:
        print("No data fetched")
        return

    valid, invalid = split_data(products)

    conn = connect_db()
    load_data(conn, valid, invalid)
    conn.close()

    print(f"Inserted: {len(valid)}, Invalid: {len(invalid)}")

# Run every 1 minute (change later)
schedule.every(1).minutes.do(run_pipeline)

while True:
    schedule.run_pending()
    time.sleep(1)