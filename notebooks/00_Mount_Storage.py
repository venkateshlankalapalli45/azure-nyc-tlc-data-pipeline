# Databricks notebook source
# Configure ADLS access directly â€” no mounting needed
spark.conf.set(
    "fs.azure.account.key.azureadls45.dfs.core.windows.net",
    "YOUR_AZURE_STORAGE_ACCOUNT_KEY"
)
print("ADLS access configured successfully!")

# COMMAND ----------

# Test â€” list files in bronze container
files = dbutils.fs.ls("abfss://bronze@azureadls45.dfs.core.windows.net/")
for f in files:
    print(f.path)