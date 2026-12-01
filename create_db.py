
import sqlite3
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "german.data"
DB_PATH = BASE_DIR / "database" / "predictions.db"

DB_PATH.parent.mkdir(exist_ok=True)

column_names = [
    "checking_account", "duration_months", "credit_history", "purpose",
    "credit_amount", "savings_account", "employment_since",
    "installment_rate", "personal_status_sex", "other_debtors",
    "residence_since", "property", "age", "other_installment_plans",
    "housing", "existing_credits", "job", "maintenance_for",
    "telephone", "foreign_worker", "target"
]

df = pd.read_csv(DATA_PATH, sep=r"\s+", header=None, names=column_names)

X = df.drop(columns=["target"])

connection = sqlite3.connect(DB_PATH)

# Create input_data table
X.insert(0, "id", range(1, len(X) + 1))

X.to_sql("input_data",
    connection,
    if_exists="replace",
    index=False
)

# Create predictions table
connection.execute("""
    CREATE TABLE IF NOT EXISTS predictions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        input_id INTEGER NOT NULL,
        prediction INTEGER NOT NULL,
        prediction_timestamp TEXT NOT NULL,
        FOREIGN KEY (input_id) REFERENCES input_data(id)
    )
""")

connection.commit()
connection.close()

print("Database created successfully!")
print(f"Inserted {len(X)} records into input_data.")
