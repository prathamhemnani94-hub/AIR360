import pandas as pd

# Load cleaned data
data = pd.read_csv("../data/cleaned_flights.csv")

print("="*40)
print(" AIR360 ROUTE ANALYTICS ")
print("="*40)

# Create Route Column
data["route"] = data["origin"] + " → " + data["destination"]

# Route Statistics
route_stats = data.groupby("route")["price"].agg(
    Average_Price="mean",
    Minimum_Price="min",
    Maximum_Price="max",
    Observations="count"
)

print(route_stats.round(2))

print("\nMost Expensive Route:")
expensive = route_stats["Average_Price"].idxmax()
print(expensive)

print("\nCheapest Route:")
cheap = route_stats["Average_Price"].idxmin()
print(cheap)