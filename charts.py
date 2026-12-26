import pandas as pd
import matplotlib.pyplot as plt

# Same folder rule as Day 6: charts.py + cleaned_bookings.csv together.
df = pd.read_csv("cleaned_bookings.csv")
completed = df[df["status"] == "Completed"].copy()
print("Completed rows:", len(completed))  # expect 658

# TODO 1: Revenue by region (bar chart)
# Step 1: make the table first (Day 6 TODO 1 pattern, total_revenue only is fine)
# Step 2: draw it:
#   by_region["total_revenue"].plot(kind="bar")
#   plt.title("Completed revenue by region")
#   plt.xlabel("Region"); plt.ylabel("Revenue (NPR)")
#   plt.tight_layout(); plt.show()
by_region = (
    completed.groupby("region")
    .agg(total_revenue=("revenue_npr", "sum"))
    .sort_values("total_revenue", ascending=False)
)

by_region["total_revenue"].plot(kind="bar")
plt.title("Completed revenue by region")
plt.xlabel("Region")
plt.ylabel("Revenue (NPR)")
plt.tight_layout()
plt.show()
print("\nTODO 1 by_region:")
print(by_region)

# TODO 2: Revenue by booking_channel (bar chart)
# Same pattern, pile = booking_channel. Expect Instagram first.
by_channel = (
    completed.groupby("booking_channel")
    .agg(total_revenue=("revenue_npr", "sum"))
    .sort_values("total_revenue", ascending=False)
)

by_channel["total_revenue"].plot(kind="bar")
plt.title("Completed revenue by channel")
plt.xlabel("Booking Channel")
plt.ylabel("Revenue (NPR)")
plt.tight_layout()
plt.show()
print("\nTODO 2 by_channel:")
print(by_channel)

# TODO 3: Monthly revenue (line chart)
# Step 1: completed["trek_start_date"] = pd.to_datetime(completed["trek_start_date"])
# Step 2: completed["trek_month"] = completed["trek_start_date"].dt.to_period("M").astype(str)
#         (.dt.year gave the year in TODO 6; to_period("M") gives year-month like 2024-10)
# Step 3: groupby("trek_month"), sum revenue, sort_index() so months stay in time order
# Step 4: plot kind="line", marker="o", title/labels, plt.xticks(rotation=45), tight_layout, show
# Expect 24 rows, peak 2024-10 = 21057115.
completed["trek_start_date"] = pd.to_datetime(completed["trek_start_date"])
completed["trek_month"] = completed["trek_start_date"].dt.to_period("M").astype(str)

by_month = (
    completed.groupby("trek_month")
    .agg(total_revenue=("revenue_npr", "sum"))
    .sort_index()
)

by_month["total_revenue"].plot(kind="line", marker="o")
plt.title("Completed revenue by trek month")
plt.xlabel("Trek month")
plt.ylabel("Revenue (NPR)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
print("\nTODO 3 by_month:")
print(by_month)
