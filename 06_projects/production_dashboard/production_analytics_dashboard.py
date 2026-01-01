"""
Production Analytics Dashboard
==============================
A complete production analytics system combining all learned concepts.
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime, timedelta

# =============================================================================
# 1. DATA GENERATION (Simulating Production Data)
# =============================================================================

print("=== Production Analytics Dashboard ===\n")
print("Generating production data...")

np.random.seed(42)

# Generate 90 days of production data
n_days = 90
start_date = datetime(2024, 1, 1)
dates = [start_date + timedelta(days=i) for i in range(n_days)]

# Products and production lines
products = ['Degreaser', 'Sanitizer', 'Floor Cleaner', 'Glass Cleaner']
lines = ['Line A', 'Line B', 'Line C']
shifts = ['Morning', 'Afternoon', 'Night']

# Generate production records
records = []
for date in dates:
    for product in products:
        for line in lines:
            for shift in shifts:
                # Base production varies by product and line
                base = {
                    'Degreaser': 500,
                    'Sanitizer': 450,
                    'Floor Cleaner': 600,
                    'Glass Cleaner': 400
                }[product]

                line_factor = {'Line A': 1.0, 'Line B': 0.95, 'Line C': 1.05}[line]
                shift_factor = {'Morning': 1.0, 'Afternoon': 0.98, 'Night': 0.92}[shift]

                # Weekend reduction
                if date.weekday() >= 5:
                    base *= 0.5 if date.weekday() == 5 else 0

                quantity = int(base * line_factor * shift_factor +
                               np.random.normal(0, 20))
                quantity = max(0, quantity)

                defects = max(0, int(np.random.poisson(quantity * 0.02)))

                records.append({
                    'date': date,
                    'product': product,
                    'line': line,
                    'shift': shift,
                    'quantity': quantity,
                    'defects': defects,
                    'defect_rate': defects / quantity * 100 if quantity > 0 else 0
                })

df = pd.DataFrame(records)
df['date'] = pd.to_datetime(df['date'])
df['week'] = df['date'].dt.isocalendar().week
df['month'] = df['date'].dt.month
df['day_of_week'] = df['date'].dt.day_name()

print(f"Generated {len(df):,} production records")
print(f"Date range: {df['date'].min().date()} to {df['date'].max().date()}")

# =============================================================================
# 2. KEY METRICS CALCULATION
# =============================================================================

print("\n" + "=" * 60)
print("KEY PERFORMANCE INDICATORS (KPIs)")
print("=" * 60)

# Overall metrics
total_production = df['quantity'].sum()
total_defects = df['defects'].sum()
overall_defect_rate = total_defects / total_production * 100

print(f"\nOverall Metrics:")
print(f"  Total Production: {total_production:,} units")
print(f"  Total Defects: {total_defects:,} units")
print(f"  Defect Rate: {overall_defect_rate:.2f}%")
print(f"  Daily Average: {df.groupby('date')['quantity'].sum().mean():,.0f} units")

# By product
print(f"\nProduction by Product:")
product_summary = df.groupby('product').agg({
    'quantity': 'sum',
    'defects': 'sum'
}).assign(defect_rate=lambda x: x['defects'] / x['quantity'] * 100)

for product in products:
    data = product_summary.loc[product]
    print(f"  {product:<15}: {data['quantity']:>10,} units ({data['defect_rate']:.2f}% defects)")

# By line
print(f"\nProduction by Line:")
line_summary = df.groupby('line').agg({
    'quantity': 'sum',
    'defects': 'sum'
}).assign(defect_rate=lambda x: x['defects'] / x['quantity'] * 100)

for line in lines:
    data = line_summary.loc[line]
    print(f"  {line:<10}: {data['quantity']:>10,} units ({data['defect_rate']:.2f}% defects)")

# =============================================================================
# 3. TREND ANALYSIS
# =============================================================================

print("\n" + "=" * 60)
print("TREND ANALYSIS")
print("=" * 60)

# Daily production trend
daily = df.groupby('date').agg({
    'quantity': 'sum',
    'defects': 'sum'
})
daily['defect_rate'] = daily['defects'] / daily['quantity'] * 100
daily['rolling_7d'] = daily['quantity'].rolling(7).mean()

# Calculate trend
from scipy import stats
x = np.arange(len(daily))
slope, intercept, r_value, p_value, std_err = stats.linregress(
    x[~np.isnan(daily['quantity'].values)],
    daily['quantity'].values[~np.isnan(daily['quantity'].values)]
)

trend_direction = "INCREASING" if slope > 0 else "DECREASING"
print(f"\nProduction Trend: {trend_direction}")
print(f"  Slope: {slope:.1f} units/day")
print(f"  R-squared: {r_value**2:.3f}")

# Weekly comparison
weekly = df.groupby('week')['quantity'].sum()
week_over_week = weekly.pct_change() * 100

print(f"\nWeek-over-Week Growth (last 4 weeks):")
for week in weekly.index[-4:]:
    growth = week_over_week.get(week, 0)
    arrow = "↑" if growth > 0 else "↓" if growth < 0 else "→"
    print(f"  Week {week}: {weekly[week]:,} units {arrow} {growth:+.1f}%")

# =============================================================================
# 4. QUALITY ANALYSIS
# =============================================================================

print("\n" + "=" * 60)
print("QUALITY ANALYSIS")
print("=" * 60)

# Best and worst performers
print("\nBest Performers (Lowest Defect Rate):")
combo_quality = df.groupby(['product', 'line']).agg({
    'quantity': 'sum',
    'defects': 'sum'
})
combo_quality['defect_rate'] = combo_quality['defects'] / combo_quality['quantity'] * 100
combo_quality = combo_quality.sort_values('defect_rate')

for i, (idx, row) in enumerate(combo_quality.head(3).iterrows()):
    print(f"  {i+1}. {idx[0]} - {idx[1]}: {row['defect_rate']:.2f}%")

print("\nWorst Performers (Highest Defect Rate):")
for i, (idx, row) in enumerate(combo_quality.tail(3).iloc[::-1].iterrows()):
    print(f"  {i+1}. {idx[0]} - {idx[1]}: {row['defect_rate']:.2f}%")

# Shift analysis
print("\nDefect Rate by Shift:")
shift_quality = df.groupby('shift').agg({
    'quantity': 'sum',
    'defects': 'sum'
})
shift_quality['defect_rate'] = shift_quality['defects'] / shift_quality['quantity'] * 100

for shift in shifts:
    rate = shift_quality.loc[shift, 'defect_rate']
    status = "GOOD" if rate < 2 else "ACCEPTABLE" if rate < 3 else "NEEDS ATTENTION"
    print(f"  {shift:<12}: {rate:.2f}% [{status}]")

# =============================================================================
# 5. ALERTS AND RECOMMENDATIONS
# =============================================================================

print("\n" + "=" * 60)
print("ALERTS AND RECOMMENDATIONS")
print("=" * 60)

alerts = []

# Check for high defect rates
high_defect = combo_quality[combo_quality['defect_rate'] > 3]
if len(high_defect) > 0:
    for idx in high_defect.index:
        alerts.append(f"⚠ High defect rate: {idx[0]} on {idx[1]} ({high_defect.loc[idx, 'defect_rate']:.1f}%)")

# Check for declining production
if slope < -10:
    alerts.append(f"⚠ Production declining at {abs(slope):.1f} units/day")

# Check shift performance
worst_shift = shift_quality['defect_rate'].idxmax()
if shift_quality.loc[worst_shift, 'defect_rate'] > 2.5:
    alerts.append(f"⚠ {worst_shift} shift has elevated defect rate")

if alerts:
    print("\nActive Alerts:")
    for alert in alerts:
        print(f"  {alert}")
else:
    print("\n✓ No active alerts")

# Recommendations
print("\nRecommendations:")
recommendations = [
    f"Focus quality improvement on worst performer: {combo_quality.index[-1][0]} - {combo_quality.index[-1][1]}",
    f"Investigate {worst_shift} shift processes",
    f"Best practice sharing from {combo_quality.index[0][0]} - {combo_quality.index[0][1]}"
]
for i, rec in enumerate(recommendations, 1):
    print(f"  {i}. {rec}")

# =============================================================================
# 6. VISUALIZATION
# =============================================================================

print("\n" + "=" * 60)
print("GENERATING DASHBOARD VISUALIZATIONS...")
print("=" * 60)

fig = plt.figure(figsize=(16, 12))

# 1. Production trend
ax1 = plt.subplot(2, 3, 1)
ax1.plot(daily.index, daily['quantity'], 'b-', alpha=0.5, linewidth=1)
ax1.plot(daily.index, daily['rolling_7d'], 'b-', linewidth=2, label='7-day avg')
ax1.axhline(y=daily['quantity'].mean(), color='red', linestyle='--', alpha=0.7, label='Average')
ax1.set_title('Daily Production Trend', fontweight='bold')
ax1.set_xlabel('Date')
ax1.set_ylabel('Units')
ax1.legend()
ax1.tick_params(axis='x', rotation=45)

# 2. Production by product (pie)
ax2 = plt.subplot(2, 3, 2)
product_totals = df.groupby('product')['quantity'].sum()
colors = plt.cm.Set3(np.linspace(0, 1, len(products)))
ax2.pie(product_totals, labels=product_totals.index, autopct='%1.1f%%',
        colors=colors, startangle=90)
ax2.set_title('Production by Product', fontweight='bold')

# 3. Defect rate by line
ax3 = plt.subplot(2, 3, 3)
line_rates = line_summary['defect_rate']
colors = ['green' if r < 2 else 'orange' if r < 3 else 'red' for r in line_rates]
bars = ax3.bar(line_rates.index, line_rates.values, color=colors, alpha=0.7)
ax3.axhline(y=2.0, color='red', linestyle='--', alpha=0.7, label='Target: 2%')
ax3.set_title('Defect Rate by Line', fontweight='bold')
ax3.set_ylabel('Defect Rate (%)')
ax3.legend()

# 4. Weekly production
ax4 = plt.subplot(2, 3, 4)
weekly_data = weekly.tail(12)
colors = plt.cm.Blues(np.linspace(0.4, 0.8, len(weekly_data)))
ax4.bar(range(len(weekly_data)), weekly_data.values, color=colors)
ax4.set_xticks(range(len(weekly_data)))
ax4.set_xticklabels([f'W{w}' for w in weekly_data.index])
ax4.set_title('Weekly Production (Last 12 Weeks)', fontweight='bold')
ax4.set_ylabel('Units')

# 5. Shift comparison
ax5 = plt.subplot(2, 3, 5)
shift_prod = df.groupby('shift')['quantity'].sum()
shift_defects = shift_quality['defect_rate']
x = np.arange(len(shifts))
width = 0.35
bars1 = ax5.bar(x - width/2, shift_prod/1000, width, label='Production (thousands)', color='steelblue')
ax5_twin = ax5.twinx()
bars2 = ax5_twin.bar(x + width/2, shift_defects, width, label='Defect Rate (%)', color='coral')
ax5.set_xticks(x)
ax5.set_xticklabels(shifts)
ax5.set_ylabel('Production (thousands)')
ax5_twin.set_ylabel('Defect Rate (%)')
ax5.set_title('Shift Performance', fontweight='bold')
ax5.legend(loc='upper left')
ax5_twin.legend(loc='upper right')

# 6. KPI Summary
ax6 = plt.subplot(2, 3, 6)
ax6.axis('off')
kpi_text = f"""
PRODUCTION DASHBOARD SUMMARY
{'='*40}

Total Production:    {total_production:>12,} units
Total Defects:       {total_defects:>12,} units
Overall Defect Rate: {overall_defect_rate:>12.2f}%

Best Product:        {product_summary['quantity'].idxmax():>12}
Best Line:           {line_summary['quantity'].idxmax():>12}

Active Alerts:       {len(alerts):>12}

Last Updated: {datetime.now().strftime('%Y-%m-%d %H:%M')}
"""
ax6.text(0.1, 0.5, kpi_text, fontsize=11, family='monospace',
         verticalalignment='center',
         bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

plt.suptitle('Production Analytics Dashboard', fontsize=14, fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig('/Users/jdiestra/Development/Projects/Antony/python-projects/06_projects/production_dashboard/dashboard.png',
            dpi=150, bbox_inches='tight')
plt.close()

print("\n✓ Dashboard saved to dashboard.png")

# =============================================================================
# 7. EXPORT REPORTS
# =============================================================================

print("\nExporting reports...")

# Daily summary
daily_report = daily.reset_index()
daily_report.to_csv('/Users/jdiestra/Development/Projects/Antony/python-projects/06_projects/production_dashboard/daily_summary.csv', index=False)

# Product summary
product_summary.to_csv('/Users/jdiestra/Development/Projects/Antony/python-projects/06_projects/production_dashboard/product_summary.csv')

# Quality report
combo_quality.to_csv('/Users/jdiestra/Development/Projects/Antony/python-projects/06_projects/production_dashboard/quality_report.csv')

print("✓ Reports exported:")
print("  - daily_summary.csv")
print("  - product_summary.csv")
print("  - quality_report.csv")

print("\n" + "=" * 60)
print("✓ Production Analytics Dashboard Complete!")
print("=" * 60)
