import streamlit as st
import pandas as pd
from google.cloud import bigquery

PROJECT_ID = "davchach-london-bike-analytics"

st.set_page_config(
    page_title="London Bike Analytics",
    layout="wide"
)

client = bigquery.Client(project=PROJECT_ID)


@st.cache_data
def load_daily_trip_volume():
    query = """
    SELECT
        trip_date,
        trip_count
    FROM `davchach-london-bike-analytics.bike_mart.mart_daily_trip_volume`
    ORDER BY trip_date
    """
    return client.query(query).to_dataframe()


@st.cache_data
def load_top_start_stations():
    query = """
    SELECT
        start_station_name,
        trip_count
    FROM `davchach-london-bike-analytics.bike_mart.mart_top_start_stations`
    ORDER BY trip_count DESC
    """
    return client.query(query).to_dataframe()


@st.cache_data
def load_kpis():
    query = """
    SELECT
        COUNT(*) AS total_trips,
        COUNT(DISTINCT start_station_id) AS unique_start_stations,
        ROUND(AVG(trip_duration_min), 2) AS avg_trip_duration_min
    FROM `davchach-london-bike-analytics.bike_mart.stg_bike_trips`
    """
    return client.query(query).to_dataframe()


# ---------------- UI ----------------

st.title("🚲 London Bike Analytics")
st.markdown("Interactive dashboard for Santander Cycle Hire usage")

kpi_df = load_kpis()
daily_df = load_daily_trip_volume()
stations_df = load_top_start_stations()

# ---------------- FILTER ----------------

st.sidebar.header("Filters")

min_date = pd.to_datetime(daily_df["trip_date"]).min()
max_date = pd.to_datetime(daily_df["trip_date"]).max()

date_range = st.sidebar.date_input(
    "Select date range",
    value=(min_date, max_date)
)

if len(date_range) == 2:
    start_date, end_date = date_range

    daily_df = daily_df[
        (pd.to_datetime(daily_df["trip_date"]) >= pd.to_datetime(start_date)) &
        (pd.to_datetime(daily_df["trip_date"]) <= pd.to_datetime(end_date))
    ]

# ---------------- KPIs ----------------

st.subheader("Key Metrics")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total trips", f"{int(kpi_df.loc[0, 'total_trips']):,}")

with col2:
    st.metric("Unique start stations", f"{int(kpi_df.loc[0, 'unique_start_stations']):,}")

with col3:
    st.metric("Avg trip duration (min)", f"{kpi_df.loc[0, 'avg_trip_duration_min']}")

st.markdown("---")

# ---------------- CHARTS ----------------

col_left, col_right = st.columns(2)

with col_left:
    st.subheader("Trips over time")
    st.line_chart(
        daily_df.set_index("trip_date")
    )

with col_right:
    st.subheader("Top 10 start stations")
    st.bar_chart(
        stations_df.set_index("start_station_name")
    )

# ---------------- FOOTER ----------------

st.markdown("---")
st.caption("Data source: TfL Santander Cycle Hire | Built with dbt + BigQuery + Streamlit")