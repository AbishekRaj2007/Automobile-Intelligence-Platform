import pandas as pd
import numpy as np
from pathlib import Path

print("🚀 Starting data generation")

BASE_DIR = Path(__file__).resolve().parent
FILE_PATH = BASE_DIR / "tests.csv"

np.random.seed(42)
rows = 300

df = pd.DataFrame({
    "vehicle_id": np.random.choice(["Model-A", "Model-B", "Model-C"], rows),
    "rpm": np.random.randint(800, 6000, rows),
    "battery_health": np.random.uniform(65, 100, rows),
    "temperature": np.random.uniform(20, 50, rows),
    "emissions": np.random.uniform(90, 200, rows),
})

df.to_csv(FILE_PATH, index=False)

print(f"✅ Data written to {FILE_PATH}")
print(df.head())
