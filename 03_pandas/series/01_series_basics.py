"""
Pandas Series: Basics
=====================
One-dimensional labeled array for indexed data.
"""

import pandas as pd
import numpy as np

# =============================================================================
# 1. CREATING SERIES
# =============================================================================

print("=== Creating Series ===\n")

# From list
production = pd.Series([500, 520, 480, 510, 495])
print("Production Series:")
print(production)

# With custom index
days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri']
daily_production = pd.Series([500, 520, 480, 510, 495], index=days)
print("\nWith custom index:")
print(daily_production)

# From dictionary
inventory = pd.Series({
    'Degreaser': 500,
    'Sanitizer': 300,
    'Floor Cleaner': 750,
    'Glass Cleaner': 200
})
print("\nFrom dictionary:")
print(inventory)

# =============================================================================
# 2. SERIES ATTRIBUTES
# =============================================================================

print("\n=== Series Attributes ===\n")

print(f"Values: {daily_production.values}")
print(f"Index: {daily_production.index.tolist()}")
print(f"Name: {daily_production.name}")
print(f"Dtype: {daily_production.dtype}")
print(f"Size: {daily_production.size}")

# Adding name
daily_production.name = 'Units Produced'
daily_production.index.name = 'Day'
print(f"\nNamed Series:\n{daily_production}")

# =============================================================================
# 3. ACCESSING DATA
# =============================================================================

print("\n=== Accessing Data ===\n")

# By label
print(f"Monday production: {daily_production['Mon']}")
print(f"Multiple days: \n{daily_production[['Mon', 'Wed', 'Fri']]}")

# By position
print(f"\nFirst value: {daily_production.iloc[0]}")
print(f"Last value: {daily_production.iloc[-1]}")
print(f"First 3: \n{daily_production.iloc[:3]}")

# Using .loc (label-based)
print(f"\nTue to Thu:\n{daily_production.loc['Tue':'Thu']}")

# =============================================================================
# 4. BASIC OPERATIONS
# =============================================================================

print("\n=== Basic Operations ===\n")

prices = pd.Series({
    'Degreaser': 24.99,
    'Sanitizer': 19.50,
    'Floor Cleaner': 15.75,
    'Glass Cleaner': 12.99
})

quantities = pd.Series({
    'Degreaser': 100,
    'Sanitizer': 150,
    'Floor Cleaner': 200,
    'Glass Cleaner': 75
})

print("Prices:")
print(prices)
print("\nQuantities:")
print(quantities)

# Arithmetic operations
revenue = prices * quantities
print("\nRevenue (prices × quantities):")
print(revenue)

# Scalar operations
discounted = prices * 0.9
print("\n10% Discount:")
print(discounted)

# =============================================================================
# 5. STATISTICAL METHODS
# =============================================================================

print("\n=== Statistical Methods ===\n")

production = pd.Series([485, 520, 495, 510, 478, 530, 505])
print(f"Production: {production.values}")

print(f"\nSum: {production.sum()}")
print(f"Mean: {production.mean():.2f}")
print(f"Median: {production.median()}")
print(f"Std Dev: {production.std():.2f}")
print(f"Min: {production.min()}")
print(f"Max: {production.max()}")
print(f"Count: {production.count()}")

# All at once with describe()
print(f"\nDescribe:\n{production.describe()}")

# =============================================================================
# 6. BOOLEAN FILTERING
# =============================================================================

print("\n=== Boolean Filtering ===\n")

ph_readings = pd.Series([7.0, 6.5, 7.3, 6.2, 7.1, 7.8, 6.9],
                        index=['B1', 'B2', 'B3', 'B4', 'B5', 'B6', 'B7'])

print("pH Readings:")
print(ph_readings)

# Filter by condition
in_spec = ph_readings[(ph_readings >= 6.5) & (ph_readings <= 7.5)]
print(f"\nIn spec (6.5-7.5):\n{in_spec}")

out_of_spec = ph_readings[(ph_readings < 6.5) | (ph_readings > 7.5)]
print(f"\nOut of spec:\n{out_of_spec}")

# Boolean Series
is_acceptable = (ph_readings >= 6.5) & (ph_readings <= 7.5)
print(f"\nAcceptable (boolean):\n{is_acceptable}")
print(f"Count acceptable: {is_acceptable.sum()}")

# =============================================================================
# 7. HANDLING MISSING DATA
# =============================================================================

print("\n=== Handling Missing Data ===\n")

# Series with missing values
data = pd.Series([100, np.nan, 150, None, 200, np.nan, 175])
print(f"Data with missing:\n{data}")

print(f"\nIs null:\n{data.isnull()}")
print(f"Count missing: {data.isnull().sum()}")
print(f"Count non-missing: {data.notna().sum()}")

# Drop missing
clean = data.dropna()
print(f"\nAfter dropna:\n{clean}")

# Fill missing
filled_zero = data.fillna(0)
print(f"\nFilled with 0:\n{filled_zero}")

filled_mean = data.fillna(data.mean())
print(f"\nFilled with mean:\n{filled_mean}")

# =============================================================================
# 8. SORTING
# =============================================================================

print("\n=== Sorting ===\n")

inventory = pd.Series({
    'Degreaser': 500,
    'Sanitizer': 300,
    'Floor Cleaner': 750,
    'Glass Cleaner': 200,
    'Disinfectant': 450
})

print("Original:")
print(inventory)

# Sort by values
print("\nSorted by value (ascending):")
print(inventory.sort_values())

print("\nSorted by value (descending):")
print(inventory.sort_values(ascending=False))

# Sort by index
print("\nSorted by index:")
print(inventory.sort_index())

# =============================================================================
# 9. VALUE COUNTS AND UNIQUE
# =============================================================================

print("\n=== Value Counts ===\n")

quality_grades = pd.Series(['A', 'B', 'A', 'A', 'C', 'B', 'A', 'B', 'A', 'C'])
print(f"Quality grades: {quality_grades.values}")

print(f"\nValue counts:\n{quality_grades.value_counts()}")
print(f"\nUnique values: {quality_grades.unique()}")
print(f"Number of unique: {quality_grades.nunique()}")

# =============================================================================
# 10. PRACTICAL EXAMPLE: QUALITY TRACKING
# =============================================================================

print("\n=== Quality Tracking Example ===\n")

# pH readings over a week
ph_data = pd.Series(
    [7.0, 7.2, 6.9, 7.1, 7.3, 6.8, 7.0, 7.4, 6.7, 7.1,
     7.2, 6.9, 7.0, 7.1, 6.8, 7.2, 7.0, 7.3, 6.9, 7.1],
    name='pH'
)

# Quality report
print("Quality Report: pH Measurements")
print("=" * 40)
print(f"Samples: {ph_data.count()}")
print(f"Mean: {ph_data.mean():.3f}")
print(f"Std Dev: {ph_data.std():.3f}")
print(f"Range: {ph_data.min():.2f} - {ph_data.max():.2f}")

# Specification limits
lsl, usl = 6.5, 7.5

in_spec = (ph_data >= lsl) & (ph_data <= usl)
print(f"\nSpecification: {lsl} - {usl}")
print(f"In spec: {in_spec.sum()} ({in_spec.mean()*100:.1f}%)")
print(f"Out of spec: {(~in_spec).sum()}")

# Flag readings
if ph_data.min() < lsl or ph_data.max() > usl:
    print("\n⚠ WARNING: Out-of-spec readings detected!")
    print(f"  Below LSL: {(ph_data < lsl).sum()}")
    print(f"  Above USL: {(ph_data > usl).sum()}")

# =============================================================================
# 11. EXERCISES
# =============================================================================

"""
Exercise 1: Create Production Series
- Daily production for 2 weeks (10 working days)
- Index with dates
- Calculate mean, std, min, max
- Find days above average

Exercise 2: Inventory Analysis
- Create inventory Series with product names as index
- Calculate total value (with prices Series)
- Find products below reorder point
- Sort by quantity

Exercise 3: Quality Metrics
- pH readings for 50 batches
- Calculate statistics
- Identify batches outside 6.5-7.5 range
- Calculate process capability metrics
"""

# Your code here:
# ...
