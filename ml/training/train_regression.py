import pandas as pd
import mlflow
import mlflow.sklearn

from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score, mean_absolute_error

# 🔥 CRITICAL: force MLflow to use the running server
mlflow.set_tracking_uri("http://127.0.0.1:5000")

# Load data
df = pd.read_csv("data/tests.csv")

X = df[["engine_hp", "cylinders", "city_mpg"]]
y = df["highway_mpg"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = LinearRegression()
model.fit(X_train, y_train)

y_pred = model.predict(X_test)

r2 = r2_score(y_test, y_pred)
mae = mean_absolute_error(y_test, y_pred)

with mlflow.start_run():
    mlflow.log_metric("r2_score", r2)
    mlflow.log_metric("mae", mae)

    mlflow.sklearn.log_model(
        sk_model=model,
        name="car_mpg_model",
        registered_model_name="car_mpg_predictor"
    )

print(f"R2 Score: {r2}")
print(f"MAE: {mae}")
print("✅ Model registered successfully")
