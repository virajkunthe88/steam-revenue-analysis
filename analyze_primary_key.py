import pandas as pd
import numpy as np

# Read the CSV file
df = pd.read_csv('Steam_2024_bestRevenue_1500.csv')

print("Dataset Overview:")
print(f"Total rows: {len(df)}")
print(f"Total columns: {len(df.columns)}")
print("\nColumns:", list(df.columns))
print("\n" + "="*80)

# Check for missing values
print("\nMissing Values Analysis:")
missing_values = df.isnull().sum()
print(missing_values)
print("\n" + "="*80)

# Check uniqueness of each field
print("\nUniqueness Analysis:")
print("Field\t\t\tUnique Values\t\tDuplicates\t\tUniqueness %")
print("-" * 80)

for column in df.columns:
    unique_count = df[column].nunique()
    total_count = len(df)
    duplicates = total_count - unique_count
    uniqueness_pct = (unique_count / total_count) * 100
    
    print(f"{column:<20}\t{unique_count:<15}\t{duplicates:<15}\t{uniqueness_pct:.2f}%")

print("\n" + "="*80)

# Check for exact duplicates in the entire dataset
print("\nExact Duplicate Rows:")
exact_duplicates = df.duplicated().sum()
print(f"Exact duplicate rows: {exact_duplicates}")

# Check for potential composite keys
print("\n" + "="*80)
print("Composite Key Analysis:")

# Check combinations of fields
key_combinations = [
    ['name', 'releaseDate'],
    ['name', 'publishers'],
    ['name', 'developers'],
    ['steamId', 'name'],
    ['steamId', 'releaseDate']
]

for combo in key_combinations:
    combo_unique = df[combo].drop_duplicates().shape[0]
    total_rows = len(df)
    uniqueness_pct = (combo_unique / total_rows) * 100
    print(f"{' + '.join(combo):<25}\t{combo_unique:<15}\t{uniqueness_pct:.2f}%")

print("\n" + "="*80)

# Examine some sample data to understand the steamId field
print("\nSample steamId values:")
print(df['steamId'].head(10).tolist())

print("\nSample name values:")
print(df['name'].head(10).tolist())

# Check if steamId contains actual Steam IDs or other data
print("\n" + "="*80)
print("steamId Field Analysis:")
steam_id_sample = df['steamId'].sample(n=10)
print("Random sample of steamId values:")
for idx, value in steam_id_sample.items():
    print(f"Row {idx}: {value}")

# Check data types
print("\n" + "="*80)
print("Data Types:")
print(df.dtypes)
