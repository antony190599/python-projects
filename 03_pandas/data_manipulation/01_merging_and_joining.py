"""
Pandas Data Manipulation: Merging and Joining
=============================================
Combining data from multiple sources for industrial analysis.
"""

import pandas as pd
import numpy as np

# =============================================================================
# 1. CONCATENATION
# =============================================================================

print("=== Concatenation ===\n")

# Vertical concatenation (stacking rows)
q1_production = pd.DataFrame({
    'month': ['Jan', 'Feb', 'Mar'],
    'production': [10000, 11000, 10500]
})

q2_production = pd.DataFrame({
    'month': ['Apr', 'May', 'Jun'],
    'production': [11500, 12000, 11800]
})

yearly = pd.concat([q1_production, q2_production], ignore_index=True)
print("Vertical concatenation:")
print(yearly)

# Horizontal concatenation (adding columns)
quantities = pd.DataFrame({
    'product': ['A', 'B', 'C'],
    'quantity': [100, 200, 150]
})

prices = pd.DataFrame({
    'unit_price': [10.5, 15.0, 12.5]
})

combined = pd.concat([quantities, prices], axis=1)
print("\nHorizontal concatenation:")
print(combined)

# =============================================================================
# 2. MERGE (SQL-style joins)
# =============================================================================

print("\n=== Merge Operations ===\n")

# Production data
production = pd.DataFrame({
    'batch_id': ['B001', 'B002', 'B003', 'B004'],
    'product_id': ['P01', 'P02', 'P01', 'P03'],
    'quantity': [500, 300, 450, 600]
})

# Product information
products = pd.DataFrame({
    'product_id': ['P01', 'P02', 'P03', 'P04'],
    'product_name': ['Degreaser', 'Sanitizer', 'Cleaner', 'Polish'],
    'price': [24.99, 19.50, 15.75, 29.99]
})

print("Production data:")
print(production)
print("\nProducts data:")
print(products)

# Inner join (only matching rows)
inner = pd.merge(production, products, on='product_id', how='inner')
print("\nInner join:")
print(inner)

# Left join (all from left, matching from right)
left = pd.merge(production, products, on='product_id', how='left')
print("\nLeft join:")
print(left)

# Right join (all from right, matching from left)
right = pd.merge(production, products, on='product_id', how='right')
print("\nRight join:")
print(right)

# Outer join (all from both)
outer = pd.merge(production, products, on='product_id', how='outer')
print("\nOuter join:")
print(outer)

# =============================================================================
# 3. JOINING ON DIFFERENT COLUMN NAMES
# =============================================================================

print("\n=== Different Column Names ===\n")

orders = pd.DataFrame({
    'order_id': [1, 2, 3],
    'prod_code': ['P01', 'P02', 'P01'],
    'qty': [100, 50, 75]
})

inventory = pd.DataFrame({
    'item_code': ['P01', 'P02', 'P03'],
    'stock': [500, 300, 200]
})

merged = pd.merge(orders, inventory,
                  left_on='prod_code',
                  right_on='item_code')
print("Orders:")
print(orders)
print("\nInventory:")
print(inventory)
print("\nMerged (different column names):")
print(merged)

# =============================================================================
# 4. MULTI-KEY MERGE
# =============================================================================

print("\n=== Multi-Key Merge ===\n")

# Production by line and shift
production = pd.DataFrame({
    'line': ['A', 'A', 'B', 'B'],
    'shift': ['Morning', 'Night', 'Morning', 'Night'],
    'output': [500, 450, 480, 520]
})

# Efficiency targets
targets = pd.DataFrame({
    'line': ['A', 'A', 'B', 'B'],
    'shift': ['Morning', 'Night', 'Morning', 'Night'],
    'target': [520, 480, 500, 500]
})

result = pd.merge(production, targets, on=['line', 'shift'])
result['variance'] = result['output'] - result['target']
result['met_target'] = result['output'] >= result['target']

print("Production with targets:")
print(result)

# =============================================================================
# 5. GROUPBY AND AGGREGATION
# =============================================================================

print("\n=== GroupBy Aggregation ===\n")

# Sample production data
np.random.seed(42)
data = pd.DataFrame({
    'date': pd.date_range('2024-01-01', periods=20, freq='D'),
    'product': np.random.choice(['Degreaser', 'Sanitizer', 'Cleaner'], 20),
    'line': np.random.choice(['A', 'B', 'C'], 20),
    'quantity': np.random.randint(400, 600, 20),
    'defects': np.random.randint(0, 20, 20)
})

print("Sample data (first 10 rows):")
print(data.head(10))

# Group by product
print("\n\nGrouped by product:")
print(data.groupby('product')['quantity'].sum())

# Multiple aggregations
print("\nMultiple aggregations:")
agg_result = data.groupby('product').agg({
    'quantity': ['sum', 'mean', 'count'],
    'defects': ['sum', 'mean']
}).round(2)
print(agg_result)

# Group by multiple columns
print("\nGrouped by product and line:")
print(data.groupby(['product', 'line'])['quantity'].sum().unstack())

# =============================================================================
# 6. PIVOT TABLES
# =============================================================================

print("\n=== Pivot Tables ===\n")

# Create pivot table
pivot = data.pivot_table(
    values='quantity',
    index='product',
    columns='line',
    aggfunc='sum',
    fill_value=0
)
print("Pivot table (sum of quantity):")
print(pivot)

# Multiple values and aggregations
pivot_multi = data.pivot_table(
    values=['quantity', 'defects'],
    index='product',
    aggfunc={'quantity': 'sum', 'defects': 'mean'}
).round(2)
print("\nPivot with multiple aggregations:")
print(pivot_multi)

# =============================================================================
# 7. MELTING (UNPIVOT)
# =============================================================================

print("\n=== Melting (Unpivot) ===\n")

# Wide format data
wide_data = pd.DataFrame({
    'product': ['Degreaser', 'Sanitizer', 'Cleaner'],
    'Q1': [10000, 8000, 12000],
    'Q2': [11000, 8500, 11500],
    'Q3': [10500, 9000, 12500],
    'Q4': [12000, 9500, 13000]
})
print("Wide format:")
print(wide_data)

# Melt to long format
long_data = pd.melt(
    wide_data,
    id_vars=['product'],
    var_name='quarter',
    value_name='production'
)
print("\nLong format (melted):")
print(long_data)

# =============================================================================
# 8. PRACTICAL EXAMPLE: COMPLETE DATA INTEGRATION
# =============================================================================

print("\n=== Practical: Production Report ===\n")

# Multiple data sources
batches = pd.DataFrame({
    'batch_id': ['B001', 'B002', 'B003', 'B004', 'B005'],
    'product_id': ['P01', 'P02', 'P01', 'P03', 'P02'],
    'line_id': ['L1', 'L2', 'L1', 'L3', 'L2'],
    'quantity': [500, 300, 450, 600, 350],
    'date': pd.date_range('2024-01-01', periods=5)
})

products = pd.DataFrame({
    'product_id': ['P01', 'P02', 'P03'],
    'name': ['Degreaser', 'Sanitizer', 'Cleaner'],
    'cost_per_unit': [15.00, 12.00, 10.00],
    'price_per_unit': [24.99, 19.50, 15.75]
})

lines = pd.DataFrame({
    'line_id': ['L1', 'L2', 'L3'],
    'line_name': ['Line Alpha', 'Line Beta', 'Line Gamma'],
    'capacity': [600, 400, 700]
})

quality = pd.DataFrame({
    'batch_id': ['B001', 'B002', 'B003', 'B004', 'B005'],
    'ph': [7.0, 7.2, 6.9, 7.1, 7.3],
    'passed': [True, True, True, True, False]
})

# Integrate all data
report = batches.merge(products, on='product_id') \
                .merge(lines, on='line_id') \
                .merge(quality, on='batch_id')

# Calculate metrics
report['total_cost'] = report['quantity'] * report['cost_per_unit']
report['total_revenue'] = report['quantity'] * report['price_per_unit']
report['profit'] = report['total_revenue'] - report['total_cost']
report['utilization'] = (report['quantity'] / report['capacity'] * 100).round(1)

print("Integrated Production Report:")
print(report[['batch_id', 'name', 'line_name', 'quantity', 'profit', 'utilization', 'passed']])

# Summary by product
print("\n\nSummary by Product:")
summary = report.groupby('name').agg({
    'quantity': 'sum',
    'profit': 'sum',
    'passed': lambda x: (x.sum() / len(x) * 100)
}).round(2)
summary.columns = ['Total Qty', 'Total Profit', 'Pass Rate %']
print(summary)

# =============================================================================
# 9. EXERCISES
# =============================================================================

"""
Exercise 1: Order Processing
Merge orders with customers and products
- Calculate order totals
- Find top customers by revenue
- Identify orders with out-of-stock items

Exercise 2: Quality Analysis
Combine batch data with QC results and specifications
- Flag batches outside spec
- Calculate pass rates by product
- Create summary report

Exercise 3: Production Planning
Integrate capacity, orders, and inventory
- Calculate production requirements
- Identify capacity constraints
- Create production schedule
"""

# Your code here:
# ...
