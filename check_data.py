
import pandas as pd

# Load dataset
df = pd.read_csv("data/attractions.csv")

# Display first 5 records
print("First 5 Attractions:")
print(df.head())

# Dataset information
print("\nDataset Information:")
print(df.info())

# Dataset shape
print("\nDataset Shape:")
print(df.shape)

# Missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Duplicate records
print("\nDuplicate Records:")
print(df.duplicated().sum())
