# AI-Powered Automotive R&D Intelligence Platform

## 📌 Overview
This project is an industry-grade AI system designed to assist automotive R&D teams by transforming raw vehicle performance data into actionable intelligence.  
The platform supports natural-language queries, performance benchmarking, anomaly detection, and predictive analytics using real-world automotive datasets.

---

## 🎯 Problem Statement
Automotive R&D teams rely on large volumes of vehicle testing data, but extracting insights is slow, manual, and fragmented across tools.  
This platform provides a unified AI-driven interface to:
- Query vehicle data in natural language
- Benchmark performance across manufacturers
- Detect abnormal performance patterns
- Predict fuel efficiency for new engine configurations

---

## 🧠 System Architecture
**High-level flow:**

Data Ingestion  
→ Feature Engineering  
→ Semantic Search + Rule-based Intelligence  
→ Analytics & Prediction  
→ API Layer  
→ Interactive Dashboard  

---

## 🧩 Core Capabilities

### 🔍 Natural Language Search
- Supports exploratory R&D queries (e.g., *“cars similar to Acura ZDX”*)
- Uses semantic similarity over vehicle specifications

### ⚙️ Intent-Aware Intelligence
- Detects user intent (FASTEST, EFFICIENT, SEMANTIC)
- Applies domain-specific ranking rules for performance-critical queries

### 📊 Benchmarking
- Compares manufacturers based on engine horsepower and mileage
- Enables data-driven design decisions

### 🚨 Anomaly Detection
- Identifies unusual engine–efficiency combinations
- Useful for quality and compliance analysis

### 📈 Predictive Modeling
- Predicts highway mileage using supervised ML
- Evaluated using R² score and MAE

---

## 🤖 Machine Learning Details

**Model:** Linear Regression  
**Features:** Engine HP, Cylinders, City MPG  
**Target:** Highway MPG  

**Evaluation Metrics:**
- R² Score: ~0.85
- MAE: ~1.8 MPG

---

## 🔄 Model Lifecycle & Retraining
- Model training tracked using MLflow
- Persistent model loading for inference
- Retraining policy defined based on data growth thresholds
- Guardrails ensure invalid data is rejected

---

## 🛠 Tech Stack
- Backend: FastAPI
- ML: Scikit-learn
- Model Tracking: MLflow
- Dashboard: Streamlit
- Data: Kaggle Automotive Dataset

---

## 🚀 Future Improvements
- Advanced models (Random Forest, XGBoost)
- Authentication & role-based access
- Automated retraining pipelines
- Deployment via Docker

---

