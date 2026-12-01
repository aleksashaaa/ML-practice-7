
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "database" / "predictions.db"

connection = sqlite3.connect(DB_PATH)

# Check input data
input_df = connection.execute(
    "SELECT * FROM input_data LIMIT 5"
).fetchall()

print("INPUT DATA:")
for row in input_df:
    print(row)

# Check predictions
prediction_df = connection.execute("""
    SELECT * FROM predictions
    ORDER BY id DESC
    LIMIT 10
""").fetchall()

print("\nPREDICTIONS:")
for row in prediction_df:
    print(row)

# Count records
input_count = connection.execute(
    "SELECT COUNT(*) FROM input_data"
).fetchone()[0]

prediction_count = connection.execute(
    "SELECT COUNT(*) FROM predictions"
).fetchone()[0]

print("\nTotal input records:", input_count)
print("Total prediction records:", prediction_count)

connection.close()
