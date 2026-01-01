"""
Production Planning
===================
Tools for production scheduling and capacity planning.
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime, timedelta

# =============================================================================
# 1. DEMAND FORECASTING
# =============================================================================

print("=== Production Planning System ===\n")
print("=" * 60)
print("DEMAND FORECASTING")
print("=" * 60)

# Historical monthly sales data
np.random.seed(42)
months = pd.date_range('2023-01-01', periods=12, freq='ME')
base_demand = 10000
seasonality = [0.8, 0.85, 0.95, 1.0, 1.1, 1.2, 1.15, 1.1, 1.0, 0.95, 1.0, 1.3]
historical = [int(base_demand * s + np.random.normal(0, 500)) for s in seasonality]

demand_df = pd.DataFrame({
    'Month': months,
    'Actual': historical
})

print("\nHistorical Demand:")
print(demand_df.to_string(index=False))


# Simple Moving Average forecast
def moving_average_forecast(data, periods=3):
    """Calculate moving average forecast."""
    return data.rolling(window=periods).mean()


# Exponential Smoothing
def exponential_smoothing(data, alpha=0.3):
    """Simple exponential smoothing forecast."""
    forecast = [data.iloc[0]]
    for i in range(1, len(data)):
        forecast.append(alpha * data.iloc[i-1] + (1 - alpha) * forecast[-1])
    return pd.Series(forecast, index=data.index)


demand_df['MA_3'] = moving_average_forecast(demand_df['Actual'], 3)
demand_df['ES'] = exponential_smoothing(demand_df['Actual'], 0.3)

# Forecast next 3 months
last_ma = demand_df['MA_3'].iloc[-1]
last_es = demand_df['ES'].iloc[-1]

print(f"\nForecast for Next Quarter:")
print(f"  Moving Average (3-month): {last_ma:,.0f} units/month")
print(f"  Exponential Smoothing: {last_es:,.0f} units/month")

# =============================================================================
# 2. CAPACITY PLANNING
# =============================================================================

print("\n" + "=" * 60)
print("CAPACITY PLANNING")
print("=" * 60)

# Production parameters
working_days_per_month = 22
shifts_per_day = 2
hours_per_shift = 8
efficiency = 0.85  # OEE
units_per_hour = 50

# Calculate capacity
hours_per_month = working_days_per_month * shifts_per_day * hours_per_shift
theoretical_capacity = hours_per_month * units_per_hour
actual_capacity = theoretical_capacity * efficiency

print(f"\nCapacity Calculation:")
print(f"  Working days/month: {working_days_per_month}")
print(f"  Shifts/day: {shifts_per_day}")
print(f"  Hours/shift: {hours_per_shift}")
print(f"  Production rate: {units_per_hour} units/hour")
print(f"  OEE: {efficiency*100}%")
print(f"\n  Theoretical capacity: {theoretical_capacity:,} units/month")
print(f"  Actual capacity: {actual_capacity:,.0f} units/month")

# Capacity vs Demand
forecast_demand = 11000  # units
utilization = (forecast_demand / actual_capacity) * 100

print(f"\nCapacity Analysis:")
print(f"  Forecast demand: {forecast_demand:,} units")
print(f"  Capacity utilization: {utilization:.1f}%")

if utilization > 100:
    shortage = forecast_demand - actual_capacity
    print(f"  ⚠ Capacity shortage: {shortage:,.0f} units")
    overtime_hours = shortage / units_per_hour
    print(f"  Overtime needed: {overtime_hours:.1f} hours")
elif utilization > 85:
    print("  Status: Near capacity - monitor closely")
else:
    buffer = actual_capacity - forecast_demand
    print(f"  Buffer capacity: {buffer:,.0f} units")

# =============================================================================
# 3. MASTER PRODUCTION SCHEDULE (MPS)
# =============================================================================

print("\n" + "=" * 60)
print("MASTER PRODUCTION SCHEDULE")
print("=" * 60)

# Products and weekly demand
products = ['Degreaser', 'Sanitizer', 'Floor Cleaner']
weekly_demand = {
    'Degreaser': [500, 550, 480, 520],
    'Sanitizer': [400, 420, 380, 410],
    'Floor Cleaner': [600, 580, 620, 590]
}

# Create MPS
weeks = ['Week 1', 'Week 2', 'Week 3', 'Week 4']
mps_data = []

for product in products:
    for i, week in enumerate(weeks):
        demand = weekly_demand[product][i]
        # Simple lot sizing: produce to meet demand
        mps_data.append({
            'Product': product,
            'Week': week,
            'Demand': demand,
            'Planned Production': demand,
            'Planned Inventory': 100  # Safety stock
        })

mps_df = pd.DataFrame(mps_data)
mps_pivot = mps_df.pivot(index='Product', columns='Week', values='Planned Production')

print("\nMaster Production Schedule (units):")
print(mps_pivot.to_string())

# Weekly totals
weekly_totals = mps_df.groupby('Week')['Planned Production'].sum()
print(f"\nWeekly Production Totals:")
for week, total in weekly_totals.items():
    print(f"  {week}: {total:,} units")

# =============================================================================
# 4. MATERIAL REQUIREMENTS PLANNING (MRP)
# =============================================================================

print("\n" + "=" * 60)
print("MATERIAL REQUIREMENTS PLANNING (MRP)")
print("=" * 60)

# Bill of Materials (BOM) for Degreaser
bom = {
    'Degreaser': {
        'Water': 0.80,  # kg per unit
        'Surfactant': 0.10,
        'Sodium Hydroxide': 0.05,
        'Additives': 0.05
    }
}

# Current inventory
inventory = {
    'Water': 5000,
    'Surfactant': 800,
    'Sodium Hydroxide': 400,
    'Additives': 300
}

# Lead times (weeks)
lead_times = {
    'Water': 1,
    'Surfactant': 2,
    'Sodium Hydroxide': 2,
    'Additives': 1
}

# Calculate requirements for Week 1 Degreaser production
production_qty = weekly_demand['Degreaser'][0]

print(f"\nMRP for Degreaser - Week 1 (Production: {production_qty} units)")
print("-" * 60)
print(f"{'Material':<20} {'Required':>10} {'On Hand':>10} {'Net Req':>10} {'Lead Time':>10}")
print("-" * 60)

for material, qty_per_unit in bom['Degreaser'].items():
    required = production_qty * qty_per_unit
    on_hand = inventory[material]
    net_requirement = max(0, required - on_hand)
    lt = lead_times[material]
    print(f"{material:<20} {required:>10.1f} {on_hand:>10} {net_requirement:>10.1f} {lt:>10} weeks")

# =============================================================================
# 5. PRODUCTION SCHEDULING
# =============================================================================

print("\n" + "=" * 60)
print("PRODUCTION SCHEDULING")
print("=" * 60)

# Jobs with processing times and due dates
jobs = pd.DataFrame({
    'Job': ['J1', 'J2', 'J3', 'J4', 'J5'],
    'Product': ['Degreaser', 'Sanitizer', 'Floor Cleaner', 'Degreaser', 'Sanitizer'],
    'Processing Time (hr)': [4, 3, 5, 4, 3],
    'Due Date (hr)': [8, 6, 15, 12, 10],
    'Priority': [2, 1, 3, 2, 1]
})

print("\nJobs to Schedule:")
print(jobs.to_string(index=False))

# Shortest Processing Time (SPT) rule
spt_order = jobs.sort_values('Processing Time (hr)')
print("\nSPT Schedule (Shortest Processing Time):")
cumulative = 0
for _, job in spt_order.iterrows():
    cumulative += job['Processing Time (hr)']
    late = cumulative > job['Due Date (hr)']
    status = "LATE" if late else "On Time"
    print(f"  {job['Job']}: Complete at hour {cumulative} (Due: {job['Due Date (hr)']}) - {status}")

# Earliest Due Date (EDD) rule
edd_order = jobs.sort_values('Due Date (hr)')
print("\nEDD Schedule (Earliest Due Date):")
cumulative = 0
late_jobs = 0
for _, job in edd_order.iterrows():
    cumulative += job['Processing Time (hr)']
    late = cumulative > job['Due Date (hr)']
    if late:
        late_jobs += 1
    status = "LATE" if late else "On Time"
    print(f"  {job['Job']}: Complete at hour {cumulative} (Due: {job['Due Date (hr)']}) - {status}")

print(f"\nLate jobs with EDD: {late_jobs}")

# =============================================================================
# 6. SHIFT PLANNING
# =============================================================================

print("\n" + "=" * 60)
print("SHIFT PLANNING")
print("=" * 60)

# Weekly shift requirements
days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
shift_requirements = [10, 10, 10, 10, 10, 5, 0]  # Workers needed

# Available workers
workers = ['W1', 'W2', 'W3', 'W4', 'W5', 'W6', 'W7', 'W8', 'W9', 'W10', 'W11', 'W12']
worker_availability = {}

np.random.seed(42)
for worker in workers:
    # Each worker available 5 days per week
    available_days = np.random.choice(days[:6], 5, replace=False).tolist()
    worker_availability[worker] = available_days

print("Shift Requirements:")
for day, req in zip(days, shift_requirements):
    available = sum(1 for w in workers if day in worker_availability[w])
    status = "✓" if available >= req else "⚠ Shortage"
    print(f"  {day}: {req} needed, {available} available {status}")

# =============================================================================
# 7. PRODUCTION DASHBOARD
# =============================================================================

print("\n" + "=" * 60)
print("GENERATING VISUALIZATIONS...")
print("=" * 60)

fig, axes = plt.subplots(2, 2, figsize=(14, 10))

# 1. Demand Forecast
ax1 = axes[0, 0]
ax1.plot(demand_df['Month'], demand_df['Actual'], 'b-o', label='Actual', linewidth=2)
ax1.plot(demand_df['Month'], demand_df['MA_3'], 'r--', label='MA(3)', linewidth=2)
ax1.plot(demand_df['Month'], demand_df['ES'], 'g--', label='Exp Smooth', linewidth=2)
ax1.set_title('Demand History and Forecast', fontweight='bold')
ax1.set_xlabel('Month')
ax1.set_ylabel('Units')
ax1.legend()
ax1.tick_params(axis='x', rotation=45)

# 2. Capacity vs Demand
ax2 = axes[0, 1]
months_future = ['Jan', 'Feb', 'Mar', 'Apr']
demands = [9500, 10500, 11000, 10800]
ax2.bar(months_future, demands, color='steelblue', alpha=0.7, label='Demand')
ax2.axhline(y=actual_capacity, color='red', linestyle='--', linewidth=2, label='Capacity')
ax2.set_title('Capacity vs Demand', fontweight='bold')
ax2.set_ylabel('Units')
ax2.legend()

# 3. MPS by Product
ax3 = axes[1, 0]
x = np.arange(len(weeks))
width = 0.25
for i, product in enumerate(products):
    values = mps_pivot.loc[product].values
    ax3.bar(x + i*width, values, width, label=product, alpha=0.7)
ax3.set_xticks(x + width)
ax3.set_xticklabels(weeks)
ax3.set_title('Master Production Schedule', fontweight='bold')
ax3.set_ylabel('Units')
ax3.legend()

# 4. Job Schedule Gantt
ax4 = axes[1, 1]
colors = plt.cm.Set3(np.linspace(0, 1, len(jobs)))
y_pos = 0
cumulative = 0
for i, (_, job) in enumerate(spt_order.iterrows()):
    start = cumulative
    duration = job['Processing Time (hr)']
    ax4.barh(y_pos, duration, left=start, color=colors[i], alpha=0.7)
    ax4.text(start + duration/2, y_pos, job['Job'], ha='center', va='center')
    cumulative += duration
    y_pos += 1

ax4.set_yticks([])
ax4.set_xlabel('Hours')
ax4.set_title('Production Schedule (SPT)', fontweight='bold')

plt.suptitle('Production Planning Dashboard', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig('/Users/jdiestra/Development/Projects/Antony/python-projects/05_industry_applications/production_industry/production_planning/planning_dashboard.png', dpi=100)
plt.close()

print("✓ Dashboard saved to planning_dashboard.png")

print("\n" + "=" * 60)
print("✓ Production Planning Complete!")
print("=" * 60)
