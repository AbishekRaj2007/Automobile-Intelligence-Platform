from fastapi import FastAPI
from backend.vector_store import semantic_search    
from ml.analytics import benchmark, detect_anomalies
from ml.prediction import predict_highway_mpg
from backend.validation.data_checks import validate_input

app = FastAPI(title="AI-Powered R&D Intelligence Platform")

@app.get("/")
def root():
    return {"status": "running"}

@app.get("/query")
def query(q: str):
    intent = detect_intent(q)
    results = semantic_search(q)

    explanation_map = {
        "FASTEST": "Ranked by engine horsepower and number of cylinders",
        "EFFICIENT": "Ranked by highway and city mileage",
        "SEMANTIC": "Retrieved using semantic similarity over vehicle specifications"
    }

    return {
        "intent": intent,
        "explanation": explanation_map[intent],
        "results": results.to_dict(orient="records")
    }

@app.get("/benchmark")
def get_benchmark():
    return benchmark().to_dict()

@app.get("/anomalies")
def get_anomalies():
    return detect_anomalies().to_dict(orient="records")

@app.get("/predict")
def predict(engine_hp: float, cylinders: int, city_mpg: float):
    validate_input(engine_hp, cylinders, city_mpg)
    mpg = predict_highway_mpg(engine_hp, cylinders, city_mpg)
    return {"predicted_highway_mpg": mpg}
