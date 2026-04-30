import pandas as pd

# Load Chicago sample dataset
df = pd.read_csv("data/sample.csv")

print("\n=== Original Columns ===")
print(df.columns.tolist())

# Convert data types
df["last_update"] = pd.to_datetime(df["last_update"], errors="coerce")
df["segment_id"] = pd.to_numeric(df["segment_id"], errors="coerce")
df["bus_count"] = pd.to_numeric(df["bus_count"], errors="coerce")
df["msg_count"] = pd.to_numeric(df["msg_count"], errors="coerce")
df["traffic"] = pd.to_numeric(df["traffic"], errors="coerce")

# Cleaning steps
df = df[df["traffic"] >= 0]   # remove invalid traffic values
df = df.dropna()              # remove missing values
df = df.drop_duplicates()     # remove duplicate rows
df = df[df["traffic"] <= 100] # remove extreme outliers

print("\n=== Cleaned Data Preview ===")
print(df.head())

print("\n=== Summary Statistics ===")
print("Total valid records:", len(df))
print("Average traffic:", round(df["traffic"].mean(), 2))
print("Average bus count:", round(df["bus_count"].mean(), 2))
print("Average message count:", round(df["msg_count"].mean(), 2))

# Congestion rule: lower traffic value means heavier congestion
congestion_df = df[df["traffic"] < 15]
print("Congested records (traffic < 15):", len(congestion_df))

# Top 10 most congested segments
most_congested_segments = (
    df.groupby("segment_id")["traffic"]
    .mean()
    .sort_values()
    .head(10)
)

print("\nTop 10 most congested segments:")
print(most_congested_segments)

# Top 10 busiest segments by message count
busiest_segments = (
    df.groupby("segment_id")["msg_count"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTop 10 busiest segments by message count:")
print(busiest_segments)
