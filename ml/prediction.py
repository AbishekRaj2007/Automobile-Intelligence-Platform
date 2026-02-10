import mlflow
import mlflow.sklearn

# 🔥 CRITICAL: point to running MLflow server
mlflow.set_tracking_uri("http://127.0.0.1:5000")

MODEL_NAME = "car_mpg_predictor"
MODEL_URI = f"models:/{MODEL_NAME}/Production"

try:
    model = mlflow.sklearn.load_model(MODEL_URI)
except Exception:
    # fallback if Production stage not set
    MODEL_URI = f"models:/{MODEL_NAME}/latest"
    model = mlflow.sklearn.load_model(MODEL_URI)

def predict_highway_mpg(engine_hp: float, cylinders: int, city_mpg: float):
    return float(
        model.predict([[engine_hp, cylinders, city_mpg]])[0]
    )
