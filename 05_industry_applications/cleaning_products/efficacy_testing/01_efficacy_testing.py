"""
Efficacy Testing for Cleaning Products
=======================================
Tools for evaluating cleaning product effectiveness.
"""

import numpy as np
import pandas as pd
from scipy import stats

# =============================================================================
# 1. MICROBIAL EFFICACY TESTING
# =============================================================================

print("=== Cleaning Products Efficacy Testing ===\n")
print("=" * 60)
print("MICROBIAL EFFICACY TESTING")
print("=" * 60)

# Log reduction calculation
# Log reduction = log10(initial count) - log10(final count)


def log_reduction(initial_count, final_count):
    """Calculate log reduction of microbial population."""
    if final_count <= 0:
        final_count = 1  # Minimum detection limit
    return np.log10(initial_count) - np.log10(final_count)


def percent_reduction(initial_count, final_count):
    """Calculate percentage reduction."""
    return ((initial_count - final_count) / initial_count) * 100


# Example: Sanitizer efficacy test
print("\nSanitizer Efficacy Test Results:")
print("-" * 50)

test_organisms = ['E. coli', 'S. aureus', 'P. aeruginosa', 'Salmonella']
initial_counts = [1e6, 1e6, 1e6, 1e6]  # CFU/mL

# Simulated final counts after treatment
np.random.seed(42)
final_counts = [10, 50, 100, 25]  # CFU/mL

print(f"\n{'Organism':<20} {'Initial':>12} {'Final':>12} {'Log Red':>10} {'% Kill':>10}")
print("-" * 68)

for org, init, final in zip(test_organisms, initial_counts, final_counts):
    lr = log_reduction(init, final)
    pr = percent_reduction(init, final)
    print(f"{org:<20} {init:>12.0e} {final:>12} {lr:>10.2f} {pr:>10.4f}%")

# EPA requirement check
print("\nEPA Sanitizer Requirement: 3-log reduction (99.9% kill)")
min_log_red = min(log_reduction(i, f) for i, f in zip(initial_counts, final_counts))
if min_log_red >= 3:
    print(f"Result: PASS (minimum log reduction: {min_log_red:.2f})")
else:
    print(f"Result: FAIL (minimum log reduction: {min_log_red:.2f})")

# =============================================================================
# 2. CONTACT TIME STUDIES
# =============================================================================

print("\n" + "=" * 60)
print("CONTACT TIME STUDY")
print("=" * 60)

# Kill curve data
contact_times = [0, 15, 30, 60, 120, 300, 600]  # seconds
surviving_counts = [1e6, 5e5, 1e4, 500, 50, 10, 1]

print("\nContact Time Kill Curve:")
print(f"\n{'Time (s)':>10} {'Survivors':>15} {'Log Reduction':>15}")
print("-" * 42)

for t, count in zip(contact_times, surviving_counts):
    lr = log_reduction(1e6, count)
    print(f"{t:>10} {count:>15.0e} {lr:>15.2f}")


def find_contact_time(times, counts, target_log_reduction):
    """Find minimum contact time to achieve target log reduction."""
    for t, count in zip(times, counts):
        lr = log_reduction(1e6, count)
        if lr >= target_log_reduction:
            return t
    return None


# Find required contact times
for target in [3, 5, 6]:
    required_time = find_contact_time(contact_times, surviving_counts, target)
    if required_time:
        print(f"\n{target}-log reduction achieved at: {required_time} seconds")
    else:
        print(f"\n{target}-log reduction: Not achieved within test period")

# =============================================================================
# 3. SOIL REMOVAL TESTING
# =============================================================================

print("\n" + "=" * 60)
print("SOIL REMOVAL EFFICACY")
print("=" * 60)

# Gravimetric soil removal test
# Efficiency = (initial soil - remaining soil) / initial soil * 100


def soil_removal_efficiency(initial_weight, final_weight, blank_weight):
    """
    Calculate soil removal efficiency.

    Args:
        initial_weight: Weight of soiled surface before cleaning
        final_weight: Weight after cleaning
        blank_weight: Weight of clean surface
    """
    initial_soil = initial_weight - blank_weight
    remaining_soil = final_weight - blank_weight
    removed_soil = initial_soil - remaining_soil

    if initial_soil > 0:
        efficiency = (removed_soil / initial_soil) * 100
    else:
        efficiency = 0

    return {
        'initial_soil': initial_soil,
        'remaining_soil': remaining_soil,
        'removed_soil': removed_soil,
        'efficiency': efficiency
    }


# Test data
soil_tests = pd.DataFrame({
    'Product': ['Product A', 'Product B', 'Product C', 'Control (Water)'],
    'Blank_Weight': [50.0, 50.0, 50.0, 50.0],
    'Initial_Weight': [52.5, 52.5, 52.5, 52.5],
    'Final_Weight': [50.2, 50.4, 50.3, 51.8]
})

print("\nSoil Removal Test Results:")
print("-" * 60)

results = []
for _, row in soil_tests.iterrows():
    result = soil_removal_efficiency(
        row['Initial_Weight'],
        row['Final_Weight'],
        row['Blank_Weight']
    )
    results.append({
        'Product': row['Product'],
        'Soil Applied (g)': result['initial_soil'],
        'Soil Removed (g)': result['removed_soil'],
        'Efficiency (%)': result['efficiency']
    })

results_df = pd.DataFrame(results)
print(results_df.to_string(index=False))

# Statistical comparison
print("\nStatistical Analysis:")
best_product = results_df.loc[results_df['Efficiency (%)'].idxmax()]
print(f"Most effective: {best_product['Product']} ({best_product['Efficiency (%)']:.1f}% removal)")

# =============================================================================
# 4. SURFACE COMPATIBILITY
# =============================================================================

print("\n" + "=" * 60)
print("SURFACE COMPATIBILITY TESTING")
print("=" * 60)

# Compatibility rating scale: 1-5 (5 = excellent, 1 = poor/damaging)
surfaces = ['Stainless Steel', 'Glass', 'Plastic', 'Wood', 'Marble', 'Rubber']
products = ['Degreaser', 'Sanitizer', 'Glass Cleaner', 'Floor Cleaner']

# Compatibility matrix
np.random.seed(42)
compatibility = np.random.randint(3, 6, size=(len(surfaces), len(products)))

# Adjust some known incompatibilities
compatibility[4, 0] = 2  # Marble + Degreaser
compatibility[5, 0] = 2  # Rubber + Degreaser

compat_df = pd.DataFrame(compatibility, index=surfaces, columns=products)

print("\nSurface Compatibility Matrix (1-5 scale):")
print(compat_df.to_string())

# Identify warnings
print("\nCompatibility Warnings (Rating < 3):")
for surface in surfaces:
    for product in products:
        rating = compat_df.loc[surface, product]
        if rating < 3:
            print(f"  - {product} on {surface}: Rating {rating} - NOT RECOMMENDED")

# =============================================================================
# 5. COMPARATIVE EFFICACY
# =============================================================================

print("\n" + "=" * 60)
print("COMPARATIVE EFFICACY STUDY")
print("=" * 60)

# Compare multiple products
np.random.seed(42)
n_replicates = 10

# Simulated efficacy scores (0-100)
product_efficacy = {
    'Product A': np.random.normal(85, 5, n_replicates),
    'Product B': np.random.normal(78, 6, n_replicates),
    'Product C': np.random.normal(82, 4, n_replicates),
    'Competitor X': np.random.normal(80, 5, n_replicates)
}

efficacy_df = pd.DataFrame(product_efficacy)

print("\nEfficacy Scores (10 replicates):")
print(efficacy_df.round(1).to_string())

# Summary statistics
print("\nSummary Statistics:")
summary = efficacy_df.describe().loc[['mean', 'std', 'min', 'max']]
print(summary.round(2).to_string())

# Statistical comparison (t-test)
print("\nStatistical Comparison (t-test vs Product A):")
reference = product_efficacy['Product A']
for product in ['Product B', 'Product C', 'Competitor X']:
    t_stat, p_value = stats.ttest_ind(reference, product_efficacy[product])
    significance = "Significant" if p_value < 0.05 else "Not significant"
    print(f"  {product} vs Product A: p = {p_value:.4f} ({significance})")

# =============================================================================
# 6. DILUTION EFFICACY
# =============================================================================

print("\n" + "=" * 60)
print("DILUTION EFFICACY TESTING")
print("=" * 60)

# Test efficacy at different dilutions
dilutions = ['Concentrate', '1:10', '1:20', '1:50', '1:100', '1:200']
dilution_factors = [1, 10, 20, 50, 100, 200]

# Expected efficacy decreases with dilution
base_efficacy = 99.999  # % kill at concentrate
efficacy_at_dilution = []

for factor in dilution_factors:
    # Efficacy drops logarithmically with dilution
    eff = base_efficacy * (1 - 0.15 * np.log10(factor))
    eff = max(0, min(100, eff))  # Bound between 0-100
    efficacy_at_dilution.append(eff)

dilution_df = pd.DataFrame({
    'Dilution': dilutions,
    'Factor': dilution_factors,
    'Efficacy (%)': efficacy_at_dilution,
    'Log Reduction': [np.log10(100/(100-e)) if e < 100 else 6 for e in efficacy_at_dilution]
})

print("\nEfficacy vs Dilution:")
print(dilution_df.round(3).to_string(index=False))

# Find minimum effective dilution
min_efficacy = 99.9  # 3-log reduction requirement
for _, row in dilution_df.iterrows():
    if row['Efficacy (%)'] < min_efficacy:
        print(f"\nMaximum recommended dilution: {dilution_df.iloc[dilution_df.index.get_loc(row.name)-1]['Dilution']}")
        break

# =============================================================================
# 7. STABILITY TESTING
# =============================================================================

print("\n" + "=" * 60)
print("STABILITY TESTING")
print("=" * 60)

# Accelerated stability study
time_points = [0, 1, 2, 3, 6, 9, 12]  # months
initial_efficacy = 99.5

# Degradation model: exponential decay
k = 0.02  # degradation rate constant
efficacy_over_time = [initial_efficacy * np.exp(-k * t) for t in time_points]

stability_df = pd.DataFrame({
    'Time (months)': time_points,
    'Efficacy (%)': efficacy_over_time,
    'Specification': [95.0] * len(time_points)
})

print("\nStability Study Results (40C/75% RH):")
print(stability_df.round(2).to_string(index=False))

# Predict shelf life
min_spec = 95.0
shelf_life = -np.log(min_spec / initial_efficacy) / k
print(f"\nPredicted Shelf Life: {shelf_life:.1f} months")
print(f"(Time to reach {min_spec}% efficacy specification)")

# =============================================================================
# 8. EFFICACY REPORT GENERATOR
# =============================================================================

print("\n" + "=" * 60)
print("EFFICACY TEST REPORT")
print("=" * 60)

report = """
+======================================================================+
|                    EFFICACY TEST REPORT                              |
+======================================================================+
|                                                                      |
| Product: Multi-Surface Sanitizer                                     |
| Lot Number: MSS-2024-001                                             |
| Test Date: 2024-01-15                                                |
|                                                                      |
+----------------------------------------------------------------------+
| ANTIMICROBIAL EFFICACY                                               |
+----------------------------------------------------------------------+
|                                                                      |
| Test Method: AOAC Germicidal Spray Test                              |
| Contact Time: 30 seconds                                             |
|                                                                      |
| Organism              Initial CFU    Final CFU    Log Reduction      |
| -------------------------------------------------------------------- |
| E. coli ATCC 11229    1.0 x 10^6     < 10         > 5.0              |
| S. aureus ATCC 6538   1.0 x 10^6     < 10         > 5.0              |
| P. aeruginosa 15442   1.0 x 10^6     50           4.3                |
|                                                                      |
| Result: PASS - Meets EPA sanitizer requirements (>3-log reduction)   |
|                                                                      |
+----------------------------------------------------------------------+
| CLEANING EFFICACY                                                    |
+----------------------------------------------------------------------+
|                                                                      |
| Test Method: ASTM D4488 Soil Removal Test                            |
|                                                                      |
| Soil Type             Removal Efficiency                             |
| -------------------------------------------------------------------- |
| Grease/Oil            92.5%                                          |
| Food Residue          95.3%                                          |
| General Soil          89.7%                                          |
|                                                                      |
| Overall Rating: EXCELLENT                                            |
|                                                                      |
+----------------------------------------------------------------------+
| SURFACE COMPATIBILITY                                                |
+----------------------------------------------------------------------+
|                                                                      |
| Compatible: Glass, Stainless Steel, Plastic, Ceramic, Laminate      |
| Limited Use: Wood (test in inconspicuous area)                       |
| Not Recommended: Marble, Natural Stone                               |
|                                                                      |
+----------------------------------------------------------------------+
| RECOMMENDED USE                                                      |
+----------------------------------------------------------------------+
|                                                                      |
| Dilution: Ready-to-use (no dilution required)                        |
| Application: Spray surface, allow 30 second contact time             |
| Storage: Room temperature, away from direct sunlight                 |
| Shelf Life: 24 months from manufacture date                          |
|                                                                      |
+======================================================================+
| CONCLUSION: Product meets all efficacy specifications                |
+======================================================================+
"""

print(report)

print("=" * 60)
print("Efficacy Testing Complete!")
print("=" * 60)
