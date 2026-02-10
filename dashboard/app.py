import streamlit as st
import requests
import pandas as pd

st.set_page_config(page_title="AI R&D Intelligence Platform", layout="wide")

st.title("🚗 AI-Powered R&D Intelligence Platform")

# ---------------- SEARCH ----------------
st.header("🔍 Ask a question about cars")
query = st.text_input("Ask a question about cars")

if query:
    res = requests.get(
        "http://127.0.0.1:8000/query",
        params={"q": query}
    ).json()

    st.info(f"🧠 Intent detected: {res['intent']}")
    st.caption(res["explanation"])

    st.dataframe(pd.DataFrame(res["results"]))

# ---------------- BENCHMARK ----------------
st.header("📊 Manufacturer Benchmarking")
if st.button("Show Benchmark"):
    bench = requests.get("http://127.0.0.1:8000/benchmark").json()
    st.dataframe(pd.DataFrame(bench))

# ---------------- PREDICTION ----------------
st.header("📈 Predict Highway Mileage")

engine_hp = st.number_input("Engine Horsepower", 50, 1000, 300)
cylinders = st.number_input("Cylinders", 2, 16, 6)
city_mpg = st.number_input("City MPG", 5, 60, 20)

if st.button("Predict MPG"):
    pred = requests.get(
        "http://127.0.0.1:8000/predict",
        params={
            "engine_hp": engine_hp,
            "cylinders": cylinders,
            "city_mpg": city_mpg
        }
    ).json()

    st.success(f"Predicted Highway MPG: {pred['predicted_highway_mpg']:.2f}")
