import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.append(str(ROOT_DIR))

import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from ml.features import build_text_features
from backend.core.intent import detect_intent

# Load data
df = pd.read_csv("data/tests.csv")

# Build text features
texts = build_text_features(df)

# Train TF-IDF (this is training)
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(texts)

def semantic_search(query: str, k: int = 5):
    intent = detect_intent(query)

    # FASTEST CARS → ENGINE PERFORMANCE
    if intent == "FASTEST":
        return df.sort_values(
            by=["engine_hp", "cylinders"],
            ascending=False
        ).head(k)

    # MOST EFFICIENT CARS → MILEAGE
    if intent == "EFFICIENT":
        return df.sort_values(
            by=["highway_mpg", "city_mpg"],
            ascending=False
        ).head(k)

    # DEFAULT → SEMANTIC SIMILARITY
    q_vec = vectorizer.transform([query])
    scores = cosine_similarity(q_vec, X)[0]
    top_idx = np.argsort(scores)[-k:][::-1]
    return df.iloc[top_idx]
