import streamlit as st
import pandas as pd

st.set_page_config(page_title="Chicago Traffic Dashboard", layout="wide")

st.title("🚦 Chicago Traffic Monitoring Dashboard")
st.markdown("""
This dashboard analyzes historical traffic congestion data from Chicago.

- **Traffic value** represents congestion levels
- Lower values → higher congestion
- Data has been cleaned to remove invalid records

This system simulates a smart city traffic monitoring platform.
""")
st.write("Historical Chicago traffic analysis using cleaned congestion data.")

@st.cache_data
def load_data():
    df = pd.read_csv("data/sample.csv")

    df["last_update"] = pd.to_datetime(df["last_update"], errors="coerce")
    df["segment_id"] = pd.to_numeric(df["segment_id"], errors="coerce")
    df["bus_count"] = pd.to_numeric(df["bus_count"], errors="coerce")
    df["msg_count"] = pd.to_numeric(df["msg_count"], errors="coerce")
    df["traffic"] = pd.to_numeric(df["traffic"], errors="coerce")

    # Cleaning
    df = df[df["traffic"] >= 0]
    df = df.dropna()
    df = df.drop_duplicates()

    return df

df = load_data()
# ---- FILTER ----
st.sidebar.header("Filters")

min_traffic = st.sidebar.slider("Minimum Traffic", 0, int(df["traffic"].max()), 0)
max_traffic = st.sidebar.slider("Maximum Traffic", 0, int(df["traffic"].max()), int(df["traffic"].max()))

df = df[(df["traffic"] >= min_traffic) & (df["traffic"] <= max_traffic)]
# KPIs first
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Valid Records", len(df))
col2.metric("Average Traffic", round(df["traffic"].mean(), 2))
col3.metric("Average Bus Count", round(df["bus_count"].mean(), 2))
col4.metric("Congested Records", len(df[df["traffic"] < 15]))

st.divider()


st.subheader("Key Insights")

st.subheader("📊 Traffic Over Time")

time_series = df.groupby("last_update")["traffic"].mean()
st.line_chart(time_series)

st.markdown("""
- Several road segments consistently show low traffic values, indicating congestion hotspots.
- Traffic distribution shows most values concentrated in mid-range levels.
- Message count highlights the most active segments in the network.

This system demonstrates how real-time traffic monitoring can support smart city decision-making.
""")
# Data preview
st.subheader("Cleaned Data Preview")
st.dataframe(df.head(10), use_container_width=True)

st.divider()

# Charts
col_left, col_right = st.columns(2)

with col_left:
    st.subheader("Traffic Distribution")
    traffic_counts = df["traffic"].value_counts().sort_index()
    st.bar_chart(traffic_counts)

with col_right:
    st.subheader("Top 10 Most Congested Segments")
    most_congested_segments = (
        df.groupby("segment_id")["traffic"]
        .mean()
        .sort_values()
        .head(10)
    )
    st.bar_chart(most_congested_segments)

st.divider()

st.subheader("Top 10 Busiest Segments by Message Count")
busiest_segments = (
    df.groupby("segment_id")["msg_count"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)
st.bar_chart(busiest_segments)
st.subheader("Traffic Over Time")

time_series = df.groupby("last_update")["traffic"].mean()
st.line_chart(time_series)
