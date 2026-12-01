# Practical Task 7: Batch Prediction Pipeline

## Project Description
This project implements an automated Batch Prediction Pipeline using the German Credit Dataset and Logistic Regression.

The system reads customer data from an SQLite database, loads a trained ML model, generates predictions, and stores the results back into the database.

## Technologies
- Python
- Pandas
- Scikit-learn
- SQLite
- Joblib
- APScheduler

## Project Structure
```text
ML-practice-7/
├── data/
├── database/
├── models/
├── train.py
├── create_db.py
├── batch_predict.py
├── scheduler.py
├── check.py
└── requirements.txt
```

## How to Run

Install dependencies:
```bash
pip install -r requirements.txt
```

Train the model:
```bash
python train.py
```

Create the database:
```bash
python create_db.py
```

Run batch prediction:
```bash
python batch_predict.py
```

Start automatic scheduling:
```bash
python scheduler.py
```

## Database Tables

- `input_data` – stores customer features.
- `predictions` – stores predictions and timestamps.

## Prediction Classes
- `0` – Good Credit
- `1` – Bad Credit

## Scheduling
The pipeline runs automatically every 5 minutes using APScheduler.

## Conclusion
This project demonstrates an automated machine learning pipeline with database integration and scheduled batch predictions.
