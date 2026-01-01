"""
Pandas Data Cleaning
====================
Essential techniques for preparing industrial data for analysis.
"""

import pandas as pd
import numpy as np

# =============================================================================
# 1. HANDLING MISSING DATA
# =============================================================================

print("=== Handling Missing Data ===\n")

# Create sample data with missing values
data = {
    'batch_id': ['B001', 'B002', 'B003', 'B004', 'B005', 'B006'],
    'product': ['Degreaser', None, 'Cleaner', 'Degreaser', 'Sanitizer', 'Cleaner'],
    'quantity': [500, 300, np.nan, 520, 280, 450],
    'ph': [7.0, 7.2, 6.9, np.nan, 7.1, 7.0],
    'operator': ['John', 'Jane', 'John', 'Bob', None, 'Jane']
}
df = pd.DataFrame(data)

print("Original data with missing values:")
print(df)

# Detect missing values
print(f"\nMissing values per column:\n{df.isnull().sum()}")
print(f"\nTotal missing values: {df.isnull().sum().sum()}")

# Drop rows with any missing values
df_dropna = df.dropna()
print(f"\nAfter dropna():\n{df_dropna}")

# Drop rows where specific columns are missing
df_drop_subset = df.dropna(subset=['quantity', 'ph'])
print(f"\nDrop if quantity or ph missing:\n{df_drop_subset}")

# Fill missing values
df_filled = df.copy()
df_filled['product'].fillna('Unknown', inplace=True)
df_filled['quantity'].fillna(df_filled['quantity'].mean(), inplace=True)
df_filled['ph'].fillna(df_filled['ph'].median(), inplace=True)
df_filled['operator'].fillna('Not Assigned', inplace=True)
print(f"\nAfter filling missing values:\n{df_filled}")

# =============================================================================
# 2. REMOVING DUPLICATES
# =============================================================================

print("\n=== Removing Duplicates ===\n")

# Sample data with duplicates
data = {
    'batch_id': ['B001', 'B002', 'B001', 'B003', 'B002'],
    'product': ['Degreaser', 'Cleaner', 'Degreaser', 'Sanitizer', 'Cleaner'],
    'quantity': [500, 300, 500, 450, 300]
}
df = pd.DataFrame(data)

print("Data with duplicates:")
print(df)

# Check for duplicates
print(f"\nDuplicate rows: {df.duplicated().sum()}")
print(f"\nDuplicate batch_ids: {df['batch_id'].duplicated().sum()}")

# Remove duplicates
df_unique = df.drop_duplicates()
print(f"\nAfter drop_duplicates():\n{df_unique}")

# Keep last occurrence
df_last = df.drop_duplicates(subset=['batch_id'], keep='last')
print(f"\nKeep last occurrence by batch_id:\n{df_last}")

# =============================================================================
# 3. DATA TYPE CONVERSION
# =============================================================================

print("\n=== Data Type Conversion ===\n")

# Sample data with wrong types
data = {
    'batch_id': ['B001', 'B002', 'B003'],
    'date': ['2024-01-15', '2024-01-16', '2024-01-17'],
    'quantity': ['500', '300', '450'],
    'price': ['24.99', '19.50', '15.75'],
    'approved': ['True', 'False', 'True']
}
df = pd.DataFrame(data)

print("Original types:")
print(df.dtypes)

# Convert types
df['date'] = pd.to_datetime(df['date'])
df['quantity'] = df['quantity'].astype(int)
df['price'] = df['price'].astype(float)
df['approved'] = df['approved'].map({'True': True, 'False': False})

print("\nAfter conversion:")
print(df.dtypes)
print(f"\n{df}")

# =============================================================================
# 4. STRING CLEANING
# =============================================================================

print("\n=== String Cleaning ===\n")

# Messy string data
data = {
    'product': ['  Degreaser  ', 'SANITIZER', 'floor cleaner', '  Glass CLEANER'],
    'batch': ['b-001', 'B-002', 'b-003', 'B-004'],
    'notes': ['Good batch', 'Minor issues, fixed', 'N/A', '']
}
df = pd.DataFrame(data)

print("Original messy data:")
print(df)

# Clean strings
df['product'] = df['product'].str.strip()           # Remove whitespace
df['product'] = df['product'].str.title()           # Title case
df['batch'] = df['batch'].str.upper()               # Uppercase
df['notes'] = df['notes'].replace(['N/A', ''], np.nan)  # Replace empty/NA

print("\nCleaned data:")
print(df)

# String operations
print(f"\nProducts containing 'Cleaner': {df['product'].str.contains('Cleaner').sum()}")
print(f"Products starting with 'S': {df['product'].str.startswith('S').sum()}")

# =============================================================================
# 5. HANDLING OUTLIERS
# =============================================================================

print("\n=== Handling Outliers ===\n")

# Generate data with outliers
np.random.seed(42)
data = {
    'batch_id': [f'B{i:03d}' for i in range(1, 21)],
    'quantity': np.concatenate([np.random.normal(500, 20, 18), [100, 900]])  # 2 outliers
}
df = pd.DataFrame(data)

print("Data with outliers:")
print(f"Mean: {df['quantity'].mean():.2f}")
print(f"Std: {df['quantity'].std():.2f}")
print(f"Min: {df['quantity'].min():.2f}")
print(f"Max: {df['quantity'].max():.2f}")

# Detect outliers using IQR
Q1 = df['quantity'].quantile(0.25)
Q3 = df['quantity'].quantile(0.75)
IQR = Q3 - Q1
lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

outliers = df[(df['quantity'] < lower_bound) | (df['quantity'] > upper_bound)]
print(f"\nOutliers (IQR method):\n{outliers}")

# Remove outliers
df_clean = df[(df['quantity'] >= lower_bound) & (df['quantity'] <= upper_bound)]
print(f"\nAfter removing outliers:")
print(f"Mean: {df_clean['quantity'].mean():.2f}")
print(f"Count: {len(df_clean)}")

# Cap outliers instead of removing
df_capped = df.copy()
df_capped['quantity'] = df_capped['quantity'].clip(lower_bound, upper_bound)
print(f"\nAfter capping outliers:")
print(f"Min: {df_capped['quantity'].min():.2f}")
print(f"Max: {df_capped['quantity'].max():.2f}")

# =============================================================================
# 6. STANDARDIZING DATA
# =============================================================================

print("\n=== Standardizing Data ===\n")

# Inconsistent categorical data
data = {
    'product': ['Degreaser', 'DEGREASER', 'degreaser', 'Deg.', 'DGR'],
    'unit': ['liters', 'L', 'Liters', 'LITERS', 'l']
}
df = pd.DataFrame(data)

print("Inconsistent data:")
print(df)

# Create mapping for standardization
product_map = {
    'Degreaser': 'Degreaser',
    'DEGREASER': 'Degreaser',
    'degreaser': 'Degreaser',
    'Deg.': 'Degreaser',
    'DGR': 'Degreaser'
}

unit_map = {
    'liters': 'L',
    'L': 'L',
    'Liters': 'L',
    'LITERS': 'L',
    'l': 'L'
}

df['product'] = df['product'].map(product_map)
df['unit'] = df['unit'].map(unit_map)

print("\nStandardized data:")
print(df)

# =============================================================================
# 7. PRACTICAL EXAMPLE: CLEANING PRODUCTION DATA
# =============================================================================

print("\n=== Practical: Cleaning Production Data ===\n")

# Simulate messy production data
raw_data = {
    'Date': ['2024-01-15', '2024/01/16', '01-17-2024', '2024-01-18', '2024-01-19'],
    'Batch': ['  b-001 ', 'B-002', 'b-003', 'B-004', 'b-005'],
    'Product': ['DEGREASER', 'sanitizer', 'Floor Cleaner', 'Degreaser', 'SANITIZER'],
    'Qty': ['500', '300', 'N/A', '520', '280'],
    'pH': [7.0, 7.2, 6.9, np.nan, 7.1],
    'Temp': [25, 26, 24, 999, 25],  # 999 is clearly wrong
    'Operator': ['John Smith', 'jane doe', '', 'BOB JONES', 'Jane Doe']
}
df = pd.DataFrame(raw_data)

print("Raw messy data:")
print(df)
print(f"\nData types:\n{df.dtypes}")

# Step 1: Handle dates
df['Date'] = pd.to_datetime(df['Date'], format='mixed')

# Step 2: Clean batch IDs
df['Batch'] = df['Batch'].str.strip().str.upper()

# Step 3: Standardize product names
df['Product'] = df['Product'].str.strip().str.title()

# Step 4: Handle quantity
df['Qty'] = pd.to_numeric(df['Qty'], errors='coerce')
df['Qty'].fillna(df['Qty'].median(), inplace=True)
df['Qty'] = df['Qty'].astype(int)

# Step 5: Handle pH missing values
df['pH'].fillna(df['pH'].mean(), inplace=True)

# Step 6: Handle temperature outliers
df.loc[df['Temp'] > 100, 'Temp'] = np.nan
df['Temp'].fillna(df['Temp'].median(), inplace=True)

# Step 7: Clean operator names
df['Operator'] = df['Operator'].str.strip().str.title()
df['Operator'].replace('', 'Unknown', inplace=True)

print("\n\nCleaned data:")
print(df)
print(f"\nData types:\n{df.dtypes}")

# =============================================================================
# 8. EXERCISES
# =============================================================================

"""
Exercise 1: Clean Survey Data
Data has: missing values, duplicate responses, inconsistent answers
- Remove duplicates
- Handle missing values appropriately
- Standardize response options

Exercise 2: Clean Sensor Data
Sensor readings with: out-of-range values, timestamps as strings
- Convert timestamps
- Identify and handle outliers
- Interpolate missing readings

Exercise 3: Clean Inventory Data
Product names have variations, quantities are strings with units
- Standardize product names
- Extract numeric quantities
- Validate data ranges
"""

# Your code here:
# ...
