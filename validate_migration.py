import hashlib
import sqlite3
import pandas as pd


def generate_sample_data():
    """Creates sample legacy and target CSV files with intentional discrepancies."""
    legacy_df = pd.DataFrame({
        "customer_id": [101, 102, 103, 104, 105],
        "full_name": ["Alice Smith", "Bob Jones", "Charlie Brown", "Diana Prince", "Evan Wright"],
        "email": ["alice@example.com", "bob@example.com", "charlie@example.com", "diana@example.com", "evan@example.com"],
        "account_balance": [1500.50, 2300.00, 450.75, 8900.20, 120.00],
    })

    # Target dataset simulates a migration with:
    # - 1 missing record (customer_id 105)
    # - 1 modified balance (customer_id 102)
    # - 1 null email (customer_id 104)
    target_df = pd.DataFrame({
        "customer_id": [101, 102, 103, 104],
        "full_name": ["Alice Smith", "Bob Jones", "Charlie Brown", None],
        "email": ["alice@example.com", "bob@example.com", "charlie@example.com", None],
        "account_balance": [1500.50, 2350.00, 450.75, 8900.20],
    })

    legacy_df.to_csv("legacy_customers.csv", index=False)
    target_df.to_csv("target_customers.csv", index=False)


def row_checksum(row):
    """Generates an MD5 checksum across all column values in a row."""
    raw = "|".join(str(val).strip() for val in row)
    return hashlib.md5(raw.encode("utf-8")).hexdigest()


def run_validation():
    legacy = pd.read_csv("legacy_customers.csv")
    target = pd.read_csv("target_customers.csv")

    # 1. Schema & Column Validation
    schema_match = list(legacy.columns) == list(target.columns)

    # 2. Row Count Reconciliation
    legacy_count = len(legacy)
    target_count = len(target)

    # 3. Missing Primary Keys
    missing_ids = set(legacy["customer_id"]) - set(target["customer_id"])

    # 4. Null Value Audit
    null_counts = target.isnull().sum()
    null_issues = null_counts[null_counts > 0].to_dict()

    # 5. Row-Level Checksum Comparison
    legacy["checksum"] = legacy.apply(row_checksum, axis=1)
    target["checksum"] = target.apply(row_checksum, axis=1)

    merged = pd.merge(
        legacy[["customer_id", "checksum"]],
        target[["customer_id", "checksum"]],
        on="customer_id",
        how="inner",
        suffixes=("_legacy", "_target"),
    )
    mismatched_rows = merged[merged["checksum_legacy"] != merged["checksum_target"]]

    # 6. Load Validated Target Data into SQLite
    conn = sqlite3.connect("validated_migration.db")
    target.drop(columns=["checksum"]).to_sql("customers_clean", conn, if_exists="replace", index=False)
    conn.close()

    # Print Audit Report
    print("=== DATA MIGRATION VALIDATION REPORT ===")
    print(f"Schema Match:       {schema_match}")
    print(f"Legacy Row Count:   {legacy_count}")
    print(f"Target Row Count:   {target_count}")
    print(f"Missing IDs:        {sorted(list(missing_ids))}")
    print(f"Null Value Columns: {null_issues}")
    print(f"Checksum Mismatches:{mismatched_rows['customer_id'].tolist()}")


if __name__ == "__main__":
    generate_sample_data()
    run_validation()