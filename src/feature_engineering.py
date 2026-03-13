import pandas as pd

def create_features(df):

    df["traffic_pressure"] = df["flights_per_hour"] / df["runway_capacity"]

    df["arrival_pressure"] = df["arrival_rate"] / df["runway_capacity"]

    df["weather_impact"] = df["weather_severity"] * df["gate_occupancy"]

    return df