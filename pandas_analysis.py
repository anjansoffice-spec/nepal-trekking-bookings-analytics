import pandas as pd

# Load cleaned data. Keep this .py file and cleaned_bookings.csv in same folder.
df = pd.read_csv("cleaned_bookings.csv")

print("Shape:", df.shape)  # expect (800, 16)
print("\nColumns:")
print(df.columns.tolist())

print("\nStatus counts:")
print(df["status"].value_counts())

completed = df[df["status"] == "Completed"].copy()
print("\nCompleted rows:", len(completed))  # expect 658
print("Completed revenue:", completed["revenue_npr"].sum())  # expect 231457865

# TODO 1: Revenue by region, completed only.
# Show completed_bookings, total_revenue, avg_revenue. Sort total_revenue descending.
# Hint: completed.groupby("region").agg(...).sort_values(...)
by_region = (
    completed.groupby("region")
    .agg(
        completed_bookings=("booking_id", "count"),
        total_revenue=("revenue_npr", "sum"),
        avg_revenue=("revenue_npr", "mean"),
    )
    .sort_values("total_revenue", ascending=False)
)
print("\nTODO 1 by_region:")
print(by_region)

# TODO 2: Revenue by booking_channel, completed only.
# Show completed_bookings and total_revenue. Sort total_revenue descending.
by_channel = (
    completed.groupby("booking_channel")
    .agg(
        completed_bookings=("booking_id", "count"),
        total_revenue=("revenue_npr", "sum"),        
    )
    .sort_values("total_revenue", ascending=False)
)
print("\nTODO 2 by_channel:")
print(by_channel)

# TODO 3: Average rating by guide, completed only.
# Show completed_bookings, rated_bookings, avg_rating. Sort avg_rating descending.
# Hint: rated_bookings=("rating", "count"), avg_rating=("rating", "mean")
by_guide = (
    completed.groupby("guide")

    .agg(
        completed_bookings=("booking_id", "count"),
        rated_bookings=("rating","count"),
        avg_rating=("rating","mean"),
    )
    .sort_values("avg_rating", ascending=False)
)
print("\nTODO 3 by_guide:")
print(by_guide)

# TODO 4: Missing values in whole table.
# Hint: df.isna().sum()
missing = df.isna().sum()
print("\nTODO 4 missing:")
print(missing)

# TODO 5: Top 5 completed bookings by revenue.
# Show booking_id, trek_name, region, revenue_npr.
# Hint: completed.sort_values("revenue_npr", ascending=False).head(5)
top5 = (
    completed.sort_values("revenue_npr", ascending=False)
    [["booking_id", "trek_name", "region", "revenue_npr"]]
    .head(5)
)
print("\nTODO 5 top5:")
print(top5)

# TODO 6: Completed bookings and revenue by trek year.
# Hint: completed["trek_start_date"] = pd.to_datetime(completed["trek_start_date"])
#       completed["trek_year"] = completed["trek_start_date"].dt.year
completed["trek_start_date"] = pd.to_datetime(completed["trek_start_date"])
completed["trek_year"] = completed["trek_start_date"].dt.year

by_year = (
    completed.groupby("trek_year")
    .agg(
        completed_bookings=("booking_id", "count"),
        total_revenue=("revenue_npr", "sum"),
    )
    .sort_index()
)
print("\nTODO 6 by_year:")
print(by_year)
