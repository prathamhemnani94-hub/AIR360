import pandas as pd

# Load flight data
data = pd.read_csv("../data/flights.csv")

print("AIR360 FLIGHT DATA")
print("==================")

print(data)

print("\nTotal flight observations:", len(data))

print("\nAverage flight price:",
      round(data["price"].mean(), 2))
import uvicorn

if __name__ == "__main__":
    uvicorn.run("api:app", host="127.0.0.1", port=8000, reload=True)