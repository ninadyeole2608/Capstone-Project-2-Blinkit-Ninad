
import pandas as pd

# Raw file name
RAW_FILE = "orders_raw.csv"


def clean(raw, stores):
    # Remove exact duplicate rows
    data = raw.drop_duplicates().copy()

    # Remove test customer records
    data = data[data["customer_id"] != "test_01"].copy()

    # Use the store mapping as the source of city and cluster
    data = data.drop(columns=["city"])
    data = data.merge(
        stores[["store_id", "city", "cluster"]],
        on="store_id",
        how="left"
    )

    return data


def check(raw, cleaned):
    raw_rows = len(raw)
    after_duplicates = raw.drop_duplicates()
    duplicates_removed = raw_rows - len(after_duplicates)
    test_removed = (after_duplicates["customer_id"] == "test_01").sum()

    cancelled = (cleaned["status"] == "cancelled").sum()
    delivered = (cleaned["status"] == "delivered").sum()

    print("\nDATA RECONCILIATION")
    print("-------------------")
    print("Raw rows:", raw_rows)
    print("Exact duplicates removed:", duplicates_removed)
    print("Test records removed:", test_removed)
    print("Clean rows:", len(cleaned))
    print("Cancelled orders:", cancelled)
    print("Delivered orders:", delivered)


def summarize(cleaned):
    delivered = cleaned[
        cleaned["status"] == "delivered"
    ].copy()

    delivered["on_time"] = (
        delivered["delivery_minutes"] <= 10
    )

    overall = delivered["on_time"].mean() * 100

    print("\nOVERALL SLA COMPLIANCE")
    print("----------------------")
    print(f"{overall:.2f}%")

    print("\nCITY-WISE SLA COMPLIANCE")
    print("------------------------")

    city_summary = delivered.groupby("city").agg(
        total_orders=("order_id", "count"),
        on_time_orders=("on_time", "sum")
    )

    city_summary["sla_compliance"] = (
        city_summary["on_time_orders"] /
        city_summary["total_orders"] * 100
    )

    print(city_summary.round(2))

    print("\nWORST-PERFORMING CLUSTER")
    print("------------------------")

    cluster_summary = delivered.groupby(
        ["city", "cluster"]
    ).agg(
        total_orders=("order_id", "count"),
        on_time_orders=("on_time", "sum")
    )

    cluster_summary["sla_compliance"] = (
        cluster_summary["on_time_orders"] /
        cluster_summary["total_orders"] * 100
    )

    print(cluster_summary.sort_values(
        "sla_compliance"
    ).head(1).round(2))


if __name__ == "__main__":
    raw = pd.read_csv(RAW_FILE)
    stores = pd.read_csv("dark_stores.csv")

    cleaned = clean(raw, stores)

    cleaned.to_csv("orders_clean.csv", index=False)

    check(raw, cleaned)
    summarize(cleaned)
