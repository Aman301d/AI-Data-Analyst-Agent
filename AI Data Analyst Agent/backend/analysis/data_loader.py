import pandas as pd

# Load the CSV dataset
df = pd.read_csv("data/sales.csv")

# Display first 5 rows
print("\nFIRST 5 ROWS:")
print(df.head())

# Display dataset dimensions
print("\nDATASET SHAPE:")
print(df.shape)

# Display column information
print("\nDATASET INFORMATION:")
df.info()

# Display statistical summary
print("\nSTATISTICAL SUMMARY:")
print(df.describe())

# Display missing values
print("\nMISSING VALUES:")
print(df.isnull().sum())
