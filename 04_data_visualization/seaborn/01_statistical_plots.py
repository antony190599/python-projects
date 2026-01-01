"""
Seaborn: Statistical Plots
==========================
Beautiful statistical visualizations for industrial data analysis.
"""

import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# Set style
sns.set_theme(style="whitegrid")

# =============================================================================
# 1. DISTRIBUTION PLOTS
# =============================================================================

print("=== Distribution Plots ===\n")

# Generate sample data
np.random.seed(42)
ph_data = np.random.normal(7.0, 0.2, 500)

# Histogram with KDE
plt.figure(figsize=(10, 5))
sns.histplot(ph_data, kde=True, color='steelblue', bins=30)
plt.axvline(x=6.5, color='red', linestyle='--', label='LSL')
plt.axvline(x=7.5, color='red', linestyle='--', label='USL')
plt.xlabel('pH Value')
plt.title('pH Distribution with KDE')
plt.legend()
plt.tight_layout()
plt.savefig('/Users/jdiestra/Development/Projects/Antony/python-projects/04_data_visualization/seaborn/01_distribution.png', dpi=100)
plt.close()
print("Saved: 01_distribution.png")

# Multiple distributions
np.random.seed(42)
data = pd.DataFrame({
    'Line A': np.random.normal(500, 20, 200),
    'Line B': np.random.normal(480, 30, 200),
    'Line C': np.random.normal(510, 15, 200)
})

plt.figure(figsize=(10, 5))
for column in data.columns:
    sns.kdeplot(data[column], label=column, linewidth=2, fill=True, alpha=0.3)
plt.xlabel('Production (units)')
plt.title('Production Distribution by Line')
plt.legend()
plt.tight_layout()
plt.savefig('/Users/jdiestra/Development/Projects/Antony/python-projects/04_data_visualization/seaborn/02_multi_kde.png', dpi=100)
plt.close()
print("Saved: 02_multi_kde.png")

# =============================================================================
# 2. CATEGORICAL PLOTS
# =============================================================================

print("\n=== Categorical Plots ===\n")

# Create sample data
np.random.seed(42)
n = 200
df = pd.DataFrame({
    'product': np.random.choice(['Degreaser', 'Sanitizer', 'Cleaner'], n),
    'line': np.random.choice(['Line A', 'Line B', 'Line C'], n),
    'shift': np.random.choice(['Morning', 'Afternoon', 'Night'], n),
    'production': np.random.normal(500, 30, n),
    'defects': np.random.poisson(5, n)
})

# Box plot
plt.figure(figsize=(10, 5))
sns.boxplot(data=df, x='product', y='production', hue='line', palette='Set2')
plt.title('Production by Product and Line')
plt.tight_layout()
plt.savefig('/Users/jdiestra/Development/Projects/Antony/python-projects/04_data_visualization/seaborn/03_boxplot.png', dpi=100)
plt.close()
print("Saved: 03_boxplot.png")

# Violin plot
plt.figure(figsize=(10, 5))
sns.violinplot(data=df, x='product', y='production', hue='shift',
               split=False, palette='muted')
plt.title('Production Distribution by Product and Shift')
plt.tight_layout()
plt.savefig('/Users/jdiestra/Development/Projects/Antony/python-projects/04_data_visualization/seaborn/04_violin.png', dpi=100)
plt.close()
print("Saved: 04_violin.png")

# Bar plot with confidence intervals
plt.figure(figsize=(10, 5))
sns.barplot(data=df, x='product', y='production', hue='line',
            palette='viridis', errorbar='sd')
plt.title('Average Production by Product and Line')
plt.tight_layout()
plt.savefig('/Users/jdiestra/Development/Projects/Antony/python-projects/04_data_visualization/seaborn/05_barplot.png', dpi=100)
plt.close()
print("Saved: 05_barplot.png")

# =============================================================================
# 3. SCATTER AND REGRESSION PLOTS
# =============================================================================

print("\n=== Scatter and Regression ===\n")

# Scatter with regression
np.random.seed(42)
temp_df = pd.DataFrame({
    'temperature': np.random.uniform(20, 30, 100)
})
temp_df['production'] = 450 + 5 * temp_df['temperature'] + np.random.randn(100) * 15

plt.figure(figsize=(10, 5))
sns.regplot(data=temp_df, x='temperature', y='production',
            scatter_kws={'alpha': 0.6}, line_kws={'color': 'red'})
plt.title('Temperature vs Production with Regression')
plt.xlabel('Temperature (°C)')
plt.ylabel('Production (units)')
plt.tight_layout()
plt.savefig('/Users/jdiestra/Development/Projects/Antony/python-projects/04_data_visualization/seaborn/06_regplot.png', dpi=100)
plt.close()
print("Saved: 06_regplot.png")

# Scatter with categories
df['efficiency'] = np.random.uniform(0.85, 0.98, n)

plt.figure(figsize=(10, 5))
sns.scatterplot(data=df, x='production', y='defects', hue='product',
                size='efficiency', sizes=(20, 200), palette='deep', alpha=0.7)
plt.title('Production vs Defects by Product')
plt.tight_layout()
plt.savefig('/Users/jdiestra/Development/Projects/Antony/python-projects/04_data_visualization/seaborn/07_scatter_cat.png', dpi=100)
plt.close()
print("Saved: 07_scatter_cat.png")

# =============================================================================
# 4. HEATMAPS
# =============================================================================

print("\n=== Heatmaps ===\n")

# Correlation heatmap
np.random.seed(42)
metrics = pd.DataFrame({
    'Production': np.random.normal(500, 30, 100),
    'Temperature': np.random.normal(25, 3, 100),
    'Humidity': np.random.normal(60, 10, 100),
    'Defects': np.random.poisson(5, 100),
    'Efficiency': np.random.uniform(0.85, 0.98, 100)
})

plt.figure(figsize=(8, 6))
corr = metrics.corr()
sns.heatmap(corr, annot=True, cmap='RdYlBu_r', center=0,
            fmt='.2f', linewidths=0.5, square=True)
plt.title('Correlation Matrix')
plt.tight_layout()
plt.savefig('/Users/jdiestra/Development/Projects/Antony/python-projects/04_data_visualization/seaborn/08_heatmap.png', dpi=100)
plt.close()
print("Saved: 08_heatmap.png")

# Production heatmap (pivot)
pivot_data = df.groupby(['product', 'line'])['production'].mean().unstack()

plt.figure(figsize=(8, 5))
sns.heatmap(pivot_data, annot=True, fmt='.0f', cmap='YlOrRd',
            linewidths=0.5)
plt.title('Average Production: Product vs Line')
plt.tight_layout()
plt.savefig('/Users/jdiestra/Development/Projects/Antony/python-projects/04_data_visualization/seaborn/09_pivot_heatmap.png', dpi=100)
plt.close()
print("Saved: 09_pivot_heatmap.png")

# =============================================================================
# 5. PAIR PLOTS
# =============================================================================

print("\n=== Pair Plots ===\n")

# Subset of data for pair plot
pair_data = df[['product', 'production', 'defects', 'efficiency']].head(100)

plt.figure(figsize=(10, 10))
pair_plot = sns.pairplot(pair_data, hue='product', palette='Set2',
                         diag_kind='kde', corner=True)
pair_plot.fig.suptitle('Pair Plot: Production Metrics by Product', y=1.02)
plt.savefig('/Users/jdiestra/Development/Projects/Antony/python-projects/04_data_visualization/seaborn/10_pairplot.png', dpi=100, bbox_inches='tight')
plt.close()
print("Saved: 10_pairplot.png")

# =============================================================================
# 6. TIME SERIES WITH SEABORN
# =============================================================================

print("\n=== Time Series ===\n")

# Create time series data
dates = pd.date_range('2024-01-01', periods=90, freq='D')
ts_data = pd.DataFrame({
    'date': dates,
    'production': 500 + np.cumsum(np.random.randn(90) * 5),
    'product': np.random.choice(['Degreaser', 'Sanitizer', 'Cleaner'], 90)
})

plt.figure(figsize=(12, 5))
sns.lineplot(data=ts_data, x='date', y='production', hue='product',
             palette='deep', linewidth=1.5)
plt.title('Production Trend by Product')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('/Users/jdiestra/Development/Projects/Antony/python-projects/04_data_visualization/seaborn/11_timeseries.png', dpi=100)
plt.close()
print("Saved: 11_timeseries.png")

# =============================================================================
# 7. FACET GRIDS
# =============================================================================

print("\n=== Facet Grids ===\n")

# FacetGrid for multiple small plots
g = sns.FacetGrid(df, col='product', row='shift', margin_titles=True)
g.map_dataframe(sns.histplot, x='production', kde=True, color='steelblue')
g.fig.suptitle('Production Distribution by Product and Shift', y=1.02)
plt.savefig('/Users/jdiestra/Development/Projects/Antony/python-projects/04_data_visualization/seaborn/12_facetgrid.png', dpi=100, bbox_inches='tight')
plt.close()
print("Saved: 12_facetgrid.png")

# =============================================================================
# 8. PRACTICAL EXAMPLE: QUALITY DASHBOARD
# =============================================================================

print("\n=== Quality Dashboard ===\n")

# Generate comprehensive quality data
np.random.seed(42)
n = 300

quality_df = pd.DataFrame({
    'batch': [f'B{i:04d}' for i in range(1, n+1)],
    'product': np.random.choice(['Degreaser', 'Sanitizer', 'Cleaner'], n),
    'line': np.random.choice(['Line A', 'Line B', 'Line C'], n),
    'operator': np.random.choice(['John', 'Jane', 'Bob', 'Alice'], n),
    'ph': np.random.normal(7.0, 0.2, n),
    'concentration': np.random.normal(25.0, 0.5, n),
    'viscosity': np.random.normal(150, 10, n),
    'passed': np.random.choice([True, False], n, p=[0.9, 0.1])
})

# Create dashboard
fig, axes = plt.subplots(2, 3, figsize=(15, 10))

# pH distribution by product
sns.boxplot(data=quality_df, x='product', y='ph', palette='Set2', ax=axes[0, 0])
axes[0, 0].axhline(y=6.5, color='red', linestyle='--', alpha=0.7)
axes[0, 0].axhline(y=7.5, color='red', linestyle='--', alpha=0.7)
axes[0, 0].set_title('pH by Product', fontweight='bold')

# Pass rate by line
pass_rate = quality_df.groupby('line')['passed'].mean() * 100
sns.barplot(x=pass_rate.index, y=pass_rate.values, palette='RdYlGn', ax=axes[0, 1])
axes[0, 1].set_title('Pass Rate by Line', fontweight='bold')
axes[0, 1].set_ylabel('Pass Rate (%)')
axes[0, 1].axhline(y=95, color='red', linestyle='--', label='Target: 95%')

# Concentration distribution
sns.histplot(quality_df['concentration'], kde=True, ax=axes[0, 2], color='steelblue')
axes[0, 2].axvline(x=24.5, color='red', linestyle='--', alpha=0.7)
axes[0, 2].axvline(x=25.5, color='red', linestyle='--', alpha=0.7)
axes[0, 2].set_title('Concentration Distribution', fontweight='bold')

# pH vs Concentration scatter
passed_df = quality_df[quality_df['passed']]
failed_df = quality_df[~quality_df['passed']]
axes[1, 0].scatter(passed_df['ph'], passed_df['concentration'], c='green', alpha=0.5, label='Passed')
axes[1, 0].scatter(failed_df['ph'], failed_df['concentration'], c='red', alpha=0.7, label='Failed')
axes[1, 0].set_xlabel('pH')
axes[1, 0].set_ylabel('Concentration')
axes[1, 0].set_title('pH vs Concentration', fontweight='bold')
axes[1, 0].legend()

# Pass rate by operator
op_pass = quality_df.groupby('operator')['passed'].mean() * 100
colors = ['green' if x >= 90 else 'orange' if x >= 85 else 'red' for x in op_pass.values]
sns.barplot(x=op_pass.index, y=op_pass.values, palette=colors, ax=axes[1, 1])
axes[1, 1].set_title('Pass Rate by Operator', fontweight='bold')
axes[1, 1].set_ylabel('Pass Rate (%)')
axes[1, 1].axhline(y=90, color='red', linestyle='--')

# Heatmap: Product vs Line pass rate
pivot = quality_df.pivot_table(values='passed', index='product', columns='line', aggfunc='mean') * 100
sns.heatmap(pivot, annot=True, fmt='.1f', cmap='RdYlGn', ax=axes[1, 2],
            vmin=80, vmax=100, linewidths=0.5)
axes[1, 2].set_title('Pass Rate: Product vs Line', fontweight='bold')

plt.suptitle('Quality Control Dashboard', fontsize=14, fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig('/Users/jdiestra/Development/Projects/Antony/python-projects/04_data_visualization/seaborn/13_quality_dashboard.png', dpi=100, bbox_inches='tight')
plt.close()
print("Saved: 13_quality_dashboard.png")

print("\n✓ All Seaborn plots saved successfully!")
