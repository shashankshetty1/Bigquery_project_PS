from google.cloud import bigquery
import pandas as pd

# -------------------------
# Run BigQuery Query
# -------------------------

client = bigquery.Client(project="us-eng-vna-conopsocc-dev")

query = """
SELECT 
    REGION,
    ROUND(SUM(ACTUAL),1) AS ACTUAL
FROM `us-eng-vna-conopsocc-dev.conops_occ_dashboard.BO_MWT_BIOSOLID_CHEMICAL_SPEND_KPI_V1`
WHERE COMPANY IN (
    'B007','B008','B012','B016','B017','B021',
    'F450','F453','G007','G008','G012','G016',
    'G017','G026','G028','X008',
    'F451','F455','F479','F454'
)
AND KPI_CATEGORY = "Chemicals"
AND YEAR = 2025
GROUP BY REGION
ORDER BY REGION
"""

df_bq = client.query(query).to_dataframe(create_bqstorage_client=False)

df_bq["ACTUAL"] = df_bq["ACTUAL"].astype(float)

print("\nBigQuery Result")
print(df_bq)

# -------------------------
# Read CSV Pivot File
# -------------------------

df_csv = pd.read_csv("ChemicalMFR.csv", skiprows=1)

df_csv.columns = ["REGION","ACTUAL"]

# Remove Total row
df_csv = df_csv[df_csv["REGION"] != "Total"]

# Convert numeric
df_csv["ACTUAL"] = pd.to_numeric(df_csv["ACTUAL"])

print("\nCSV Result")
print(df_csv)

# -------------------------
# Compare Results
# -------------------------

comparison = pd.merge(
    df_bq,
    df_csv,
    on="REGION",
    how="outer",
    suffixes=("_BQ","_CSV")
)

comparison["DIFFERENCE"] = comparison["ACTUAL_BQ"] - comparison["ACTUAL_CSV"]

print("\nComparison")
print(comparison)

# Save result file
comparison.to_csv("validation_result.csv", index=False)

mismatch = comparison[comparison["DIFFERENCE"] != 0]

if mismatch.empty:
    print("\nValidation PASSED")
else:
    print("\nValidation FAILED")
    print(mismatch)