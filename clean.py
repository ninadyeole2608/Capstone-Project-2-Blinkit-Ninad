
import pandas as pd

def clean_data():

    # Load raw datasets
    orders = pd.read_csv("orders_raw.csv")
    stores = pd.read_csv("dark_stores.csv")

    # Step 1: Remove exact duplicate rows
    raw_rows = len(orders)
    orders = orders.drop_duplicates()
    duplicates_removed = raw_rows - len(orders)

    # Step 2: Remove test records
    before_test_removal = len(orders)
    orders = orders[orders["customer_id"] != "test_01"]
    test_records_removed = before_test_removal - len(orders)

    # Step 3: Merge with dark store data
    orders = orders.drop(columns=["city"])

    orders = orders.merge(
        stores[["store_id", "city", "cluster"]],
        on="store_id",
        how="left"
    )

    # Save cleaned dataset
    orders.to_csv("orders_clean.csv", index=False)

    # Reconciliation table
    reconciliation = pd.DataFrame({
        "Metric": [
            "Raw rows",
            "Duplicates removed",
            "Test records removed",
            "Clean rows",
            "Cancelled",
            "Delivered"
        ],
        "Count": [
            raw_rows,
            duplicates_removed,
            test_records_removed,
            len(orders),
            (orders["status"] == "cancelled").sum(),
            (orders["status"] == "delivered").sum()
        ]
    })

    print("\nDATA CLEANING RECONCILIATION")
    print(reconciliation.to_string(index=False))

    return orders

orders_clean = clean_data()
