# Enterprise Data Migration & Schema Validation Pipeline

An automated Python and SQL data quality validation script designed to verify data integrity during legacy-to-target database migrations.

## What It Checks
- **Schema Alignment:** Verifies column names and structure match between source (`legacy_customers.csv`) and target (`target_customers.csv`) datasets.
- **Row-Count Reconciliation:** Compares source and target record counts to detect dropped records.
- **Primary Key Integrity:** Identifies missing primary keys (`customer_id`) during migration.
- **Null Anomaly Detection:** Flags unexpected `NULL` values in critical target columns.
- **Row-Level MD5 Checksums:** Generates MD5 hashes across every row to catch silent data truncation or value mismatches.
- **Database Loading:** Loads the verified dataset into a relational SQLite database (`validated_migration.db`).

## How to Run
1. Install dependencies:
   ```bash
   python -m pip install pandas
