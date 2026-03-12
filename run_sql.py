# import duckdb

# # Read SQL file
# with open("query.sql") as f:
#     sql = f.read()

# # Split queries by ;
# queries = sql.split(";")

# # Run each query
# for i, query in enumerate(queries):
#     query = query.strip()

#     if query:
#         print(f"\nRunning Query {i+1}:\n{query}\n")

#         result = duckdb.query(query).to_df()

#         print(result)

import pandas as pd

df = pd.read_excel("MFRJan2026.xlsb", engine="pyxlsb")

df.to_csv("MFRJan2026.csv", index=False)
        