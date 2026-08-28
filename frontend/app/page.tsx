"use client";

import { useEffect, useState } from "react";

interface FlightData {
  total_observations: number;
  average_fare: number;
  airlines: number;
  routes: number;
}
interface IndexData {
  base_date: string;
  base_index: number;
  current_index: number;
  data: {
    date: string;
    average_fare: number;
    index: number;
  }[];
}

interface BookingWindowData {
  booking_windows: {
    booking_window: string;
    average_fare: number;
    observations: number;
  }[];
}

interface RouteData {
  routes: {
    route: string;
    average_fare: number;
    observations: number;
  }[];
}

interface AirlineData {
  airlines: {
    airline: string;
    average_fare: number;
    observations: number;
  }[];
}
interface FilterOptions {
  dates: string[];
  origins: string[];
  destinations: string[];
  airlines: string[];
  booking_windows: string[];
}

export default function Home() {
 const [data, setData] = useState<FlightData | null>(null);
const [indexData, setIndexData] = useState<IndexData | null>(null);
const [bookingData, setBookingData] =
  useState<BookingWindowData | null>(null);
const [routeData, setRouteData] =
  useState<RouteData | null>(null);
const [airlineData, setAirlineData] =
  useState<AirlineData | null>(null);
  const [filterOptions, setFilterOptions] =
  useState<FilterOptions | null>(null);

const [loading, setLoading] = useState(true);
const [error, setError] = useState("");
const [selectedDate, setSelectedDate] = useState("");
const [selectedOrigin, setSelectedOrigin] = useState("");
const [selectedDestination, setSelectedDestination] = useState("");
const [selectedAirline, setSelectedAirline] = useState("");
const [selectedBookingWindow, setSelectedBookingWindow] = useState("");
const buildFilterUrl = () => {
  const params = new URLSearchParams();

  if (selectedDate) {
    params.append("date", selectedDate);
  }

  if (selectedOrigin) {
    params.append("origin", selectedOrigin);
  }

  if (selectedDestination) {
    params.append("destination", selectedDestination);
  }

  if (selectedAirline) {
    params.append("airline", selectedAirline);
  }

  if (selectedBookingWindow) {
    params.append("booking_window", selectedBookingWindow);
  }

  const query = params.toString();

  return query
    ? `http://127.0.0.1:8000/filter?${query}`
    : "http://127.0.0.1:8000/filter";
};
 useEffect(() => {
  Promise.all([
    fetch("http://127.0.0.1:8000/filter-options"),
    fetch("http://127.0.0.1:8000/flights"),
    fetch("http://127.0.0.1:8000/index"),
    fetch("http://127.0.0.1:8000/booking-windows"),
    fetch("http://127.0.0.1:8000/routes"),
    fetch("http://127.0.0.1:8000/airlines"),
  ])
    .then(async (responses) => {
      for (const response of responses) {
        if (!response.ok) {
          throw new Error("Failed to fetch AIR360 data");
        }
      }

      return Promise.all(
        responses.map((response) => response.json())
      );
    })
    .then(
  ([
    filterOptionsResult,
    flights,
    index,
    bookingWindows,
    routes,
    airlines,
  ]) => {
    setFilterOptions(filterOptionsResult);
    setData(flights);
    setIndexData(index);
    setBookingData(bookingWindows);
    setRouteData(routes);
    setAirlineData(airlines);
    setLoading(false);
  }
)
    .catch(() => {
      setError("Unable to connect to AIR360 backend");
      setLoading(false);
    });
}, []);
useEffect(() => {
  const loadFilteredData = async () => {
    try {
      const filterUrl = buildFilterUrl();

      const response = await fetch(filterUrl);

      if (!response.ok) {
        throw new Error("Failed to fetch filtered data");
      }

      const result = await response.json();

      // Main KPI data
      setData(result);

      // Build the corresponding analytics URLs
      const indexUrl = filterUrl.replace(
        "/filter",
        "/index"
      );

      const bookingUrl = filterUrl.replace(
        "/filter",
        "/booking-windows"
      );

      const routesUrl = filterUrl.replace(
        "/filter",
        "/routes"
      );

      const airlinesUrl = filterUrl.replace(
        "/filter",
        "/airlines"
      );

      // Load all analytics together
      const [
        indexResponse,
        bookingResponse,
        routeResponse,
        airlineResponse,
      ] = await Promise.all([
        fetch(indexUrl),
        fetch(bookingUrl),
        fetch(routesUrl),
        fetch(airlinesUrl),
      ]);

      if (indexResponse.ok) {
        const indexResult = await indexResponse.json();
        setIndexData(indexResult);
      }

      if (bookingResponse.ok) {
        const bookingResult = await bookingResponse.json();
        setBookingData(bookingResult);
      }

      if (routeResponse.ok) {
        const routeResult = await routeResponse.json();
        setRouteData(routeResult);
      }

      if (airlineResponse.ok) {
        const airlineResult = await airlineResponse.json();
        setAirlineData(airlineResult);
      }

    } catch (err) {
      console.error("Filter error:", err);
    }
  };

  loadFilteredData();
}, [
  selectedDate,
  selectedOrigin,
  selectedDestination,
  selectedAirline,
  selectedBookingWindow,
]);
  return (
    <main className="min-h-screen bg-white text-slate-900">

      {/* NAVBAR */}
      <nav className="border-b border-slate-200 bg-white">
        <div className="mx-auto flex max-w-7xl items-center justify-between px-6 py-5">

          <div className="flex items-center gap-3">

            <div className="flex h-11 w-11 items-center justify-center rounded-xl bg-blue-600 text-2xl text-white">
              ✈
            </div>

            <div>
              <h1 className="text-2xl font-bold tracking-tight">
                AIR360
              </h1>

              <p className="text-xs text-slate-500">
                Real-Time Flight Fare Analytics
              </p>
            </div>

          </div>

          <div className="hidden gap-8 text-sm font-medium text-slate-600 md:flex">
            <span className="text-blue-600">
              Dashboard
            </span>

            <span>
              Routes
            </span>

            <span>
              Airlines
            </span>

            <span>
              Airfare Index
            </span>
          </div>

        </div>
      </nav>


      {/* MAIN */}
      <div className="mx-auto max-w-7xl px-6 py-10">

        {/* HEADER */}
        <div className="mb-8">

          <p className="text-sm font-semibold tracking-wider text-blue-600">
            INDIA AIRFARE MARKET
          </p>

          <h2 className="mt-2 text-4xl font-bold tracking-tight">
            Airfare Price Dashboard
          </h2>

          <p className="mt-3 max-w-2xl text-slate-500">
            Monitor flight fare movements, booking windows,
            routes and airline-level pricing trends.
          </p>

        </div>

{/* FILTERS */}

<div className="mb-6 rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">

  <div className="flex flex-col justify-between gap-3 md:flex-row md:items-center">

    <div>
      <h3 className="text-lg font-bold text-slate-900">
        Market Filters
      </h3>

      <p className="mt-1 text-sm text-slate-500">
        Filter airfare analytics by date, route, airline and booking window.
      </p>
    </div>

    <button
      onClick={() => {
        setSelectedDate("");
        setSelectedOrigin("");
        setSelectedDestination("");
        setSelectedAirline("");
        setSelectedBookingWindow("");
      }}
      className="rounded-lg border border-slate-200 px-4 py-2 text-sm font-medium text-slate-600 hover:bg-slate-50"
    >
      Clear Filters
    </button>

  </div>

  <div className="mt-5 grid gap-4 md:grid-cols-2 lg:grid-cols-5">

    {/* DATE */}
    <select
      value={selectedDate}
      onChange={(e) => setSelectedDate(e.target.value)}
      className="rounded-lg border border-slate-200 bg-white px-3 py-3 text-sm text-slate-700 outline-none focus:border-blue-500"
    >
      <option value="">All Dates</option>

      {filterOptions?.dates.map((date) => (
        <option key={date} value={date}>
          {date}
        </option>
      ))}
    </select>

    {/* ORIGIN */}
    <select
      value={selectedOrigin}
      onChange={(e) => setSelectedOrigin(e.target.value)}
      className="rounded-lg border border-slate-200 bg-white px-3 py-3 text-sm text-slate-700 outline-none focus:border-blue-500"
    >
      <option value="">All Origins</option>

      {filterOptions?.origins.map((origin) => (
        <option key={origin} value={origin}>
          {origin}
        </option>
      ))}
    </select>

    {/* DESTINATION */}
    <select
      value={selectedDestination}
      onChange={(e) => setSelectedDestination(e.target.value)}
      className="rounded-lg border border-slate-200 bg-white px-3 py-3 text-sm text-slate-700 outline-none focus:border-blue-500"
    >
      <option value="">All Destinations</option>

      {filterOptions?.destinations.map((destination) => (
        <option key={destination} value={destination}>
          {destination}
        </option>
      ))}
    </select>

    {/* AIRLINE */}
    <select
      value={selectedAirline}
      onChange={(e) => setSelectedAirline(e.target.value)}
      className="rounded-lg border border-slate-200 bg-white px-3 py-3 text-sm text-slate-700 outline-none focus:border-blue-500"
    >
      <option value="">All Airlines</option>

      {filterOptions?.airlines.map((airline) => (
        <option key={airline} value={airline}>
          {airline}
        </option>
      ))}
    </select>

    {/* BOOKING WINDOW */}
    <select
      value={selectedBookingWindow}
      onChange={(e) =>
        setSelectedBookingWindow(e.target.value)
      }
      className="rounded-lg border border-slate-200 bg-white px-3 py-3 text-sm text-slate-700 outline-none focus:border-blue-500"
    >
      <option value="">All Booking Windows</option>

      {filterOptions?.booking_windows.map((window) => (
        <option key={window} value={window}>
          {window}
        </option>
      ))}
    </select>

  </div>

</div>

        {/* STATUS */}
        <div className="mb-6 flex items-center justify-between rounded-xl border border-slate-200 bg-slate-50 px-5 py-4">

          <div>
            <p className="text-sm font-semibold text-slate-800">
              AIR360 DATA PIPELINE
            </p>

            <p className="mt-1 text-xs text-slate-500">
              Collection → Cleaning → Analysis → Intelligence
            </p>
          </div>

          <div className="flex items-center gap-2">

            <span
              className={`h-2.5 w-2.5 rounded-full ${
                error ? "bg-red-500" : "bg-green-500"
              }`}
            />

            <span className="text-sm font-medium">
              {error ? "OFFLINE" : "LIVE"}
            </span>

          </div>

        </div>


        {/* INDEX */}
        <div className="mb-6 rounded-2xl border border-slate-200 bg-white p-7 shadow-sm">

          <div className="flex flex-col justify-between gap-6 md:flex-row md:items-center">

            <div>

              <p className="text-sm font-semibold uppercase tracking-wide text-slate-500">
                Current Airfare Price Index
              </p>

              <div className="mt-3 flex items-end gap-4">

               <span className="text-5xl font-bold text-slate-900">
  {loading
    ? "..."
    : indexData
    ? indexData.current_index.toFixed(2)
    : "--"}
</span>

                <span className="mb-2 rounded-full bg-blue-50 px-3 py-1 text-sm font-semibold text-blue-600">
                  Base Period
                </span>

              </div>
<p className="mt-2 text-sm text-slate-500">
  Base period = 100
  {indexData
    ? ` • Base date: ${indexData.base_date}`
    : ""}
</p>
            </div>

            <div className="rounded-xl border border-slate-200 bg-slate-50 px-6 py-4">

              <p className="text-xs font-semibold text-slate-500">
                INDEX ENGINE
              </p>

             <p className="mt-2 font-semibold text-green-600">
  Active
</p>

            </div>

          </div>

        </div>


        {/* KPI CARDS */}
        <div className="grid gap-5 sm:grid-cols-2 lg:grid-cols-4">

          {/* AVERAGE FARE */}
          <div className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">

            <p className="text-sm font-medium text-slate-500">
              Average Fare
            </p>

            <p className="mt-3 text-3xl font-bold text-slate-900">

              {loading
                ? "Loading..."
                : data
                ? `₹${Number(data.average_fare).toLocaleString("en-IN")}`
                : "--"}

            </p>

            <p className="mt-2 text-xs text-slate-400">
              From cleaned observations
            </p>

          </div>


          {/* ROUTES */}
          <div className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">

            <p className="text-sm font-medium text-slate-500">
              Routes Monitored
            </p>

            <p className="mt-3 text-3xl font-bold text-slate-900">

              {loading
                ? "..."
                : data
                ? data.routes
                : "--"}

            </p>

            <p className="mt-2 text-xs text-slate-400">
              Origin → Destination
            </p>

          </div>


          {/* AIRLINES */}
          <div className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">

            <p className="text-sm font-medium text-slate-500">
              Airlines
            </p>

            <p className="mt-3 text-3xl font-bold text-slate-900">

              {loading
                ? "..."
                : data
                ? data.airlines
                : "--"}

            </p>

            <p className="mt-2 text-xs text-slate-400">
              Available data sources
            </p>

          </div>


          {/* OBSERVATIONS */}
          <div className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">

            <p className="text-sm font-medium text-slate-500">
              Observations
            </p>

            <p className="mt-3 text-3xl font-bold text-slate-900">

              {loading
                ? "..."
                : data
                ? data.total_observations
                : "--"}

            </p>

            <p className="mt-2 text-xs text-slate-400">
              After data cleaning
            </p>

          </div>

        </div>


        {/* ERROR MESSAGE */}
        {error && (
          <div className="mt-6 rounded-xl border border-red-200 bg-red-50 p-4 text-sm text-red-700">
            {error}
          </div>
        )}

{/* AIRFARE INDEX TREND */}

<div className="mt-8 rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">

  <div className="flex flex-col justify-between gap-3 md:flex-row md:items-center">

    <div>
      <h3 className="text-lg font-bold">
        Airfare Index Trend
      </h3>

      <p className="mt-1 text-sm text-slate-500">
        Airfare price movement relative to the base period
      </p>
    </div>

    <div className="rounded-lg bg-blue-50 px-3 py-2 text-xs font-semibold text-blue-600">
      Base Index = 100
    </div>

  </div>

  <div className="mt-7 space-y-4">

    {loading ? (
      <p className="text-sm text-slate-400">
        Loading index data...
      </p>
    ) : indexData?.data.length ? (

      indexData.data.map((item) => {

        const width = Math.min(
          Math.max((item.index / 150) * 100, 5),
          100
        );

        return (
          <div key={item.date}>

            <div className="mb-2 flex items-center justify-between text-sm">

              <span className="font-medium text-slate-600">
                {item.date}
              </span>

              <span className="font-bold text-slate-900">
                {item.index.toFixed(2)}
              </span>

            </div>

            <div className="h-3 overflow-hidden rounded-full bg-slate-100">

              <div
                className="h-full rounded-full bg-blue-600"
                style={{ width: `${width}%` }}
              />

            </div>

            <p className="mt-1 text-xs text-slate-400">
               Route average fare: ₹
              {item.average_fare.toLocaleString("en-IN")}
            </p>

          </div>
        );
      })

    ) : (
      <p className="text-sm text-slate-400">
        No index data available.
      </p>
    )}

  </div>

</div>
        {/* ANALYTICS AREA */}
        <div className="mt-8 grid gap-6 lg:grid-cols-2">


          {/* BOOKING WINDOW */}
          <div className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">

            <div className="flex items-center justify-between">

              <div>
                <h3 className="text-lg font-bold">
                  Booking Window Analysis
                </h3>

                <p className="mt-1 text-sm text-slate-500">
                  Average fare by booking window
                </p>
              </div>

              <span className="rounded-lg bg-slate-100 px-3 py-2 text-xs font-medium text-slate-600">
                T+1 → T+45
              </span>

            </div>


            <div className="mt-7 space-y-5">
{loading
  ? ["T+1", "T+7", "T+15", "T+30", "T+45"].map((window) => (
      <PriceRow
        key={window}
        label={window}
        price="Loading..."
        width="0%"
      />
    ))
  : bookingData?.booking_windows.map((item) => {
      const maxFare = Math.max(
        ...bookingData.booking_windows.map(
          (x) => x.average_fare
        )
      );

      const width =
        maxFare > 0
          ? `${(item.average_fare / maxFare) * 100}%`
          : "0%";

      return (
        <PriceRow
          key={item.booking_window}
          label={item.booking_window}
          price={`₹${item.average_fare.toLocaleString("en-IN")}`}
          width={width}
        />
      );
    })}
            </div>

          </div>


          {/* ROUTE INTELLIGENCE */}
          <div className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">

            <h3 className="text-lg font-bold">
              Route Intelligence
            </h3>

            <p className="mt-1 text-sm text-slate-500">
              Average fares across monitored routes
            </p>


            <div className="mt-6 space-y-4">
{loading
  ? (
      <p className="text-sm text-slate-400">
        Loading route data...
      </p>
    )
  : routeData?.routes.map((item) => (
      <RouteRow
        key={item.route}
        route={item.route}
        price={`₹${item.average_fare.toLocaleString("en-IN")}`}
        change={`${item.observations} observations`}
      />
    ))}

            </div>

          </div>

        </div>

{/* AIRLINE ANALYSIS */}

<div className="mt-8 rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">

  <div>
    <h3 className="text-lg font-bold">
      Airline Analysis
    </h3>

    <p className="mt-1 text-sm text-slate-500">
      Average fares across monitored airlines
    </p>
  </div>

  <div className="mt-6 grid gap-4 md:grid-cols-2 lg:grid-cols-3">

    {loading
      ? (
          <p className="text-sm text-slate-400">
            Loading airline data...
          </p>
        )
      : airlineData?.airlines.map((item) => (
          <div
            key={item.airline}
            className="rounded-xl border border-slate-200 p-4"
          >

            <p className="font-semibold text-slate-800">
              {item.airline}
            </p>

            <p className="mt-2 text-2xl font-bold text-slate-900">
              ₹{item.average_fare.toLocaleString("en-IN")}
            </p>

            <p className="mt-1 text-xs text-slate-400">
              {item.observations} observations
            </p>

          </div>
        ))}
  </div>

</div>
        {/* FOOTER */}
        <div className="mt-8 border-t border-slate-200 py-6">

          <div className="flex flex-col justify-between gap-2 text-sm text-slate-500 md:flex-row">

            <p>
              AIR360 — Airfare Price Analytics
            </p>

            <p>
              SIH 2026 Prototype
            </p>

          </div>

        </div>

      </div>

    </main>
  );
}


/* PRICE ROW */

function PriceRow({
  label,
  price,
  width,
}: {
  label: string;
  price: string;
  width: string;
}) {

  return (
    <div>

      <div className="mb-2 flex justify-between text-sm">

        <span className="font-medium text-slate-600">
          {label}
        </span>

        <span className="font-semibold text-slate-900">
          {price}
        </span>

      </div>

      <div className="h-2 overflow-hidden rounded-full bg-slate-100">

        <div
          className="h-full rounded-full bg-blue-600"
          style={{ width }}
        />

      </div>

    </div>
  );
}


/* ROUTE ROW */

function RouteRow({
  route,
  price,
  change,
}: {
  route: string;
  price: string;
  change: string;
}) {

  return (
    <div className="flex items-center justify-between rounded-xl border border-slate-200 p-4">

      <div>

        <p className="font-medium text-slate-800">
          {route}
        </p>

        <p className="mt-1 text-xs text-slate-400">
          Average fare
        </p>

      </div>

      <div className="text-right">

        <p className="font-semibold text-slate-900">
          {price}
        </p>

        <p className="mt-1 text-xs text-green-600">
          {change}
        </p>

      </div>

    </div>
  );
}