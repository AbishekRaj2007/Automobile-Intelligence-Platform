import pandas as pd

df = pd.read_csv("data/tests.csv")

df.columns = [c.strip() for c in df.columns]

df = df[
    [
        "Make",
        "Model",
        "Engine HP",
        "Engine Cylinders",
        "Transmission Type",
        "city mpg",
        "highway MPG"
    ]
]

df = df.rename(
    columns={
        "Engine HP": "engine_hp",
        "Engine Cylinders": "cylinders",
        "Transmission Type": "transmission",
        "city mpg": "city_mpg",
        "highway MPG": "highway_mpg",
    }
)

df = df.dropna()

df.to_csv("data/tests.csv", index=False)

print("Car dataset cleaned successfully")
print(df.head())
