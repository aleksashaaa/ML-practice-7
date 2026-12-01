import sqlite3
import joblib
import pandas as pd
from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "database" / "predictions.db"
MODEL_PATH = BASE_DIR / "models" / "model.joblib"


def run_batch_prediction():
    connection = sqlite3.connect(DB_PATH)
    try:
        df = pd.read_sql_query("SELECT * FROM input_data", connection)
        if df.empty:
            print("No input data found.")
            return
        input_ids = df["id"]
        X = df.drop(columns=["id"])

        model = joblib.load(MODEL_PATH)

        predictions = model.predict(X)

        timestamp = datetime.now().isoformat(timespec="seconds")

        results = pd.DataFrame({
            "input_id": input_ids,
            "prediction": predictions,
            "prediction_timestamp": timestamp
        })

        results.to_sql("predictions", connection,
            if_exists="append", index=False)
    except Exception as error:
        print(f"Error: {error}")
        raise
    finally:
        connection.close()


if __name__ == "__main__":
    run_batch_prediction()
