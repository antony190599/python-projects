"""
Statistical Quality Control (SQC)
=================================
Statistical methods for monitoring and controlling production quality.
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# =============================================================================
# 1. CONTROL CHARTS - X-BAR AND R CHARTS
# =============================================================================

print("=== Control Charts ===\n")

# Generate sample data: 25 subgroups of 5 samples each
np.random.seed(42)
n_subgroups = 25
sample_size = 5

# Normal process data
data = np.random.normal(100, 2, (n_subgroups, sample_size))

# Add some out-of-control points
data[10] += 3  # Shift in mean
data[20] += 4  # Another shift

# Calculate statistics
x_bar = data.mean(axis=1)  # Subgroup means
R = data.max(axis=1) - data.min(axis=1)  # Subgroup ranges

# Control chart constants for n=5
A2 = 0.577
D3 = 0
D4 = 2.114

# Calculate control limits
X_bar_bar = x_bar.mean()
R_bar = R.mean()

UCL_xbar = X_bar_bar + A2 * R_bar
LCL_xbar = X_bar_bar - A2 * R_bar
UCL_R = D4 * R_bar
LCL_R = D3 * R_bar

print("X-bar Chart Statistics:")
print(f"  Center Line (X-bar-bar): {X_bar_bar:.3f}")
print(f"  Upper Control Limit: {UCL_xbar:.3f}")
print(f"  Lower Control Limit: {LCL_xbar:.3f}")

print(f"\nR Chart Statistics:")
print(f"  Center Line (R-bar): {R_bar:.3f}")
print(f"  Upper Control Limit: {UCL_R:.3f}")
print(f"  Lower Control Limit: {LCL_R:.3f}")

# Identify out-of-control points
ooc_xbar = (x_bar > UCL_xbar) | (x_bar < LCL_xbar)
ooc_R = (R > UCL_R) | (R < LCL_R)

print(f"\nOut-of-control subgroups (X-bar): {np.where(ooc_xbar)[0] + 1}")
print(f"Out-of-control subgroups (R): {np.where(ooc_R)[0] + 1}")

# Plot control charts
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8))

# X-bar chart
subgroups = np.arange(1, n_subgroups + 1)
ax1.plot(subgroups, x_bar, 'b-o', markersize=6)
ax1.axhline(y=X_bar_bar, color='green', linewidth=2, label='Center Line')
ax1.axhline(y=UCL_xbar, color='red', linewidth=2, linestyle='--', label='UCL')
ax1.axhline(y=LCL_xbar, color='red', linewidth=2, linestyle='--', label='LCL')
ax1.scatter(subgroups[ooc_xbar], x_bar[ooc_xbar], color='red', s=100, zorder=5, label='Out of Control')
ax1.set_xlabel('Subgroup')
ax1.set_ylabel('X-bar')
ax1.set_title('X-bar Control Chart')
ax1.legend()
ax1.grid(True, alpha=0.3)

# R chart
ax2.plot(subgroups, R, 'b-o', markersize=6)
ax2.axhline(y=R_bar, color='green', linewidth=2, label='Center Line')
ax2.axhline(y=UCL_R, color='red', linewidth=2, linestyle='--', label='UCL')
ax2.axhline(y=LCL_R, color='red', linewidth=2, linestyle='--', label='LCL')
ax2.scatter(subgroups[ooc_R], R[ooc_R], color='red', s=100, zorder=5, label='Out of Control')
ax2.set_xlabel('Subgroup')
ax2.set_ylabel('Range')
ax2.set_title('R Control Chart')
ax2.legend()
ax2.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('/Users/jdiestra/Development/Projects/Antony/python-projects/05_industry_applications/production_industry/quality_control/control_charts.png', dpi=100)
plt.close()
print("\nSaved: control_charts.png")

# =============================================================================
# 2. PROCESS CAPABILITY ANALYSIS
# =============================================================================

print("\n=== Process Capability Analysis ===\n")

# Sample data
np.random.seed(42)
measurements = np.random.normal(100, 2, 100)

# Specifications
LSL = 94  # Lower Specification Limit
USL = 106  # Upper Specification Limit
target = 100

# Calculate statistics
mean = np.mean(measurements)
std = np.std(measurements, ddof=1)

print(f"Process Statistics:")
print(f"  Mean: {mean:.3f}")
print(f"  Std Dev: {std:.3f}")
print(f"  Specifications: {LSL} - {USL}")

# Capability indices
Cp = (USL - LSL) / (6 * std)
Cpu = (USL - mean) / (3 * std)
Cpl = (mean - LSL) / (3 * std)
Cpk = min(Cpu, Cpl)
Cpm = (USL - LSL) / (6 * np.sqrt(std**2 + (mean - target)**2))

print(f"\nCapability Indices:")
print(f"  Cp (Potential): {Cp:.3f}")
print(f"  Cpk (Actual): {Cpk:.3f}")
print(f"  Cpm (Taguchi): {Cpm:.3f}")

# Interpretation
if Cpk >= 1.33:
    capability = "CAPABLE (Cpk >= 1.33)"
elif Cpk >= 1.0:
    capability = "MARGINALLY CAPABLE (1.0 <= Cpk < 1.33)"
else:
    capability = "NOT CAPABLE (Cpk < 1.0)"

print(f"\nProcess Assessment: {capability}")

# Calculate expected defect rate
from scipy import stats
defect_below = stats.norm.cdf(LSL, mean, std) * 100
defect_above = (1 - stats.norm.cdf(USL, mean, std)) * 100
total_defects = defect_below + defect_above
print(f"\nExpected Defect Rate:")
print(f"  Below LSL: {defect_below:.4f}%")
print(f"  Above USL: {defect_above:.4f}%")
print(f"  Total: {total_defects:.4f}%")
print(f"  PPM (Parts Per Million): {total_defects * 10000:.1f}")

# =============================================================================
# 3. PARETO ANALYSIS
# =============================================================================

print("\n=== Pareto Analysis ===\n")

# Defect data
defects = pd.DataFrame({
    'Defect Type': ['Contamination', 'pH Out of Spec', 'Viscosity',
                    'Color Variation', 'Packaging', 'Labeling',
                    'Concentration', 'Other'],
    'Count': [145, 98, 76, 54, 43, 32, 28, 24]
})

# Sort by count
defects = defects.sort_values('Count', ascending=False)
defects['Cumulative'] = defects['Count'].cumsum()
defects['Cumulative %'] = defects['Cumulative'] / defects['Count'].sum() * 100

print("Defect Pareto Analysis:")
print(defects.to_string(index=False))

# Find vital few (80% of defects)
vital_few = defects[defects['Cumulative %'] <= 80]['Defect Type'].tolist()
print(f"\nVital Few (80% of defects): {vital_few}")

# =============================================================================
# 4. MEASUREMENT SYSTEM ANALYSIS (GAGE R&R)
# =============================================================================

print("\n=== Gage R&R Analysis ===\n")

# Simulated data: 3 operators, 10 parts, 3 trials each
np.random.seed(42)
n_operators = 3
n_parts = 10
n_trials = 3

# Generate data with operator and part effects
parts = np.repeat(np.random.normal(100, 5, n_parts), n_operators * n_trials)
operators = np.tile(np.repeat([0, 1, 2], n_trials), n_parts)
operator_effect = np.array([0, 0.5, -0.3])[operators]
measurement_error = np.random.normal(0, 0.5, len(parts))

measurements = parts + operator_effect + measurement_error

df_grr = pd.DataFrame({
    'Part': np.repeat(range(1, n_parts + 1), n_operators * n_trials),
    'Operator': np.tile(np.tile(['A', 'B', 'C'], n_trials), n_parts),
    'Trial': np.tile(list(range(1, n_trials + 1)) * n_operators, n_parts),
    'Measurement': measurements
})

# Calculate variance components
total_var = df_grr['Measurement'].var()
part_var = df_grr.groupby('Part')['Measurement'].mean().var()
repeatability = df_grr.groupby(['Part', 'Operator'])['Measurement'].var().mean()
reproducibility = df_grr.groupby('Operator')['Measurement'].mean().var()

grr_var = repeatability + reproducibility
grr_percent = np.sqrt(grr_var / total_var) * 100

print("Gage R&R Results:")
print(f"  Total Variation: {total_var:.4f}")
print(f"  Repeatability (Equipment): {repeatability:.4f}")
print(f"  Reproducibility (Operator): {reproducibility:.4f}")
print(f"  GRR Variance: {grr_var:.4f}")
print(f"  %GRR: {grr_percent:.2f}%")

if grr_percent < 10:
    assessment = "ACCEPTABLE (<10%)"
elif grr_percent < 30:
    assessment = "MARGINAL (10-30%) - may be acceptable"
else:
    assessment = "UNACCEPTABLE (>30%) - needs improvement"

print(f"\nMeasurement System: {assessment}")

# =============================================================================
# 5. ACCEPTANCE SAMPLING
# =============================================================================

print("\n=== Acceptance Sampling ===\n")

def calculate_oc_curve(n, c, p_range):
    """Calculate Operating Characteristic curve."""
    from scipy.stats import binom
    pa = [binom.cdf(c, n, p) for p in p_range]
    return pa

# Sampling plan: n=50, c=2 (accept if ≤2 defects)
n = 50
c = 2
p_range = np.linspace(0, 0.2, 100)

pa = calculate_oc_curve(n, c, p_range)

# Find key points
aql_index = np.argmin(np.abs(np.array(pa) - 0.95))
ltpd_index = np.argmin(np.abs(np.array(pa) - 0.10))

print(f"Sampling Plan: n={n}, c={c}")
print(f"  AQL (Pa=95%): {p_range[aql_index]*100:.2f}%")
print(f"  LTPD (Pa=10%): {p_range[ltpd_index]*100:.2f}%")

# =============================================================================
# 6. PRACTICAL QUALITY CONTROL SYSTEM
# =============================================================================

print("\n=== Quality Control System ===\n")


class QualityControlSystem:
    """Complete quality control system for production."""

    def __init__(self, specs):
        self.specs = specs  # {'parameter': (LSL, USL, target)}
        self.data = []

    def add_measurement(self, batch_id, measurements):
        """Add batch measurements."""
        record = {
            'batch_id': batch_id,
            'measurements': measurements,
            'timestamp': pd.Timestamp.now()
        }
        self.data.append(record)
        return self.evaluate_batch(measurements)

    def evaluate_batch(self, measurements):
        """Evaluate a batch against specifications."""
        results = {}
        overall_pass = True

        for param, (lsl, usl, target) in self.specs.items():
            if param in measurements:
                value = measurements[param]
                in_spec = lsl <= value <= usl
                results[param] = {
                    'value': value,
                    'lsl': lsl,
                    'usl': usl,
                    'in_spec': in_spec,
                    'deviation': value - target
                }
                if not in_spec:
                    overall_pass = False

        results['overall_pass'] = overall_pass
        return results

    def generate_report(self):
        """Generate quality summary report."""
        if not self.data:
            return "No data available"

        total = len(self.data)
        passed = sum(1 for d in self.data
                     if self.evaluate_batch(d['measurements'])['overall_pass'])

        return {
            'total_batches': total,
            'passed': passed,
            'failed': total - passed,
            'pass_rate': passed / total * 100
        }


# Use the system
specs = {
    'pH': (6.5, 7.5, 7.0),
    'concentration': (24.5, 25.5, 25.0),
    'viscosity': (140, 160, 150)
}

qc = QualityControlSystem(specs)

# Add sample batches
batches = [
    {'pH': 7.0, 'concentration': 25.1, 'viscosity': 148},
    {'pH': 7.3, 'concentration': 24.8, 'viscosity': 155},
    {'pH': 6.4, 'concentration': 25.0, 'viscosity': 150},  # pH fail
    {'pH': 7.1, 'concentration': 25.2, 'viscosity': 145},
    {'pH': 6.9, 'concentration': 26.0, 'viscosity': 152},  # concentration fail
]

for i, batch in enumerate(batches, 1):
    result = qc.add_measurement(f'B{i:03d}', batch)
    status = "PASS" if result['overall_pass'] else "FAIL"
    print(f"Batch B{i:03d}: {status}")
    if not result['overall_pass']:
        for param, data in result.items():
            if isinstance(data, dict) and not data.get('in_spec', True):
                print(f"  - {param}: {data['value']:.2f} (spec: {data['lsl']}-{data['usl']})")

report = qc.generate_report()
print(f"\nQuality Summary:")
print(f"  Pass Rate: {report['pass_rate']:.1f}%")
print(f"  Passed: {report['passed']}/{report['total_batches']}")

print("\n✓ Quality Control Analysis Complete!")
