"""
Matplotlib: Basic Plots
=======================
Creating visualizations for production and quality data.
"""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# =============================================================================
# 1. LINE PLOTS
# =============================================================================

print("=== Line Plots ===\n")

# Production over time
days = np.arange(1, 31)
production = 500 + np.cumsum(np.random.randn(30) * 10)

plt.figure(figsize=(10, 5))
plt.plot(days, production, 'b-', linewidth=2, marker='o', markersize=4)
plt.xlabel('Day')
plt.ylabel('Production (units)')
plt.title('Daily Production - January 2024')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('/Users/jdiestra/Development/Projects/Antony/python-projects/04_data_visualization/matplotlib/01_line_plot.png', dpi=100)
plt.close()
print("Saved: 01_line_plot.png")

# Multiple lines
np.random.seed(42)
days = np.arange(1, 31)
line_a = 500 + np.cumsum(np.random.randn(30) * 10)
line_b = 480 + np.cumsum(np.random.randn(30) * 12)
line_c = 520 + np.cumsum(np.random.randn(30) * 8)

plt.figure(figsize=(10, 5))
plt.plot(days, line_a, 'b-', label='Line A', linewidth=2)
plt.plot(days, line_b, 'r-', label='Line B', linewidth=2)
plt.plot(days, line_c, 'g-', label='Line C', linewidth=2)
plt.xlabel('Day')
plt.ylabel('Cumulative Production')
plt.title('Production by Line - January 2024')
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('/Users/jdiestra/Development/Projects/Antony/python-projects/04_data_visualization/matplotlib/02_multi_line.png', dpi=100)
plt.close()
print("Saved: 02_multi_line.png")

# =============================================================================
# 2. BAR CHARTS
# =============================================================================

print("\n=== Bar Charts ===\n")

# Simple bar chart
products = ['Degreaser', 'Sanitizer', 'Cleaner', 'Polish', 'Disinfectant']
sales = [15000, 12000, 18000, 8000, 14000]

plt.figure(figsize=(10, 5))
bars = plt.bar(products, sales, color=['#2ecc71', '#3498db', '#e74c3c', '#f39c12', '#9b59b6'])
plt.xlabel('Product')
plt.ylabel('Sales (units)')
plt.title('Monthly Sales by Product')

# Add value labels on bars
for bar, value in zip(bars, sales):
    plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 200,
             f'{value:,}', ha='center', va='bottom', fontsize=10)

plt.tight_layout()
plt.savefig('/Users/jdiestra/Development/Projects/Antony/python-projects/04_data_visualization/matplotlib/03_bar_chart.png', dpi=100)
plt.close()
print("Saved: 03_bar_chart.png")

# Grouped bar chart
categories = ['Q1', 'Q2', 'Q3', 'Q4']
degreaser = [15000, 16500, 14800, 17200]
sanitizer = [12000, 13500, 11800, 14000]
cleaner = [18000, 17500, 19200, 18800]

x = np.arange(len(categories))
width = 0.25

plt.figure(figsize=(10, 5))
plt.bar(x - width, degreaser, width, label='Degreaser', color='#2ecc71')
plt.bar(x, sanitizer, width, label='Sanitizer', color='#3498db')
plt.bar(x + width, cleaner, width, label='Cleaner', color='#e74c3c')

plt.xlabel('Quarter')
plt.ylabel('Sales (units)')
plt.title('Quarterly Sales by Product')
plt.xticks(x, categories)
plt.legend()
plt.tight_layout()
plt.savefig('/Users/jdiestra/Development/Projects/Antony/python-projects/04_data_visualization/matplotlib/04_grouped_bar.png', dpi=100)
plt.close()
print("Saved: 04_grouped_bar.png")

# =============================================================================
# 3. PIE CHARTS
# =============================================================================

print("\n=== Pie Charts ===\n")

products = ['Degreaser', 'Sanitizer', 'Cleaner', 'Polish', 'Other']
sales = [25, 20, 30, 15, 10]
colors = ['#2ecc71', '#3498db', '#e74c3c', '#f39c12', '#95a5a6']
explode = (0.05, 0, 0.05, 0, 0)

plt.figure(figsize=(8, 8))
plt.pie(sales, labels=products, colors=colors, explode=explode,
        autopct='%1.1f%%', startangle=90, shadow=True)
plt.title('Sales Distribution by Product')
plt.tight_layout()
plt.savefig('/Users/jdiestra/Development/Projects/Antony/python-projects/04_data_visualization/matplotlib/05_pie_chart.png', dpi=100)
plt.close()
print("Saved: 05_pie_chart.png")

# =============================================================================
# 4. HISTOGRAMS
# =============================================================================

print("\n=== Histograms ===\n")

# Distribution of pH readings
np.random.seed(42)
ph_readings = np.random.normal(7.0, 0.2, 500)

plt.figure(figsize=(10, 5))
plt.hist(ph_readings, bins=30, color='#3498db', edgecolor='white', alpha=0.7)
plt.axvline(x=6.5, color='red', linestyle='--', linewidth=2, label='LSL (6.5)')
plt.axvline(x=7.5, color='red', linestyle='--', linewidth=2, label='USL (7.5)')
plt.axvline(x=7.0, color='green', linestyle='-', linewidth=2, label='Target (7.0)')
plt.xlabel('pH Value')
plt.ylabel('Frequency')
plt.title('Distribution of pH Readings')
plt.legend()
plt.tight_layout()
plt.savefig('/Users/jdiestra/Development/Projects/Antony/python-projects/04_data_visualization/matplotlib/06_histogram.png', dpi=100)
plt.close()
print("Saved: 06_histogram.png")

# =============================================================================
# 5. SCATTER PLOTS
# =============================================================================

print("\n=== Scatter Plots ===\n")

# Temperature vs Production
np.random.seed(42)
temperature = np.random.uniform(20, 30, 50)
production = 450 + 5 * temperature + np.random.randn(50) * 15

plt.figure(figsize=(10, 5))
plt.scatter(temperature, production, c=production, cmap='viridis', s=80, alpha=0.7)
plt.colorbar(label='Production')
plt.xlabel('Temperature (°C)')
plt.ylabel('Production (units)')
plt.title('Temperature vs Production')

# Add trend line
z = np.polyfit(temperature, production, 1)
p = np.poly1d(z)
plt.plot(temperature, p(temperature), 'r--', linewidth=2, label=f'Trend: y={z[0]:.1f}x+{z[1]:.0f}')
plt.legend()
plt.tight_layout()
plt.savefig('/Users/jdiestra/Development/Projects/Antony/python-projects/04_data_visualization/matplotlib/07_scatter.png', dpi=100)
plt.close()
print("Saved: 07_scatter.png")

# =============================================================================
# 6. BOX PLOTS
# =============================================================================

print("\n=== Box Plots ===\n")

# Quality by production line
np.random.seed(42)
line_a = np.random.normal(500, 20, 100)
line_b = np.random.normal(480, 30, 100)
line_c = np.random.normal(510, 15, 100)

plt.figure(figsize=(10, 5))
bp = plt.boxplot([line_a, line_b, line_c], labels=['Line A', 'Line B', 'Line C'],
                 patch_artist=True)
colors = ['#2ecc71', '#3498db', '#e74c3c']
for patch, color in zip(bp['boxes'], colors):
    patch.set_facecolor(color)
    patch.set_alpha(0.7)

plt.ylabel('Production (units)')
plt.title('Production Distribution by Line')
plt.grid(True, alpha=0.3, axis='y')
plt.tight_layout()
plt.savefig('/Users/jdiestra/Development/Projects/Antony/python-projects/04_data_visualization/matplotlib/08_boxplot.png', dpi=100)
plt.close()
print("Saved: 08_boxplot.png")

# =============================================================================
# 7. SUBPLOTS
# =============================================================================

print("\n=== Subplots ===\n")

np.random.seed(42)
days = np.arange(1, 31)
production = 500 + np.cumsum(np.random.randn(30) * 10)
defects = np.random.poisson(5, 30)
efficiency = np.clip(np.random.normal(0.92, 0.03, 30), 0.8, 1.0) * 100

fig, axes = plt.subplots(2, 2, figsize=(12, 8))

# Production
axes[0, 0].plot(days, production, 'b-', linewidth=2)
axes[0, 0].set_title('Daily Production')
axes[0, 0].set_xlabel('Day')
axes[0, 0].set_ylabel('Units')
axes[0, 0].grid(True, alpha=0.3)

# Defects
axes[0, 1].bar(days, defects, color='#e74c3c', alpha=0.7)
axes[0, 1].set_title('Daily Defects')
axes[0, 1].set_xlabel('Day')
axes[0, 1].set_ylabel('Count')

# Efficiency histogram
axes[1, 0].hist(efficiency, bins=15, color='#2ecc71', edgecolor='white', alpha=0.7)
axes[1, 0].set_title('Efficiency Distribution')
axes[1, 0].set_xlabel('Efficiency (%)')
axes[1, 0].set_ylabel('Frequency')

# Defect rate trend
defect_rate = defects / production * 100
axes[1, 1].plot(days, defect_rate, 'r-', linewidth=2)
axes[1, 1].axhline(y=1.0, color='green', linestyle='--', label='Target')
axes[1, 1].set_title('Defect Rate Trend')
axes[1, 1].set_xlabel('Day')
axes[1, 1].set_ylabel('Defect Rate (%)')
axes[1, 1].legend()

plt.tight_layout()
plt.savefig('/Users/jdiestra/Development/Projects/Antony/python-projects/04_data_visualization/matplotlib/09_subplots.png', dpi=100)
plt.close()
print("Saved: 09_subplots.png")

# =============================================================================
# 8. PRACTICAL EXAMPLE: PRODUCTION DASHBOARD
# =============================================================================

print("\n=== Production Dashboard ===\n")

# Generate comprehensive data
np.random.seed(42)
n_days = 30

data = {
    'day': range(1, n_days + 1),
    'production': np.random.normal(500, 30, n_days),
    'defects': np.random.poisson(8, n_days),
    'efficiency': np.clip(np.random.normal(0.92, 0.03, n_days), 0.8, 1.0),
    'temperature': np.random.normal(25, 2, n_days)
}
df = pd.DataFrame(data)
df['defect_rate'] = df['defects'] / df['production'] * 100

# Create dashboard
fig = plt.figure(figsize=(14, 10))

# Production trend (top left)
ax1 = plt.subplot(2, 3, 1)
ax1.plot(df['day'], df['production'], 'b-', linewidth=2)
ax1.axhline(y=df['production'].mean(), color='red', linestyle='--', label='Average')
ax1.fill_between(df['day'], df['production'], alpha=0.3)
ax1.set_title('Daily Production', fontweight='bold')
ax1.set_xlabel('Day')
ax1.set_ylabel('Units')
ax1.legend()

# Production by week (top middle)
ax2 = plt.subplot(2, 3, 2)
weekly = df.groupby((df['day']-1)//7)['production'].sum()
ax2.bar(range(len(weekly)), weekly.values, color=['#3498db', '#2ecc71', '#e74c3c', '#f39c12', '#9b59b6'][:len(weekly)])
ax2.set_title('Weekly Production', fontweight='bold')
ax2.set_xlabel('Week')
ax2.set_ylabel('Units')
ax2.set_xticks(range(len(weekly)))
ax2.set_xticklabels([f'W{i+1}' for i in range(len(weekly))])

# Efficiency distribution (top right)
ax3 = plt.subplot(2, 3, 3)
ax3.hist(df['efficiency'] * 100, bins=15, color='#2ecc71', edgecolor='white')
ax3.axvline(x=90, color='red', linestyle='--', label='Target: 90%')
ax3.set_title('Efficiency Distribution', fontweight='bold')
ax3.set_xlabel('Efficiency (%)')
ax3.set_ylabel('Frequency')
ax3.legend()

# Defect rate trend (bottom left)
ax4 = plt.subplot(2, 3, 4)
ax4.plot(df['day'], df['defect_rate'], 'r-', linewidth=2, marker='o', markersize=4)
ax4.axhline(y=2.0, color='green', linestyle='--', label='Target: 2%')
ax4.set_title('Defect Rate Trend', fontweight='bold')
ax4.set_xlabel('Day')
ax4.set_ylabel('Defect Rate (%)')
ax4.legend()

# Temperature vs Production (bottom middle)
ax5 = plt.subplot(2, 3, 5)
scatter = ax5.scatter(df['temperature'], df['production'], c=df['defect_rate'],
                      cmap='RdYlGn_r', s=60, alpha=0.7)
plt.colorbar(scatter, ax=ax5, label='Defect Rate (%)')
ax5.set_title('Temp vs Production', fontweight='bold')
ax5.set_xlabel('Temperature (°C)')
ax5.set_ylabel('Production')

# Key Metrics (bottom right)
ax6 = plt.subplot(2, 3, 6)
ax6.axis('off')
metrics_text = f"""
KEY METRICS
═══════════════════════
Total Production: {df['production'].sum():,.0f} units
Average Daily: {df['production'].mean():.0f} units
Total Defects: {df['defects'].sum():,d}
Avg Defect Rate: {df['defect_rate'].mean():.2f}%
Avg Efficiency: {df['efficiency'].mean()*100:.1f}%
Best Day: Day {df['production'].idxmax()+1} ({df['production'].max():.0f} units)
"""
ax6.text(0.1, 0.5, metrics_text, fontsize=12, family='monospace',
         verticalalignment='center', bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

plt.suptitle('Production Dashboard - January 2024', fontsize=14, fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig('/Users/jdiestra/Development/Projects/Antony/python-projects/04_data_visualization/matplotlib/10_dashboard.png', dpi=100, bbox_inches='tight')
plt.close()
print("Saved: 10_dashboard.png")

print("\n✓ All plots saved successfully!")
