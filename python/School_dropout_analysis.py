
import pandas as pd

df = pd.read_csv(
    r"C:\Public Policy\PROJECTS\Python_School_Dropout\Dropout_UDISE.csv"
)

print(df.head())
print("Dataset shape:", df.shape)
print("Column names:", df.columns.tolist())

print("Missing values per column:")
print(df.isnull().sum())

print("Duplicate rows:", df.duplicated().sum())

df = df.drop(columns=["Sl. No."])

print("Updated dataset shape:", df.shape)
print("Updated columns:", df.columns.tolist())

# Compare dropout rates across years

df["Primary_Change"] = (
    df["Dropout Rate 2023-24 - Primary"]
    - df["Dropout Rate 2022-23 - Primary"]
)

df["Upper_Primary_Change"] = (
    df["Dropout Rate 2023-24 - Upper Primary"]
    - df["Dropout Rate 2022-23 - Upper Primary"]
)

df["Secondary_Change"] = (
    df["Dropout Rate 2023-24 - Secondary"]
    - df["Dropout Rate 2022-23 - Secondary"]
)

print("\nYear-on-year dropout rate changes:")
print(
    df[[
        "India/State/UT",
        "Primary_Change",
        "Upper_Primary_Change",
        "Secondary_Change"
    ]].head(10)
)

# Compare the biggest changes across all education levels

for column in [
    "Primary_Change",
    "Upper_Primary_Change",
    "Secondary_Change"
]:
    print(f"\nTop 5 increases: {column}")
    print(
        df[df["India/State/UT"] != "India"]
        .nlargest(5, column)[["India/State/UT", column]]
    )

    print(f"\nTop 5 decreases: {column}")
    print(
        df[df["India/State/UT"] != "India"]
        .nsmallest(5, column)[["India/State/UT", column]]
    )

# Average dropout rate change by education level

change_columns = [
    "Primary_Change",
    "Upper_Primary_Change",
    "Secondary_Change"
]

state_data = df[df["India/State/UT"] != "India"]

print("\nAverage change by education level:")
print(state_data[change_columns].mean().round(2))

# Load the gender dataset

gender_df = pd.read_csv(
    r"C:\Public Policy\PROJECTS\Python_School_Dropout\Gender_2023-2024.csv"
)

print("\nGender dataset preview:")
print(gender_df.head())

print("Dataset shape:", gender_df.shape)
print("Column names:", gender_df.columns.tolist())

# Clean and check the gender dataset

gender_df = gender_df.drop(columns=["Sl. No."])

print("\nGender dataset shape after cleaning:", gender_df.shape)

print("\nMissing values:")
print(gender_df.isnull().sum())

print("\nDuplicate rows:", gender_df.duplicated().sum())

# Calculate gender gaps in dropout rates

gender_df["Primary_Gender_Gap"] = (
    gender_df["Dropout Rate - Primary (1 to 5) - Boys"]
    - gender_df["Dropout Rate - Primary (1 to 5) - Girls"]
)

gender_df["Upper_Primary_Gender_Gap"] = (
    gender_df["Dropout Rate - Upper Primary (6-8) - Boys"]
    - gender_df["Dropout Rate - Upper Primary (6-8) - Girls"]
)

gender_df["Secondary_Gender_Gap"] = (
    gender_df["Dropout Rate - Secondary (9-10) - Boys"]
    - gender_df["Dropout Rate - Secondary (9-10) - Girls"]
)

print("\nGender gaps (Boys minus Girls):")
print(
    gender_df[[
        "India/State/UT",
        "Primary_Gender_Gap",
        "Upper_Primary_Gender_Gap",
        "Secondary_Gender_Gap"
    ]].head(10)
)


# Find the largest gender gaps by education level

for column in [
    "Primary_Gender_Gap",
    "Upper_Primary_Gender_Gap",
    "Secondary_Gender_Gap"
]:
    print(f"\nLargest gender gaps: {column}")
    print(
        gender_df[gender_df["India/State/UT"] != "India"]
        .nlargest(5, column)[["India/State/UT", column]]
    )

# Use NumPy to summarise secondary gender gaps

import numpy as np

secondary_gaps = gender_df.loc[
    gender_df["India/State/UT"] != "India",
    "Secondary_Gender_Gap"
]

print("\nSecondary gender gap statistics:")
print("Average:", round(np.mean(secondary_gaps), 2))
print("Median:", round(np.median(secondary_gaps), 2))
print("Minimum:", round(np.min(secondary_gaps), 2))
print("Maximum:", round(np.max(secondary_gaps), 2))




