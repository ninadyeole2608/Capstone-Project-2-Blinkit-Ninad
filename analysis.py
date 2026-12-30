
import pandas as pd
import numpy as np

# Load cleaned data
data = pd.read_csv("orders_clean.csv")
delivered = data[data["status"] == "delivered"].copy()

# Convert columns
delivered["order_ts"] = pd.to_datetime(delivered["order_ts"])
delivered["delivery_minutes"] = pd.to_numeric(
    delivered["delivery_minutes"]
)

delivered["on_time"] = delivered["delivery_minutes"] <= 10
delivered["late"] = delivered["delivery_minutes"] > 10

# --------------------------------------------------
# A3 - PANDAS BASELINE
# --------------------------------------------------

print("\nA3 - OVERALL COMPLIANCE")
print("Delivered orders:", len(delivered))
print("On-time orders:", delivered["on_time"].sum())
print("Overall compliance:",
      round(delivered["on_time"].mean() * 100, 2), "%")

print("\nA3 - CITY-WISE COMPLIANCE")

city_summary = delivered.groupby("city").agg(
    total_orders=("order_id", "count"),
    on_time_orders=("on_time", "sum")
)

city_summary["sla_compliance"] = (
    city_summary["on_time_orders"] /
    city_summary["total_orders"] * 100
)

print(city_summary.round(2))


# --------------------------------------------------
# B1 - DAY-PART ANALYSIS
# --------------------------------------------------

delivered["hour"] = delivered["order_ts"].dt.hour

conditions = [
    delivered["hour"].between(7, 10),
    delivered["hour"].between(11, 14),
    delivered["hour"].between(15, 18),
    delivered["hour"].between(19, 21),
    delivered["hour"].between(22, 23)
]

choices = ["Morning", "Midday", "Afternoon", "Evening", "Night"]

delivered["day_part"] = np.select(
    conditions, choices, default="Other"
)

daypart_results = delivered.groupby("day_part").agg(
    total_orders=("order_id", "count"),
    late_orders=("late", "sum")
).reset_index()

daypart_results["sla_compliance"] = (
    1 - daypart_results["late_orders"] /
    daypart_results["total_orders"]
) * 100

print("\nB1 - DAY-PART RESULTS")
print(daypart_results.round(2))


# --------------------------------------------------
# B3 - CATEGORY ANALYSIS
# --------------------------------------------------

category_results = delivered.groupby("category").agg(
    total_orders=("order_id", "count"),
    on_time_orders=("on_time", "sum")
).reset_index()

category_results["sla_compliance"] = (
    category_results["on_time_orders"] /
    category_results["total_orders"] * 100
)

print("\nB3 - CATEGORY RESULTS")
print(category_results.sort_values(
    "sla_compliance"
).round(2))

city_category = delivered.groupby(
    ["city", "category"]
).agg(
    total_orders=("order_id", "count"),
    late_orders=("late", "sum")
).reset_index()

city_category["sla_compliance"] = (
    1 - city_category["late_orders"] /
    city_category["total_orders"]
) * 100

print("\nB3 - CITY X CATEGORY")
print(city_category.round(2))


# --------------------------------------------------
# B4 - TOP BOTTLENECKS
# --------------------------------------------------

overall_late_rate = delivered["late"].mean()

def add_excess(df):
    df = df.copy()
    df["excess_late_orders"] = (
        df["late_orders"] -
        df["total_orders"] * overall_late_rate
    )
    return df

daypart_b4 = add_excess(
    daypart_results.assign(
        late_orders=daypart_results["late_orders"]
    )
)

cluster_results = delivered.groupby(
    ["city", "cluster"]
).agg(
    total_orders=("order_id", "count"),
    late_orders=("late", "sum")
).reset_index()

cluster_results["sla_compliance"] = (
    1 - cluster_results["late_orders"] /
    cluster_results["total_orders"]
) * 100

cluster_b4 = add_excess(cluster_results)

category_b4 = add_excess(city_category)

top_three = pd.concat([
    daypart_b4.nlargest(1, "excess_late_orders").assign(
        family="Day-part",
        segment=lambda x: x["day_part"]
    )[["family", "segment", "total_orders",
       "sla_compliance", "excess_late_orders"]],

    cluster_b4.nlargest(1, "excess_late_orders").assign(
        family="Cluster",
        segment=lambda x: x["city"] + " - " + x["cluster"]
    )[["family", "segment", "total_orders",
       "sla_compliance", "excess_late_orders"]],

    category_b4.nlargest(1, "excess_late_orders").assign(
        family="City x Category",
        segment=lambda x: x["city"] + " - " + x["category"]
    )[["family", "segment", "total_orders",
       "sla_compliance", "excess_late_orders"]]
], ignore_index=True)

top_three = top_three.sort_values(
    "excess_late_orders", ascending=False
)

print("\nB4 - TOP THREE BOTTLENECKS")
print(top_three.round(2))


# --------------------------------------------------
# B5 - CONFIDENCE INTERVALS
# --------------------------------------------------

def calculate_ci(segment, comparison, label):
    segment = segment.dropna()
    comparison = comparison.dropna()

    n1, n2 = len(segment), len(comparison)

    gap = segment.mean() - comparison.mean()

    se = np.sqrt(
        segment.var(ddof=1) / n1 +
        comparison.var(ddof=1) / n2
    )

    lower = gap - 1.96 * se
    upper = gap + 1.96 * se

    return {
        "comparison": label,
        "segment_n": n1,
        "comparison_n": n2,
        "mean_gap": round(gap, 2),
        "CI_lower": round(lower, 2),
        "CI_upper": round(upper, 2),
        "includes_zero": lower <= 0 <= upper
    }


ci_results = []

ci_results.append(calculate_ci(
    delivered.loc[
        delivered["day_part"] == "Evening", "delivery_minutes"
    ],
    delivered.loc[
        delivered["day_part"] != "Evening", "delivery_minutes"
    ],
    "Evening vs other day-parts"
))

ci_results.append(calculate_ci(
    delivered.loc[
        (delivered["city"] == "Bengaluru") &
        (delivered["cluster"] == "Whitefield"),
        "delivery_minutes"
    ],
    delivered.loc[
        ~((delivered["city"] == "Bengaluru") &
          (delivered["cluster"] == "Whitefield")),
        "delivery_minutes"
    ],
    "Whitefield vs other clusters"
))

ci_results.append(calculate_ci(
    delivered.loc[
        (delivered["city"] == "Mumbai") &
        (delivered["category"] == "Fruits & Vegetables"),
        "delivery_minutes"
    ],
    delivered.loc[
        (delivered["city"] == "Mumbai") &
        (delivered["category"] != "Fruits & Vegetables"),
        "delivery_minutes"
    ],
    "Mumbai F&V vs other Mumbai categories"
))

ci_results.append(calculate_ci(
    delivered.loc[
        delivered["category"] == "Ice Cream & Frozen",
        "delivery_minutes"
    ],
    delivered.loc[
        delivered["category"] == "Grocery & Staples",
        "delivery_minutes"
    ],
    "Ice Cream vs Grocery - all hours"
))

non_evening = delivered[
    delivered["day_part"] != "Evening"
]

ci_results.append(calculate_ci(
    non_evening.loc[
        non_evening["category"] == "Ice Cream & Frozen",
        "delivery_minutes"
    ],
    non_evening.loc[
        non_evening["category"] == "Grocery & Staples",
        "delivery_minutes"
    ],
    "Ice Cream vs Grocery - outside Evening"
))

print("\nB5 - CONFIDENCE INTERVALS")
print(pd.DataFrame(ci_results))


# --------------------------------------------------
# E3 - WEEKLY EVENING TREND
# --------------------------------------------------

delivered["date"] = delivered["order_ts"].dt.date

def get_week(d):
    if d <= pd.Timestamp("2026-11-08").date():
        return "Week 1"
    elif d <= pd.Timestamp("2026-11-15").date():
        return "Week 2"
    elif d <= pd.Timestamp("2026-11-22").date():
        return "Week 3"
    return "Week 4"

delivered["week"] = delivered["date"].apply(get_week)

delivered["period"] = np.where(
    delivered["hour"].between(19, 21),
    "Evening",
    "Outside Evening"
)

weekly_trend = delivered.groupby(
    ["week", "period"]
).agg(
    total_orders=("order_id", "count"),
    on_time_orders=("on_time", "sum")
).reset_index()

weekly_trend["period_share"] = (
    weekly_trend["total_orders"] /
    weekly_trend.groupby("week")["total_orders"].transform("sum")
) * 100

weekly_trend["sla_compliance"] = (
    weekly_trend["on_time_orders"] /
    weekly_trend["total_orders"]
) * 100

print("\nE3 - WEEKLY EVENING TREND")
print(weekly_trend.round(2))
