import pandas as pd
import numpy as np
# 1. Read original dataset
df = pd.read_csv("Supply_Chain_Shipment_Sample_600.csv")
# 2. Remove duplicate rows
df = df.drop_duplicates()
# 3. Handle missing Shipment Mode
df["Shipment Mode"] = df["Shipment Mode"].fillna("Unknown")
# 4. Convert Weight to numeric
df["Weight (Kilograms)"] = pd.to_numeric(
    df["Weight (Kilograms)"], errors="coerce"
)
# 5. Convert Freight Cost to numeric
df["Freight Cost (USD)"] = pd.to_numeric(
    df["Freight Cost (USD)"], errors="coerce"
)
# 6. Fill missing Insurance with median
insurance_median = df["Line Item Insurance (USD)"].median()
df["Line Item Insurance (USD)"] = (
    df["Line Item Insurance (USD)"].fillna(insurance_median)
)
# 7. Convert date columns
df["Scheduled Delivery Date"] = pd.to_datetime(
    df["Scheduled Delivery Date"], errors="coerce"
)
df["Delivered to Client Date"] = pd.to_datetime(
    df["Delivered to Client Date"], errors="coerce"
)
# 8. Create Delivery Status
df["Delivery Status"] = np.where(
    df["Delivered to Client Date"] < df["Scheduled Delivery Date"],
"Early Delivery",
"On or After Scheduled Date"
)
# 9. Detect possible outliers using IQR
for column in ["Weight (Kilograms)", "Freight Cost (USD)"]:
    Q1 = df[column].quantile(0.25)
Q3 = df[column].quantile(0.75)
IQR = Q3 - Q1
df[column + " Outlier"] = (
(df[column] < Q1 - 1.5 * IQR) |
(df[column] > Q3 + 1.5 * IQR)
)
# 10. Save cleaned dataset
df.to_csv("Supply_Chain_Python_Cleaned.csv", index=False)
# 11. Display final results
print("Cleaning Completed Successfully!")
print("Final Dataset Shape:", df.shape)
print("\nMissing Values After Cleaning:")
print(df.isnull().sum())
print("\nDuplicate Rows:", df.duplicated().sum())
print("\nInsurance Median Used:", insurance_median)
print("\nCleaned file saved successfully!")