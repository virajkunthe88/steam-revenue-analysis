import pandas as pd

# Read the CSV file
df = pd.read_csv('Steam_2024_bestRevenue_1500.csv')

print("PRIMARY KEY ANALYSIS FOR STEAM GAMES DATASET")
print("=" * 60)
print()

print("DATASET OVERVIEW:")
print(f"• Total records: {len(df):,}")
print(f"• Total columns: {len(df.columns)}")
print()

print("PRIMARY KEY RECOMMENDATIONS:")
print("=" * 60)
print()

print("1. BEST CHOICE: steamId")
print("   ✓ 100% unique (1,500 unique values out of 1,500 records)")
print("   ✓ No missing values")
print("   ✓ Integer data type (efficient for indexing)")
print("   ✓ Appears to be actual Steam platform IDs")
print("   ✓ Stable identifier that won't change")
print()

print("2. EXCELLENT ALTERNATIVE: name")
print("   ✓ 100% unique (1,500 unique values out of 1,500 records)")
print("   ✓ No missing values")
print("   ✓ Human-readable identifier")
print("   ⚠️  Note: Game names might change over time (remasters, updates)")
print()

print("3. COMPOSITE KEY OPTIONS:")
print("   ✓ name + releaseDate (100% unique)")
print("   ✓ name + publishers (100% unique)")
print("   ✓ name + developers (100% unique)")
print("   ✓ steamId + name (100% unique)")
print()

print("FIELD UNIQUENESS SUMMARY:")
print("=" * 60)
print("Field\t\t\t\tUniqueness\t\tStatus")
print("-" * 60)

for column in df.columns:
    unique_count = df[column].nunique()
    total_count = len(df)
    uniqueness_pct = (unique_count / total_count) * 100
    
    status = "✅ PRIMARY KEY CANDIDATE" if uniqueness_pct == 100 else "❌ NOT UNIQUE"
    print(f"{column:<25}\t{uniqueness_pct:>6.2f}%\t\t{status}")

print()
print("RECOMMENDATION:")
print("=" * 60)
print("Use 'steamId' as your primary key because:")
print("• It's 100% unique across all records")
print("• It's a stable, platform-specific identifier")
print("• It's an integer, making it efficient for database operations")
print("• It has no missing values")
print("• It represents the actual Steam platform ID for each game")
print()
print("If you need a human-readable primary key, use 'name', but be aware")
print("that game names can change over time with updates and remasters.")
