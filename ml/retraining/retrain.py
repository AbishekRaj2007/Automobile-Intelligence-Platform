import os

DATA_THRESHOLD = 0.05  # 5% new data

def should_retrain(old_size, new_size):
    return (new_size - old_size) / old_size >= DATA_THRESHOLD

print("Retraining policy defined")
