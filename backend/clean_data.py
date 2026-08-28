import pandas as pd

# ==========================================
# AIR360 - DATA CLEANING
# ==========================================

# Load flight data
data = pd.read_csv("../data/flights.csv")

print("BEFORE CLEANING")
print("================")
print("Total observations:", len(data))

# ------------------------------------------
# 1. Remove duplicate observations
# ------------------------------------------

data = data.drop_duplicates()

print("\nAfter removing duplicates:", len(data))


# ------------------------------------------
# 2. Remove missing values
# ------------------------------------------

data = data.dropna()

print("After removing missing values:", len(data))


# ------------------------------------------
# 3. IQR OUTLIER DETECTION
# ------------------------------------------

Q1 = data["price"].quantile(0.25)
Q3 = data["price"].quantile(0.75)

IQR = Q3 - Q1

lower_limit = Q1 - 1.5 * IQR
upper_limit = Q3 + 1.5 * IQR

print("\nIQR ANALYSIS")
print("============")
print("Q1:", Q1)
print("Q3:", Q3)
print("IQR:", IQR)
print("Lower limit:", lower_limit)
print("Upper limit:", upper_limit)


# Keep only normal prices
data = data[
    (data["price"] >= lower_limit) &
    (data["price"] <= upper_limit)
]

print("\nAfter IQR cleaning:", len(data))


# ------------------------------------------
# 4. Save cleaned data
# ------------------------------------------

data.to_csv("../data/cleaned_flights.csv", index=False)

print("\nCLEANING COMPLETED!")
print("===================")
print("Cleaned data saved as: cleaned_flights.csv")