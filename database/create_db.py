import pandas as pd
from sqlalchemy import create_engine

df = pd.read_csv("../data/airport_congestion.csv")

engine = create_engine("sqlite:///airport.db")

df.to_sql(
    "airport_congestion",
    engine,
    if_exists="replace",
    index=False
)

print("Dataset stored in SQL database")