import pandas as pd
import numpy as np

# ==========================================
# AIR360 - JEVONS AIRFARE PRICE INDEX
# ==========================================

# Load cleaned flight data
data = pd.read_csv("../data/cleaned_flights.csv")

print("AIR360 JEVONS INDEX")
print("===================")

# ------------------------------------------
# Calculate average fare for each
# booking window
# ------------------------------------------

average_prices = data.groupby("booking_window")["price"].mean()

print("\nAverage prices:")
print(average_prices)


# ------------------------------------------
# Select T+45 as the base period
# ------------------------------------------

base_price = average_prices["T+45"]

print("\nBase price (T+45): ₹", base_price)


# ------------------------------------------
# Calculate Jevons Index
# ------------------------------------------

base_index = 100

jevons_index = (average_prices / base_price) * base_index


# ------------------------------------------
# Display result
# ------------------------------------------

print("\nJEVONS AIRFARE INDEX")
print("====================")

for window, index in jevons_index.items():
    print(window, ":", round(index, 2))


# ------------------------------------------
# Current index
# ------------------------------------------

current_window = "T+1"

current_index = jevons_index[current_window]

print("\nCurrent Airfare Index:")
print(round(current_index, 2))

print("\nAirfare change from base:")
print(round(current_index - 100, 2), "%")