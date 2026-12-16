import pandas as pd

# Load the messy dataset
df = pd.read_csv("data/messy_sales.csv")

print("ORIGINAL DATASET:")
print(df)

# Step 1: Remove duplicate rows
df = df.drop_duplicates()

# Step 2: Convert numerical columns into numbers
numeric_columns = ["Sales", "Profit"]

for column in numeric_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")

# Step 3: Fill missing numerical values with column averages
for column in numeric_columns:
    df[column] = df[column].fillna(df[column].mean())

# Step 4: Remove rows with missing values in other columns
df = df.dropna()

print("\nCLEANED DATASET:")
print(df)

# Step 5: Display cleaning information
print("\nCLEANING SUMMARY:")
print("Remaining rows:", len(df))
print("Remaining columns:", len(df.columns))
print("\nMissing values:")
print(df.isnull().sum())
