
import subprocess
import sys
from datetime import datetime

print("=" * 50)
print("E-COMMERCE DATA PIPELINE")
print("=" * 50)

start_time = datetime.now()

try:
    print("\nSTEP 1: Running ETL...")
    subprocess.run(
        [sys.executable, "src/etl.py"],
        check=True
    )

    print("\nSTEP 2: Checking data quality...")
    subprocess.run(
        [sys.executable, "tests/test_data_quality.py"],
        check=True
    )

    print("\nSTEP 3: Loading data to PostgreSQL...")
    subprocess.run(
        [sys.executable, "src/load_to_db.py"],
        check=True
    )

    end_time = datetime.now()

    print("\n" + "=" * 50)
    print("PIPELINE COMPLETED SUCCESSFULLY!")
    print(f"Start time: {start_time}")
    print(f"End time: {end_time}")
    print(f"Duration: {end_time - start_time}")
    print("=" * 50)

except subprocess.CalledProcessError as error:
    print("\nPIPELINE FAILED!")
    print(error)
    sys.exit(1)
