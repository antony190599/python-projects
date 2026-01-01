"""
NumPy Operations: Mathematical and Logical Operations
======================================================
Perform calculations on production and chemical data.
"""

import numpy as np

# =============================================================================
# 1. ARITHMETIC OPERATIONS
# =============================================================================

print("=== Arithmetic Operations ===\n")

quantities = np.array([100, 200, 300, 400, 500])
unit_costs = np.array([10.5, 9.8, 11.2, 10.0, 9.5])

print(f"Quantities: {quantities}")
print(f"Unit costs: {unit_costs}")

# Element-wise operations
print(f"\nTotal costs: {quantities * unit_costs}")
print(f"Double quantities: {quantities * 2}")
print(f"10% increase: {unit_costs * 1.10}")
print(f"Cost + $2: {unit_costs + 2}")
print(f"Cost squared: {unit_costs ** 2}")

# Division
print(f"\nCost per 10 units: {unit_costs / 10}")
print(f"Integer division: {quantities // 30}")
print(f"Remainder: {quantities % 30}")

# =============================================================================
# 2. UNIVERSAL FUNCTIONS (ufuncs)
# =============================================================================

print("\n=== Universal Functions ===\n")

values = np.array([1, 4, 9, 16, 25])
print(f"Values: {values}")
print(f"Square root: {np.sqrt(values)}")
print(f"Power of 2: {np.power(values, 2)}")

# Exponential and logarithm
data = np.array([1, 10, 100, 1000])
print(f"\nData: {data}")
print(f"Log10: {np.log10(data)}")
print(f"Natural log: {np.log(data)}")

# Trigonometry (for angles in radians)
angles = np.array([0, np.pi/6, np.pi/4, np.pi/3, np.pi/2])
print(f"\nSin values: {np.sin(angles)}")

# Rounding
decimals = np.array([1.234, 2.567, 3.891, 4.123])
print(f"\nOriginal: {decimals}")
print(f"Round: {np.round(decimals, 2)}")
print(f"Floor: {np.floor(decimals)}")
print(f"Ceil: {np.ceil(decimals)}")

# =============================================================================
# 3. COMPARISON OPERATIONS
# =============================================================================

print("\n=== Comparison Operations ===\n")

ph_readings = np.array([7.0, 6.5, 7.8, 6.2, 7.3, 8.1, 6.9])
print(f"pH readings: {ph_readings}")

# Comparisons return boolean arrays
print(f"\npH > 7.0: {ph_readings > 7.0}")
print(f"pH < 6.5: {ph_readings < 6.5}")
print(f"pH == 7.0: {ph_readings == 7.0}")

# Check range
in_spec = (ph_readings >= 6.5) & (ph_readings <= 7.5)
print(f"\nIn spec (6.5-7.5): {in_spec}")
print(f"Count in spec: {np.sum(in_spec)}")
print(f"Percent in spec: {np.mean(in_spec) * 100:.1f}%")

# =============================================================================
# 4. BOOLEAN INDEXING (FILTERING)
# =============================================================================

print("\n=== Boolean Indexing ===\n")

production = np.array([480, 520, 495, 550, 460, 510, 530])
print(f"Production: {production}")

# Filter using boolean
high_production = production[production >= 510]
print(f"High production (>=510): {high_production}")

low_production = production[production < 490]
print(f"Low production (<490): {low_production}")

# Combined conditions
normal_range = production[(production >= 480) & (production <= 520)]
print(f"Normal range (480-520): {normal_range}")

# Using np.where
status = np.where(production >= 500, "Good", "Below Target")
print(f"\nStatus: {status}")

# =============================================================================
# 5. AGGREGATION FUNCTIONS
# =============================================================================

print("\n=== Aggregation Functions ===\n")

weekly_data = np.array([
    [480, 490, 500],  # Line A, B, C Monday
    [510, 520, 505],  # Tuesday
    [495, 500, 510],  # Wednesday
    [520, 530, 515],  # Thursday
    [500, 505, 495]   # Friday
])

print("Weekly production (5 days x 3 lines):")
print(weekly_data)

print(f"\nOverall sum: {np.sum(weekly_data)}")
print(f"Overall mean: {np.mean(weekly_data):.2f}")

# Sum along axes
print(f"\nDaily totals (sum columns): {np.sum(weekly_data, axis=1)}")
print(f"Line totals (sum rows): {np.sum(weekly_data, axis=0)}")

# Other aggregations
print(f"\nDaily max: {np.max(weekly_data, axis=1)}")
print(f"Daily min: {np.min(weekly_data, axis=1)}")
print(f"Line averages: {np.round(np.mean(weekly_data, axis=0), 2)}")

# Cumulative operations
daily_totals = np.sum(weekly_data, axis=1)
print(f"\nDaily totals: {daily_totals}")
print(f"Cumulative sum: {np.cumsum(daily_totals)}")

# =============================================================================
# 6. BROADCASTING
# =============================================================================

print("\n=== Broadcasting ===\n")

# Different shaped arrays can work together
production = np.array([[100, 110, 105],
                       [95, 100, 98],
                       [105, 115, 110]])

# Multiply by efficiency factor (scalar)
adjusted = production * 1.05
print(f"5% increase:\n{adjusted}")

# Different efficiency per line (1D array)
line_efficiency = np.array([0.95, 1.00, 1.05])
adjusted = production * line_efficiency
print(f"\nLine-specific adjustment:\n{adjusted}")

# Add bonus per day (column vector)
daily_bonus = np.array([[10], [5], [15]])
with_bonus = production + daily_bonus
print(f"\nWith daily bonus:\n{with_bonus}")

# =============================================================================
# 7. SET OPERATIONS
# =============================================================================

print("\n=== Set Operations ===\n")

batch_a = np.array([1001, 1002, 1003, 1004, 1005])
batch_b = np.array([1003, 1004, 1005, 1006, 1007])

print(f"Batch A: {batch_a}")
print(f"Batch B: {batch_b}")

print(f"\nUnion: {np.union1d(batch_a, batch_b)}")
print(f"Intersection: {np.intersect1d(batch_a, batch_b)}")
print(f"Difference (A-B): {np.setdiff1d(batch_a, batch_b)}")
print(f"Unique in either: {np.setxor1d(batch_a, batch_b)}")

# Check membership
check = np.array([1001, 1006, 1010])
print(f"\nCheck {check} in A: {np.isin(check, batch_a)}")

# =============================================================================
# 8. SORTING
# =============================================================================

print("\n=== Sorting ===\n")

values = np.array([35, 12, 48, 23, 56, 8, 42])
print(f"Original: {values}")
print(f"Sorted: {np.sort(values)}")
print(f"Descending: {np.sort(values)[::-1]}")

# Get indices that would sort
indices = np.argsort(values)
print(f"Sort indices: {indices}")

# Sort 2D array
matrix = np.array([[30, 10, 20],
                   [60, 40, 50],
                   [90, 70, 80]])
print(f"\nOriginal matrix:\n{matrix}")
print(f"\nSort each row:\n{np.sort(matrix, axis=1)}")
print(f"\nSort each column:\n{np.sort(matrix, axis=0)}")

# =============================================================================
# 9. PRACTICAL EXAMPLE: QUALITY ANALYSIS
# =============================================================================

print("\n=== Quality Analysis ===\n")

# Quality test results (5 batches x 4 tests)
# Tests: pH, Concentration, Viscosity, Color
test_results = np.array([
    [7.0, 25.2, 150, 8.5],
    [6.8, 24.8, 145, 8.2],
    [7.3, 25.5, 155, 8.8],
    [6.4, 24.2, 140, 7.9],  # pH out of spec
    [7.1, 26.2, 160, 9.1]   # Conc out of spec
])

# Specifications [min, max] for each test
specs = np.array([
    [6.5, 7.5],   # pH
    [24.5, 25.5], # Concentration
    [140, 160],   # Viscosity
    [8.0, 9.0]    # Color
])

test_names = ["pH", "Concentration", "Viscosity", "Color"]
batch_ids = ["B001", "B002", "B003", "B004", "B005"]

print("Quality Analysis Report")
print("=" * 50)

# Check each test against specs
for i, test in enumerate(test_names):
    values = test_results[:, i]
    min_spec, max_spec = specs[i]
    in_spec = (values >= min_spec) & (values <= max_spec)
    pass_rate = np.mean(in_spec) * 100

    print(f"\n{test} (spec: {min_spec}-{max_spec}):")
    print(f"  Values: {values}")
    print(f"  Pass/Fail: {['Pass' if x else 'FAIL' for x in in_spec]}")
    print(f"  Pass rate: {pass_rate:.0f}%")

# Overall batch status
all_in_spec = np.all(
    (test_results >= specs[:, 0]) & (test_results <= specs[:, 1]),
    axis=1
)
print(f"\n\nBatch Status:")
for batch, passed in zip(batch_ids, all_in_spec):
    status = "APPROVED" if passed else "REJECTED"
    print(f"  {batch}: {status}")

# =============================================================================
# 10. EXERCISES
# =============================================================================

"""
Exercise 1: Production Analysis
Given daily production for 4 weeks (28 days):
- Find days above/below average
- Calculate weekly totals
- Find best/worst weeks

Exercise 2: Chemical Concentration
Array of concentrations with outliers:
- Identify outliers (>2 std from mean)
- Replace outliers with mean
- Compare before/after statistics

Exercise 3: Cost Optimization
Products with volumes and unit costs:
- Calculate total cost per product
- Find 20% most expensive products
- Apply 10% discount to products over $1000 total
"""

# Your code here:
# ...
