import pandas as pd
import numpy as np

np.random.seed(42)

rows = 10000

data = {
    "flights_per_hour": np.random.randint(10, 100, rows),
    "arrival_rate": np.random.randint(10, 80, rows),
    "runway_capacity": np.random.randint(30, 70, rows),
    "weather_severity": np.random.randint(0, 10, rows),
    "gate_occupancy": np.random.uniform(0.3, 1.0, rows)
}

df = pd.DataFrame(data)

df["congestion_index"] = (
    df["flights_per_hour"] * 0.5 +
    df["arrival_rate"] * 0.4 +
    df["weather_severity"] * 3 +
    df["gate_occupancy"] * 50 -
    df["runway_capacity"] * 0.6 +
    np.random.normal(0, 5, rows)
)

df.to_csv("../data/airport_congestion.csv", index=False)

print("Dataset generated successfully")