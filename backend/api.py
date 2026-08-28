from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
from database import get_connection
app = FastAPI()


app = FastAPI(title="AIR360 API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {
        "message": "AIR360 API is running",
        "status": "success"
    }

@app.get("/index")
def get_index(
    date: str = None,
    origin: str = None,
    destination: str = None,
    airline: str = None,
    booking_window: str = None
):
    connection = get_connection()

    query = """
        SELECT
            date,
            AVG(price) AS average_fare
        FROM flights
        WHERE 1=1
    """

    params = []

    if date:
        query += " AND date = ?"
        params.append(date)

    if origin:
        query += " AND origin = ?"
        params.append(origin)

    if destination:
        query += " AND destination = ?"
        params.append(destination)

    if airline:
        query += " AND airline = ?"
        params.append(airline)

    if booking_window:
        query += " AND booking_window = ?"
        params.append(booking_window)

    query += """
        GROUP BY date
        ORDER BY date
    """

    rows = connection.execute(query, params).fetchall()

    connection.close()

    if not rows:
        return {
            "base_date": None,
            "base_index": 100,
            "current_index": 100,
            "data": []
        }

    base_average = float(rows[0]["average_fare"])

    data = []

    for row in rows:

        average_fare = float(row["average_fare"])

        if base_average > 0:
            index_value = (average_fare / base_average) * 100
        else:
            index_value = 100

        data.append({
            "date": row["date"],
            "average_fare": round(average_fare, 2),
            "index": round(index_value, 2)
        })

    return {
        "base_date": rows[0]["date"],
        "base_index": 100,
        "current_index": data[-1]["index"],
        "data": data
    }
@app.get("/booking-windows")
def get_booking_windows(
    date: str = None,
    origin: str = None,
    destination: str = None,
    airline: str = None,
    booking_window: str = None
):
    connection = get_connection()

    query = """
        SELECT
            booking_window,
            AVG(price) AS average_fare,
            COUNT(*) AS observations,
            MIN(price) AS minimum_fare,
            MAX(price) AS maximum_fare
        FROM flights
        WHERE 1=1
    """

    params = []

    if date:
        query += " AND date = ?"
        params.append(date)

    if origin:
        query += " AND origin = ?"
        params.append(origin)

    if destination:
        query += " AND destination = ?"
        params.append(destination)

    if airline:
        query += " AND airline = ?"
        params.append(airline)

    if booking_window:
        query += " AND booking_window = ?"
        params.append(booking_window)

    query += """
        GROUP BY booking_window
        ORDER BY booking_window
    """

    rows = connection.execute(query, params).fetchall()

    connection.close()

    return {
        "booking_windows": [
            {
                "booking_window": row["booking_window"],
                "average_fare": round(float(row["average_fare"]), 2),
                "observations": row["observations"],
                "minimum_fare": float(row["minimum_fare"]),
                "maximum_fare": float(row["maximum_fare"])
            }
            for row in rows
        ]
    }
@app.get("/routes")
def get_routes(
    date: str = None,
    origin: str = None,
    destination: str = None,
    airline: str = None,
    booking_window: str = None
):
    connection = get_connection()

    query = """
        SELECT
            origin,
            destination,
            AVG(price) AS average_fare,
            COUNT(*) AS observations,
            MIN(price) AS minimum_fare,
            MAX(price) AS maximum_fare
        FROM flights
        WHERE 1=1
    """

    params = []

    if date:
        query += " AND date = ?"
        params.append(date)

    if origin:
        query += " AND origin = ?"
        params.append(origin)

    if destination:
        query += " AND destination = ?"
        params.append(destination)

    if airline:
        query += " AND airline = ?"
        params.append(airline)

    if booking_window:
        query += " AND booking_window = ?"
        params.append(booking_window)

    query += """
        GROUP BY origin, destination
        ORDER BY average_fare ASC
    """

    rows = connection.execute(query, params).fetchall()

    connection.close()

    return {
        "routes": [
            {
                "route": f"{row['origin']} → {row['destination']}",
                "origin": row["origin"],
                "destination": row["destination"],
                "average_fare": round(float(row["average_fare"]), 2),
                "observations": row["observations"],
                "minimum_fare": float(row["minimum_fare"]),
                "maximum_fare": float(row["maximum_fare"])
            }
            for row in rows
        ]
    }
@app.get("/airlines")
def get_airlines(
    date: str = None,
    origin: str = None,
    destination: str = None,
    airline: str = None,
    booking_window: str = None
):
    connection = get_connection()

    query = """
        SELECT
            airline,
            AVG(price) AS average_fare,
            COUNT(*) AS observations,
            MIN(price) AS minimum_fare,
            MAX(price) AS maximum_fare
        FROM flights
        WHERE 1=1
    """

    params = []

    if date:
        query += " AND date = ?"
        params.append(date)

    if origin:
        query += " AND origin = ?"
        params.append(origin)

    if destination:
        query += " AND destination = ?"
        params.append(destination)

    if airline:
        query += " AND airline = ?"
        params.append(airline)

    if booking_window:
        query += " AND booking_window = ?"
        params.append(booking_window)

    query += """
        GROUP BY airline
        ORDER BY average_fare ASC
    """

    rows = connection.execute(query, params).fetchall()

    connection.close()

    return {
        "airlines": [
            {
                "airline": row["airline"],
                "average_fare": round(float(row["average_fare"]), 2),
                "observations": row["observations"],
                "minimum_fare": float(row["minimum_fare"]),
                "maximum_fare": float(row["maximum_fare"])
            }
            for row in rows
        ]
    }
@app.get("/filter")
def filter_flights(
    date: str = None,
    origin: str = None,
    destination: str = None,
    airline: str = None,
    booking_window: str = None
):

    connection = get_connection()

    query = """
        SELECT
            date,
            source,
            airline,
            origin,
            destination,
            booking_window,
            price
        FROM flights
        WHERE 1 = 1
    """

    parameters = []

    if date:
        query += " AND date = ?"
        parameters.append(date)

    if origin:
        query += " AND origin = ?"
        parameters.append(origin)

    if destination:
        query += " AND destination = ?"
        parameters.append(destination)

    if airline:
        query += " AND airline = ?"
        parameters.append(airline)

    if booking_window:
        query += " AND booking_window = ?"
        parameters.append(booking_window)

    query += " ORDER BY date"

    rows = connection.execute(
        query,
        parameters
    ).fetchall()

    connection.close()

    return [dict(row) for row in rows]

@app.get("/filter-options")
def get_filter_options():

    connection = get_connection()

    dates = connection.execute(
        """
        SELECT DISTINCT date
        FROM flights
        ORDER BY date
        """
    ).fetchall()

    origins = connection.execute(
        """
        SELECT DISTINCT origin
        FROM flights
        ORDER BY origin
        """
    ).fetchall()

    destinations = connection.execute(
        """
        SELECT DISTINCT destination
        FROM flights
        ORDER BY destination
        """
    ).fetchall()

    airlines = connection.execute(
        """
        SELECT DISTINCT airline
        FROM flights
        ORDER BY airline
        """
    ).fetchall()

    booking_windows = connection.execute(
        """
        SELECT DISTINCT booking_window
        FROM flights
        ORDER BY
            CAST(
                REPLACE(booking_window, 'T+', '')
                AS INTEGER
            )
        """
    ).fetchall()

    connection.close()

    return {
        "dates": [row["date"] for row in dates],
        "origins": [row["origin"] for row in origins],
        "destinations": [row["destination"] for row in destinations],
        "airlines": [row["airline"] for row in airlines],
        "booking_windows": [
            row["booking_window"]
            for row in booking_windows
        ]
    }@app.get("/price-movement")
def get_price_movement():

    connection = get_connection()

    rows = connection.execute(
        """
        SELECT
            date,
            AVG(price) AS average_fare
        FROM flights
        GROUP BY date
        ORDER BY date
        """
    ).fetchall()

    connection.close()

    if len(rows) < 2:
        return {
            "movement": "stable",
            "change_percent": 0,
            "data": [
                {
                    "date": row["date"],
                    "average_fare": round(float(row["average_fare"]), 2)
                }
                for row in rows
            ]
        }

    first_fare = float(rows[0]["average_fare"])
    last_fare = float(rows[-1]["average_fare"])

    if first_fare == 0:
        change_percent = 0
    else:
        change_percent = (
            (last_fare - first_fare)
            / first_fare
        ) * 100

    if change_percent > 0.5:
        movement = "increasing"
    elif change_percent < -0.5:
        movement = "decreasing"
    else:
        movement = "stable"

    return {
        "movement": movement,
        "change_percent": round(change_percent, 2),
        "data": [
            {
                "date": row["date"],
                "average_fare": round(
                    float(row["average_fare"]),
                    2
                )
            }
            for row in rows
        ]
    }@app.get("/route-analysis")
def get_route_analysis():

    connection = get_connection()

    rows = connection.execute(
        """
        SELECT
            origin,
            destination,
            AVG(price) AS average_fare,
            COUNT(*) AS observations,
            MIN(price) AS minimum_fare,
            MAX(price) AS maximum_fare
        FROM flights
        GROUP BY origin, destination
        ORDER BY average_fare ASC
        """
    ).fetchall()

    connection.close()

    return {
        "routes": [
            {
                "route": f"{row['origin']} → {row['destination']}",
                "origin": row["origin"],
                "destination": row["destination"],
                "average_fare": round(
                    float(row["average_fare"]),
                    2
                ),
                "observations": row["observations"],
                "minimum_fare": float(row["minimum_fare"]),
                "maximum_fare": float(row["maximum_fare"])
            }
            for row in rows
        ]
    }

@app.get("/database-test")
def database_test():

    connection = get_connection()

    result = connection.execute(
        "SELECT COUNT(*) AS total FROM flights"
    ).fetchone()

    connection.close()

    return {
        "database": "connected",
        "total_flights": result["total"]
    }
@app.get("/flights")
def get_flights():

    connection = get_connection()

    rows = connection.execute(
        """
        SELECT
            date,
            source,
            airline,
            origin,
            destination,
            booking_window,
            price
        FROM flights
        ORDER BY date
        """
    ).fetchall()

    connection.close()

    return [dict(row) for row in rows]
@app.get("/price-movement")
def get_price_movement():

    connection = get_connection()

    rows = connection.execute(
        """
        SELECT
            date,
            AVG(price) AS average_fare
        FROM flights
        GROUP BY date
        ORDER BY date
        """
    ).fetchall()

    connection.close()

    data = [
        {
            "date": row["date"],
            "average_fare": round(float(row["average_fare"]), 2)
        }
        for row in rows
    ]

    if len(data) < 2:
        return {
            "movement": "stable",
            "change_percent": 0,
            "data": data
        }

    first_fare = data[0]["average_fare"]
    last_fare = data[-1]["average_fare"]

    if first_fare == 0:
        change_percent = 0
    else:
        change_percent = (
            (last_fare - first_fare) / first_fare
        ) * 100

    if change_percent > 0.5:
        movement = "increasing"
    elif change_percent < -0.5:
        movement = "decreasing"
    else:
        movement = "stable"

    return {
        "movement": movement,
        "change_percent": round(change_percent, 2),
        "data": data
    }
@app.get("/route-analysis")
def get_route_analysis():

    connection = get_connection()

    rows = connection.execute(
        """
        SELECT
            origin,
            destination,
            AVG(price) AS average_fare,
            COUNT(*) AS observations,
            MIN(price) AS minimum_fare,
            MAX(price) AS maximum_fare
        FROM flights
        GROUP BY origin, destination
        ORDER BY average_fare ASC
        """
    ).fetchall()

    connection.close()

    return {
        "routes": [
            {
                "route": f"{row['origin']} → {row['destination']}",
                "origin": row["origin"],
                "destination": row["destination"],
                "average_fare": round(
                    float(row["average_fare"]),
                    2
                ),
                "observations": row["observations"],
                "minimum_fare": float(row["minimum_fare"]),
                "maximum_fare": float(row["maximum_fare"])
            }
            for row in rows
        ]
    }