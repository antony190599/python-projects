"""
Pandas GroupBy: Aggregation Operations
======================================
Powerful data summarization for production and quality analysis.
"""

import pandas as pd
import numpy as np

# =============================================================================
# 1. BASIC GROUPBY
# =============================================================================

print("=== Basic GroupBy ===\n")

# Sample production data
np.random.seed(42)
df = pd.DataFrame({
    'product': np.random.choice(['Degreaser', 'Sanitizer', 'Cleaner'], 20),
    'line': np.random.choice(['A', 'B', 'C'], 20),
    'shift': np.random.choice(['Morning', 'Afternoon', 'Night'], 20),
    'quantity': np.random.randint(400, 600, 20),
    'defects': np.random.randint(0, 15, 20)
})

print("Sample data:")
print(df.head(10))

# Group by single column
print("\n\nGrouped by product (sum):")
print(df.groupby('product')['quantity'].sum())

# Multiple aggregations
print("\nGrouped by product (multiple aggs):")
print(df.groupby('product')['quantity'].agg(['sum', 'mean', 'count']))

# =============================================================================
# 2. MULTIPLE COLUMN GROUPBY
# =============================================================================

print("\n=== Multiple Column GroupBy ===\n")

# Group by two columns
grouped = df.groupby(['product', 'line'])['quantity'].sum()
print("Quantity by product and line:")
print(grouped)

# Unstack for matrix view
print("\nUnstacked (matrix view):")
print(grouped.unstack(fill_value=0))

# =============================================================================
# 3. AGG() FOR MULTIPLE COLUMNS
# =============================================================================

print("\n=== Multiple Aggregations ===\n")

# Different aggregations for different columns
result = df.groupby('product').agg({
    'quantity': ['sum', 'mean', 'std'],
    'defects': ['sum', 'mean']
}).round(2)

print("Multiple column aggregations:")
print(result)

# Flatten column names
result.columns = ['_'.join(col) for col in result.columns]
print("\nFlattened columns:")
print(result)

# =============================================================================
# 4. NAMED AGGREGATIONS
# =============================================================================

print("\n=== Named Aggregations ===\n")

result = df.groupby('product').agg(
    total_qty=('quantity', 'sum'),
    avg_qty=('quantity', 'mean'),
    total_defects=('defects', 'sum'),
    defect_rate=('defects', lambda x: x.sum() / df.loc[x.index, 'quantity'].sum() * 100)
).round(2)

print("Named aggregations:")
print(result)

# =============================================================================
# 5. TRANSFORM
# =============================================================================

print("\n=== Transform ===\n")

# Add group statistics as new columns
df['product_avg'] = df.groupby('product')['quantity'].transform('mean')
df['product_std'] = df.groupby('product')['quantity'].transform('std')
df['pct_of_product_total'] = df.groupby('product')['quantity'].transform(
    lambda x: x / x.sum() * 100
)

print("Data with transformed columns:")
print(df[['product', 'quantity', 'product_avg', 'pct_of_product_total']].round(2).head(10))

# Z-score within group
df['z_score'] = df.groupby('product')['quantity'].transform(
    lambda x: (x - x.mean()) / x.std()
)
print("\nWith z-scores:")
print(df[['product', 'quantity', 'z_score']].round(2).head(10))

# =============================================================================
# 6. FILTER GROUPS
# =============================================================================

print("\n=== Filtering Groups ===\n")

# Reset for clarity
df = df.drop(columns=['product_avg', 'product_std', 'pct_of_product_total', 'z_score'])

# Keep only products with total > 2000
high_volume = df.groupby('product').filter(lambda x: x['quantity'].sum() > 2000)
print("Products with total > 2000:")
print(high_volume.groupby('product')['quantity'].sum())

# Keep only groups with low defect rate
low_defect = df.groupby('product').filter(
    lambda x: x['defects'].sum() / x['quantity'].sum() < 0.02
)
print("\nProducts with defect rate < 2%:")
print(low_defect['product'].unique())

# =============================================================================
# 7. APPLY CUSTOM FUNCTIONS
# =============================================================================

print("\n=== Apply Custom Functions ===\n")

def production_summary(group):
    """Calculate production summary for a group."""
    return pd.Series({
        'total_production': group['quantity'].sum(),
        'avg_production': group['quantity'].mean(),
        'total_defects': group['defects'].sum(),
        'defect_rate': group['defects'].sum() / group['quantity'].sum() * 100,
        'best_batch': group['quantity'].max(),
        'worst_batch': group['quantity'].min()
    })

result = df.groupby('product').apply(production_summary, include_groups=False).round(2)
print("Custom summary by product:")
print(result)

# =============================================================================
# 8. GROUPBY WITH TIME
# =============================================================================

print("\n=== GroupBy with Time ===\n")

# Create time-based data
dates = pd.date_range('2024-01-01', periods=60, freq='D')
time_df = pd.DataFrame({
    'date': dates,
    'product': np.random.choice(['Degreaser', 'Sanitizer'], 60),
    'quantity': np.random.randint(400, 600, 60)
})
time_df['month'] = time_df['date'].dt.month
time_df['week'] = time_df['date'].dt.isocalendar().week

print("Time-based data:")
print(time_df.head())

# Group by month
monthly = time_df.groupby('month')['quantity'].sum()
print("\nMonthly totals:")
print(monthly)

# Group by month and product
monthly_product = time_df.groupby(['month', 'product'])['quantity'].sum().unstack()
print("\nMonthly by product:")
print(monthly_product)

# =============================================================================
# 9. PRACTICAL EXAMPLE: QUALITY REPORT
# =============================================================================

print("\n=== Quality Analysis Report ===\n")

# Generate quality data
np.random.seed(42)
n_batches = 100

quality_df = pd.DataFrame({
    'batch_id': [f'B{i:04d}' for i in range(1, n_batches+1)],
    'date': pd.date_range('2024-01-01', periods=n_batches),
    'product': np.random.choice(['Degreaser', 'Sanitizer', 'Cleaner'], n_batches),
    'line': np.random.choice(['Line A', 'Line B', 'Line C'], n_batches),
    'operator': np.random.choice(['John', 'Jane', 'Bob', 'Alice'], n_batches),
    'quantity': np.random.randint(400, 600, n_batches),
    'ph': np.random.normal(7.0, 0.2, n_batches),
    'passed_qc': np.random.choice([True, False], n_batches, p=[0.9, 0.1])
})

print("Quality Report")
print("=" * 60)

# Overall statistics
print(f"\nTotal batches: {len(quality_df)}")
print(f"Date range: {quality_df['date'].min()} to {quality_df['date'].max()}")
print(f"Overall pass rate: {quality_df['passed_qc'].mean()*100:.1f}%")

# By product
print("\n\nPerformance by Product:")
product_stats = quality_df.groupby('product').agg(
    batches=('batch_id', 'count'),
    total_qty=('quantity', 'sum'),
    avg_ph=('ph', 'mean'),
    pass_rate=('passed_qc', lambda x: x.mean() * 100)
).round(2)
print(product_stats)

# By line
print("\n\nPerformance by Line:")
line_stats = quality_df.groupby('line').agg(
    batches=('batch_id', 'count'),
    pass_rate=('passed_qc', lambda x: x.mean() * 100)
).round(2)
print(line_stats)

# By operator
print("\n\nPerformance by Operator:")
op_stats = quality_df.groupby('operator').agg(
    batches=('batch_id', 'count'),
    pass_rate=('passed_qc', lambda x: x.mean() * 100)
).sort_values('pass_rate', ascending=False).round(2)
print(op_stats)

# Identify worst combinations
print("\n\nLowest Pass Rates (Product + Line):")
combo_stats = quality_df.groupby(['product', 'line']).agg(
    batches=('batch_id', 'count'),
    pass_rate=('passed_qc', lambda x: x.mean() * 100)
).round(2).sort_values('pass_rate')
print(combo_stats.head())

# =============================================================================
# 10. EXERCISES
# =============================================================================

"""
Exercise 1: Sales Analysis
Group sales data by region, product, month
- Calculate totals and averages
- Find best/worst performers
- Compare month-over-month growth

Exercise 2: Production Efficiency
Group production data by line, shift, day
- Calculate average output per hour
- Identify efficiency patterns
- Flag underperforming combinations

Exercise 3: Cost Analysis
Group expenses by category, department, quarter
- Calculate total and percentage of budget
- Compare to targets
- Identify overspending areas
"""

# Your code here:
# ...
