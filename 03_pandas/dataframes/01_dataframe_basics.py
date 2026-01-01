"""
Pandas DataFrames: Basics
=========================
Two-dimensional labeled data structure - the workhorse of data analysis.
"""

import pandas as pd
import numpy as np

# =============================================================================
# 1. CREATING DATAFRAMES
# =============================================================================

print("=== Creating DataFrames ===\n")

# From dictionary
production_data = {
    'batch_id': ['B001', 'B002', 'B003', 'B004', 'B005'],
    'product': ['Degreaser', 'Sanitizer', 'Cleaner', 'Degreaser', 'Sanitizer'],
    'quantity': [500, 300, 450, 520, 280],
    'concentration': [25.0, 15.5, 10.0, 25.2, 15.3],
    'passed_qc': [True, True, True, False, True]
}

df = pd.DataFrame(production_data)
print("Production DataFrame:")
print(df)

# From list of dictionaries
batches = [
    {'id': 'A01', 'temp': 25, 'ph': 7.0},
    {'id': 'A02', 'temp': 26, 'ph': 7.2},
    {'id': 'A03', 'temp': 24, 'ph': 6.9}
]
df2 = pd.DataFrame(batches)
print(f"\nFrom list of dicts:\n{df2}")

# From NumPy array
data = np.random.randint(100, 200, size=(4, 3))
df3 = pd.DataFrame(data, columns=['Line_A', 'Line_B', 'Line_C'],
                   index=['Mon', 'Tue', 'Wed', 'Thu'])
print(f"\nFrom NumPy array:\n{df3}")

# =============================================================================
# 2. DATAFRAME ATTRIBUTES
# =============================================================================

print("\n=== DataFrame Attributes ===\n")

print(f"Shape: {df.shape}")
print(f"Columns: {df.columns.tolist()}")
print(f"Index: {df.index.tolist()}")
print(f"Data types:\n{df.dtypes}")
print(f"\nInfo:")
df.info()

# =============================================================================
# 3. VIEWING DATA
# =============================================================================

print("\n=== Viewing Data ===\n")

# First/last rows
print("First 3 rows:")
print(df.head(3))

print("\nLast 2 rows:")
print(df.tail(2))

# Random sample
print("\nRandom sample (2 rows):")
print(df.sample(2))

# =============================================================================
# 4. SELECTING COLUMNS
# =============================================================================

print("\n=== Selecting Columns ===\n")

# Single column (returns Series)
print("Product column:")
print(df['product'])

# Multiple columns (returns DataFrame)
print("\nMultiple columns:")
print(df[['batch_id', 'product', 'quantity']])

# Using dot notation (only for simple column names)
print(f"\nQuantity column:\n{df.quantity}")

# =============================================================================
# 5. SELECTING ROWS
# =============================================================================

print("\n=== Selecting Rows ===\n")

# By index position (iloc)
print("First row (iloc[0]):")
print(df.iloc[0])

print("\nRows 1-3 (iloc[1:4]):")
print(df.iloc[1:4])

# By label (loc) - requires setting index
df_indexed = df.set_index('batch_id')
print("\nWith batch_id as index:")
print(df_indexed.loc['B002'])

# Boolean selection
print("\nHigh quantity (>400):")
print(df[df['quantity'] > 400])

# =============================================================================
# 6. FILTERING DATA
# =============================================================================

print("\n=== Filtering Data ===\n")

# Single condition
high_conc = df[df['concentration'] > 15]
print("Concentration > 15:")
print(high_conc)

# Multiple conditions (use & for AND, | for OR)
filtered = df[(df['product'] == 'Degreaser') & (df['passed_qc'] == True)]
print("\nDegreaser AND passed QC:")
print(filtered)

# Using isin()
products = ['Degreaser', 'Sanitizer']
filtered = df[df['product'].isin(products)]
print("\nProduct in [Degreaser, Sanitizer]:")
print(filtered)

# Using query() method
filtered = df.query('quantity > 300 and passed_qc == True')
print("\nUsing query():")
print(filtered)

# =============================================================================
# 7. ADDING AND MODIFYING COLUMNS
# =============================================================================

print("\n=== Adding/Modifying Columns ===\n")

# Add new column
df['unit_price'] = [24.99, 19.50, 15.75, 24.99, 19.50]
print("Added unit_price column:")
print(df)

# Calculate new column
df['total_value'] = df['quantity'] * df['unit_price']
print("\nAdded calculated column:")
print(df[['batch_id', 'quantity', 'unit_price', 'total_value']])

# Modify existing column
df['concentration'] = df['concentration'].round(1)

# Conditional column
df['status'] = np.where(df['passed_qc'], 'Approved', 'Rejected')
print("\nAdded status column:")
print(df[['batch_id', 'passed_qc', 'status']])

# =============================================================================
# 8. BASIC STATISTICS
# =============================================================================

print("\n=== Basic Statistics ===\n")

print("Summary statistics:")
print(df.describe())

print("\nMean of numeric columns:")
print(df[['quantity', 'concentration', 'total_value']].mean())

# By column
print(f"\nTotal quantity: {df['quantity'].sum()}")
print(f"Average concentration: {df['concentration'].mean():.2f}")
print(f"Total value: ${df['total_value'].sum():,.2f}")

# =============================================================================
# 9. SORTING
# =============================================================================

print("\n=== Sorting ===\n")

# Sort by single column
print("Sorted by quantity (descending):")
print(df.sort_values('quantity', ascending=False)[['batch_id', 'quantity']])

# Sort by multiple columns
print("\nSorted by product, then quantity:")
print(df.sort_values(['product', 'quantity'], ascending=[True, False])[['batch_id', 'product', 'quantity']])

# =============================================================================
# 10. PRACTICAL EXAMPLE: PRODUCTION REPORT
# =============================================================================

print("\n=== Production Report ===\n")

# Create sample production data
np.random.seed(42)
n_records = 20

production = pd.DataFrame({
    'date': pd.date_range('2024-01-01', periods=n_records, freq='D'),
    'product': np.random.choice(['Degreaser', 'Sanitizer', 'Cleaner'], n_records),
    'line': np.random.choice(['A', 'B', 'C'], n_records),
    'quantity': np.random.randint(400, 600, n_records),
    'defects': np.random.randint(0, 20, n_records),
    'operator': np.random.choice(['John', 'Jane', 'Bob'], n_records)
})

# Calculate defect rate
production['defect_rate'] = (production['defects'] / production['quantity'] * 100).round(2)

print("Production Data (first 10 rows):")
print(production.head(10))

# Summary by product
print("\n\nProduction Summary by Product:")
product_summary = production.groupby('product').agg({
    'quantity': ['sum', 'mean'],
    'defects': 'sum',
    'defect_rate': 'mean'
}).round(2)
print(product_summary)

# Best performing day
best_day = production.loc[production['quantity'].idxmax()]
print(f"\n\nBest Production Day:")
print(f"  Date: {best_day['date'].strftime('%Y-%m-%d')}")
print(f"  Product: {best_day['product']}")
print(f"  Quantity: {best_day['quantity']}")
print(f"  Line: {best_day['line']}")

# =============================================================================
# 11. EXERCISES
# =============================================================================

"""
Exercise 1: Create Inventory DataFrame
Columns: product_id, name, quantity, unit_cost, reorder_level
- Calculate total_value column
- Filter products below reorder level
- Sort by total_value descending

Exercise 2: Quality Analysis
Create QC DataFrame with batch_id, pH, temp, concentration
- Add pass/fail column based on specifications
- Calculate pass rate
- Find worst performing batches

Exercise 3: Sales Report
Create sales DataFrame with date, product, region, units, revenue
- Filter by date range
- Calculate daily totals
- Find top 3 products by revenue
"""

# Your code here:
# ...
