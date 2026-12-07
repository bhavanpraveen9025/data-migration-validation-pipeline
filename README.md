# Enterprise Data Migration & Schema Validation Pipeline

An automated Python and SQL data quality validation script designed to verify data integrity during legacy-to-target database migrations.

## Tech Stack
- **Language:** Python 3
- **Libraries:** `pandas`, `sqlite3`, `hashlib`
- **Database:** SQLite (`validated_migration.db`)

## What It Checks
- **Schema Alignment:** Verifies column names and structure match between source (`legacy_customers.csv`) and target (`target_customers.csv`) datasets.
- **Row-Count Reconciliation:** Compares source and target record counts to detect dropped or extra records.
- **Primary Key Integrity:** Identifies missing primary keys (`customer_id`) during migration.
- **Null Anomaly Detection:** Flags missing or empty values in target columns.
- **Row-Level MD5 Checksums:** Generates MD5 hashes across row fields to detect silent data changes or mismatches.
- **Database Loading:** Writes the target records into a SQLite table (`customers_clean`) after validation checks run.

## Project Structure
```text
data-migration-validation-pipeline/
├── validate_migration.py   # Main data validation and SQLite load script
├── legacy_customers.csv    # Sample source dataset generated on run
├── target_customers.csv    # Sample target dataset with simulated discrepancies
├── validated_migration.db  # SQLite database created on run
└── README.md               # Project documentation
```

## How to Run
1. Install `pandas`:
   ```bash
   python -m pip install pandas
   ```
2. Run the script from the project folder:
   ```bash
   python validate_migration.py
   ```

## Sample Output
```text
=== DATA MIGRATION VALIDATION REPORT ===
Schema Match:        True
Legacy Row Count:    5
Target Row Count:    4
Missing IDs:         [105]
Null Value Columns:  {'full_name': 1, 'email': 1}
Checksum Mismatches: [102, 104]
```

## Notes
- In the sample run, `customer_id` `104` has missing `full_name` and `email` fields, which both triggers the null check and changes its row checksum compared to the legacy record.
- `customer_id` `102` has a modified `account_balance`, which is caught by the row-level checksum comparison.
