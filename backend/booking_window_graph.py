import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned flight data
data = pd.read_csv("../data/cleaned_flights.csv")

# Calculate average price for each booking window
avg_price = data.groupby("booking_window")["price"].mean()

# Create graph
plt.figure(figsize=(8, 5))

plt.plot(
    avg_price.index,
    avg_price.values,
    marker="o",
    linewidth=3
)

# Graph title and labels
plt.title("Airfare vs Booking Window")
plt.xlabel("Booking Window")
plt.ylabel("Average Flight Price (₹)")

# Show grid
plt.grid(True)

# Adjust layout
plt.tight_layout()

# Display graph
plt.show()