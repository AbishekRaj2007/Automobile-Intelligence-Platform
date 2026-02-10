import pandas as pd
from sklearn.ensemble import IsolationForest

df = pd.read_csv("data/tests.csv")

def benchmark():
    return df.groupby("vehicle_id")[["battery_health", "emissions"]].mean()

def detect_anomalies():
    model = IsolationForest(contamination=0.05, random_state=42)
    df["anomaly"] = model.fit_predict(
        df[["battery_health", "emissions"]]
    )
    return df[df.anomaly == -1]
