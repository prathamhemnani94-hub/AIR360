import pandas as pd

data = pd.read_csv("../data/cleaned_flights.csv")

print("="*45)
print(" BOOKING WINDOW ANALYSIS ")
print("="*45)

window_analysis = data.groupby("booking_window")["price"].agg(
    Average="mean",
    Minimum="min",
    Maximum="max"
)

print(window_analysis.round(2))

print("\nPrice difference from T+45")

base = window_analysis.loc["T+45","Average"] if "T+45" in window_analysis.index else window_analysis["Average"].min()

window_analysis["Difference"] = window_analysis["Average"] - base

print(window_analysis.round(2))