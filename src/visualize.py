import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("../data/airport_congestion.csv")

plt.figure(figsize=(10,6))

sns.scatterplot(
    x=df["flights_per_hour"],
    y=df["congestion_index"]
)

plt.title("Flights vs Airport Congestion")

plt.show()