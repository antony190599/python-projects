"""
Process Optimization
====================
Tools for analyzing and optimizing production processes.
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# =============================================================================
# 1. OVERALL EQUIPMENT EFFECTIVENESS (OEE)
# =============================================================================

print("=== Process Optimization Tools ===\n")
print("=" * 60)
print("OVERALL EQUIPMENT EFFECTIVENESS (OEE)")
print("=" * 60)


def calculate_oee(available_time, planned_downtime, unplanned_downtime,
                  ideal_cycle_time, total_pieces, good_pieces):
    """
    Calculate OEE and its components.

    OEE = Availability × Performance × Quality

    Returns: dict with all metrics
    """
    # Availability
    operating_time = available_time - planned_downtime - unplanned_downtime
    availability = operating_time / (available_time - planned_downtime)

    # Performance
    theoretical_output = operating_time / ideal_cycle_time
    performance = total_pieces / theoretical_output if theoretical_output > 0 else 0

    # Quality
    quality = good_pieces / total_pieces if total_pieces > 0 else 0

    # OEE
    oee = availability * performance * quality

    return {
        'availability': availability * 100,
        'performance': performance * 100,
        'quality': quality * 100,
        'oee': oee * 100,
        'operating_time': operating_time,
        'theoretical_output': theoretical_output
    }


# Example: Production line analysis
print("\nProduction Line OEE Analysis")
print("-" * 60)

# Shift data (8-hour shift = 480 minutes)
available_time = 480  # minutes
planned_downtime = 30  # breaks, meetings
unplanned_downtime = 45  # breakdowns, changeovers
ideal_cycle_time = 0.5  # minutes per piece
total_pieces = 750
good_pieces = 720

results = calculate_oee(available_time, planned_downtime, unplanned_downtime,
                        ideal_cycle_time, total_pieces, good_pieces)

print(f"  Available Time: {available_time} min")
print(f"  Planned Downtime: {planned_downtime} min")
print(f"  Unplanned Downtime: {unplanned_downtime} min")
print(f"  Operating Time: {results['operating_time']} min")
print(f"\n  Total Pieces: {total_pieces}")
print(f"  Good Pieces: {good_pieces}")
print(f"  Ideal Cycle Time: {ideal_cycle_time} min/piece")

print(f"\nOEE Components:")
print(f"  Availability: {results['availability']:.1f}%")
print(f"  Performance: {results['performance']:.1f}%")
print(f"  Quality: {results['quality']:.1f}%")
print(f"\n  OEE: {results['oee']:.1f}%")

# OEE benchmarks
if results['oee'] >= 85:
    level = "World Class"
elif results['oee'] >= 75:
    level = "Good"
elif results['oee'] >= 65:
    level = "Average"
else:
    level = "Needs Improvement"
print(f"  Level: {level}")

# =============================================================================
# 2. CYCLE TIME ANALYSIS
# =============================================================================

print("\n" + "=" * 60)
print("CYCLE TIME ANALYSIS")
print("=" * 60)

# Simulate cycle time measurements
np.random.seed(42)
cycle_times = np.random.normal(30, 3, 100)  # Target: 30 seconds

print(f"\nCycle Time Statistics (n={len(cycle_times)}):")
print(f"  Mean: {np.mean(cycle_times):.2f} sec")
print(f"  Std Dev: {np.std(cycle_times):.2f} sec")
print(f"  Min: {np.min(cycle_times):.2f} sec")
print(f"  Max: {np.max(cycle_times):.2f} sec")
print(f"  Target: 30.00 sec")

# Calculate capability
target = 30
usl = 36  # Upper spec limit
lsl = 24  # Lower spec limit

mean = np.mean(cycle_times)
std = np.std(cycle_times, ddof=1)

cp = (usl - lsl) / (6 * std)
cpk = min((usl - mean) / (3 * std), (mean - lsl) / (3 * std))

print(f"\nProcess Capability:")
print(f"  Cp: {cp:.2f}")
print(f"  Cpk: {cpk:.2f}")

# Identify bottlenecks
above_target = np.sum(cycle_times > target)
print(f"\n  Cycles above target: {above_target} ({above_target/len(cycle_times)*100:.1f}%)")

# =============================================================================
# 3. WASTE ANALYSIS (LEAN)
# =============================================================================

print("\n" + "=" * 60)
print("WASTE ANALYSIS (7 WASTES)")
print("=" * 60)

# Sample waste data
waste_data = {
    'Waste Type': ['Transport', 'Inventory', 'Motion', 'Waiting',
                   'Overproduction', 'Over-processing', 'Defects'],
    'Hours/Week': [8, 12, 5, 15, 6, 10, 4],
    'Cost/Hour': [50, 30, 40, 60, 45, 55, 80]
}

waste_df = pd.DataFrame(waste_data)
waste_df['Weekly Cost'] = waste_df['Hours/Week'] * waste_df['Cost/Hour']
waste_df = waste_df.sort_values('Weekly Cost', ascending=False)

print("\nWeekly Waste Analysis:")
print(waste_df.to_string(index=False))

total_waste = waste_df['Weekly Cost'].sum()
print(f"\nTotal Weekly Waste Cost: ${total_waste:,.2f}")
print(f"Projected Annual Cost: ${total_waste * 52:,.2f}")

# Pareto analysis
waste_df['Cumulative %'] = waste_df['Weekly Cost'].cumsum() / total_waste * 100
print("\nPareto Analysis (80/20):")
vital_few = waste_df[waste_df['Cumulative %'] <= 80]
print(f"Focus on: {', '.join(vital_few['Waste Type'].tolist())}")

# =============================================================================
# 4. TAKT TIME CALCULATION
# =============================================================================

print("\n" + "=" * 60)
print("TAKT TIME ANALYSIS")
print("=" * 60)


def calculate_takt_time(available_time_min, customer_demand):
    """Calculate takt time - the pace of production."""
    return available_time_min / customer_demand if customer_demand > 0 else 0


# Production parameters
shift_hours = 8
breaks_min = 30
daily_demand = 500

available_min = (shift_hours * 60) - breaks_min
takt_time = calculate_takt_time(available_min, daily_demand)

print(f"\nTakt Time Calculation:")
print(f"  Shift Duration: {shift_hours} hours")
print(f"  Breaks: {breaks_min} min")
print(f"  Available Time: {available_min} min")
print(f"  Daily Demand: {daily_demand} units")
print(f"\n  Takt Time: {takt_time:.2f} min/unit ({takt_time*60:.1f} sec/unit)")

# Compare with cycle time
actual_cycle = 0.85  # minutes
print(f"  Actual Cycle Time: {actual_cycle:.2f} min/unit")

if actual_cycle <= takt_time:
    print(f"  Status: ✓ Meeting demand (buffer: {(takt_time-actual_cycle)/takt_time*100:.1f}%)")
else:
    print(f"  Status: ✗ Behind demand (gap: {(actual_cycle-takt_time)/takt_time*100:.1f}%)")

# =============================================================================
# 5. BOTTLENECK ANALYSIS
# =============================================================================

print("\n" + "=" * 60)
print("BOTTLENECK ANALYSIS")
print("=" * 60)

# Process steps with cycle times
process_steps = pd.DataFrame({
    'Step': ['Mixing', 'Heating', 'Cooling', 'Filling', 'Capping', 'Labeling', 'Packaging'],
    'Cycle Time (min)': [2.0, 5.0, 4.0, 1.5, 0.8, 0.5, 2.5],
    'Capacity/Hour': [30, 12, 15, 40, 75, 120, 24]
})

process_steps['Capacity/Hour'] = 60 / process_steps['Cycle Time (min)']
process_steps = process_steps.round(1)

print("\nProcess Flow Analysis:")
print(process_steps.to_string(index=False))

# Identify bottleneck
bottleneck_idx = process_steps['Capacity/Hour'].idxmin()
bottleneck = process_steps.loc[bottleneck_idx]

print(f"\n⚠ Bottleneck: {bottleneck['Step']}")
print(f"  Cycle Time: {bottleneck['Cycle Time (min)']} min")
print(f"  Capacity: {bottleneck['Capacity/Hour']:.1f} units/hour")
print(f"  System capacity limited to: {bottleneck['Capacity/Hour']:.1f} units/hour")

# Calculate utilization
system_capacity = bottleneck['Capacity/Hour']
for idx, row in process_steps.iterrows():
    utilization = (system_capacity / row['Capacity/Hour']) * 100
    process_steps.loc[idx, 'Utilization %'] = utilization

print("\nStep Utilization:")
print(process_steps[['Step', 'Capacity/Hour', 'Utilization %']].to_string(index=False))

# =============================================================================
# 6. LINE BALANCING
# =============================================================================

print("\n" + "=" * 60)
print("LINE BALANCING")
print("=" * 60)

# Tasks and times
tasks = pd.DataFrame({
    'Task': ['A', 'B', 'C', 'D', 'E', 'F', 'G'],
    'Time (sec)': [45, 30, 60, 25, 40, 35, 50],
    'Predecessors': ['', 'A', 'A', 'B', 'B,C', 'D', 'E,F']
})

total_time = tasks['Time (sec)'].sum()
takt_sec = 60  # seconds

# Calculate number of workstations needed
min_stations = np.ceil(total_time / takt_sec)

print(f"\nLine Balancing Analysis:")
print(f"  Total Task Time: {total_time} sec")
print(f"  Takt Time: {takt_sec} sec")
print(f"  Minimum Stations: {min_stations:.0f}")

# Simple line balance
print("\nTask Assignments:")
print(tasks[['Task', 'Time (sec)', 'Predecessors']].to_string(index=False))

# Calculate efficiency
actual_stations = 5
line_efficiency = (total_time / (actual_stations * takt_sec)) * 100
balance_delay = 100 - line_efficiency

print(f"\nWith {actual_stations} stations:")
print(f"  Line Efficiency: {line_efficiency:.1f}%")
print(f"  Balance Delay: {balance_delay:.1f}%")

# =============================================================================
# 7. SIX SIGMA METRICS
# =============================================================================

print("\n" + "=" * 60)
print("SIX SIGMA METRICS")
print("=" * 60)


def calculate_sigma_level(defects, opportunities, units):
    """Calculate sigma level from defects."""
    dpo = defects / (opportunities * units)
    dpmo = dpo * 1_000_000

    # Approximate sigma level
    sigma_table = [
        (690000, 1), (308537, 2), (66807, 3),
        (6210, 4), (233, 5), (3.4, 6)
    ]

    sigma = 1
    for dpmo_threshold, level in sigma_table:
        if dpmo <= dpmo_threshold:
            sigma = level

    return dpmo, sigma


# Example: Product quality
units_produced = 10000
defects_found = 150
opportunities_per_unit = 5

dpmo, sigma = calculate_sigma_level(defects_found, opportunities_per_unit, units_produced)

print(f"\nSix Sigma Analysis:")
print(f"  Units Produced: {units_produced:,}")
print(f"  Defects Found: {defects_found}")
print(f"  Opportunities/Unit: {opportunities_per_unit}")
print(f"\n  DPMO: {dpmo:,.0f}")
print(f"  Sigma Level: {sigma}")
print(f"  Yield: {(1 - defects_found/units_produced)*100:.2f}%")

# =============================================================================
# 8. VISUALIZATION
# =============================================================================

print("\n" + "=" * 60)
print("GENERATING VISUALIZATIONS...")
print("=" * 60)

fig, axes = plt.subplots(2, 2, figsize=(14, 10))

# 1. OEE Components
ax1 = axes[0, 0]
oee_components = ['Availability', 'Performance', 'Quality', 'OEE']
oee_values = [results['availability'], results['performance'],
              results['quality'], results['oee']]
colors = ['steelblue', 'coral', 'green', 'purple']
bars = ax1.bar(oee_components, oee_values, color=colors, alpha=0.7)
ax1.axhline(y=85, color='red', linestyle='--', label='World Class (85%)')
ax1.set_ylim(0, 100)
ax1.set_title('OEE Analysis', fontweight='bold')
ax1.set_ylabel('Percentage (%)')
ax1.legend()

# 2. Cycle Time Distribution
ax2 = axes[0, 1]
ax2.hist(cycle_times, bins=20, color='steelblue', edgecolor='white', alpha=0.7)
ax2.axvline(x=target, color='green', linestyle='-', linewidth=2, label='Target')
ax2.axvline(x=lsl, color='red', linestyle='--', label='LSL/USL')
ax2.axvline(x=usl, color='red', linestyle='--')
ax2.set_title('Cycle Time Distribution', fontweight='bold')
ax2.set_xlabel('Cycle Time (seconds)')
ax2.legend()

# 3. Waste Pareto
ax3 = axes[1, 0]
waste_sorted = waste_df.sort_values('Weekly Cost', ascending=True)
ax3.barh(waste_sorted['Waste Type'], waste_sorted['Weekly Cost'], color='coral', alpha=0.7)
ax3.set_title('Waste Analysis (Weekly Cost)', fontweight='bold')
ax3.set_xlabel('Cost ($)')

# 4. Process Capacity
ax4 = axes[1, 1]
ax4.bar(process_steps['Step'], process_steps['Capacity/Hour'], color='steelblue', alpha=0.7)
ax4.axhline(y=system_capacity, color='red', linestyle='--', label='System Capacity')
ax4.set_title('Process Capacity by Step', fontweight='bold')
ax4.set_ylabel('Units/Hour')
ax4.tick_params(axis='x', rotation=45)
ax4.legend()

plt.suptitle('Process Optimization Dashboard', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig('/Users/jdiestra/Development/Projects/Antony/python-projects/05_industry_applications/production_industry/process_optimization/optimization_dashboard.png', dpi=100)
plt.close()

print("✓ Dashboard saved to optimization_dashboard.png")

print("\n" + "=" * 60)
print("✓ Process Optimization Analysis Complete!")
print("=" * 60)
