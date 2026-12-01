from apscheduler.schedulers.blocking import BlockingScheduler
from batch_predict import run_batch_prediction

scheduler = BlockingScheduler()

scheduler.add_job(
    run_batch_prediction,
    trigger="interval",
    minutes=5,
    id="batch_prediction_job",
    max_instances=1,
    coalesce=True
)

print("Batch Prediction Scheduler started!")
print("Predictions will run every 5 minutes.")

try:
    scheduler.start()

except (KeyboardInterrupt, SystemExit):
    print("Scheduler stopped.")
