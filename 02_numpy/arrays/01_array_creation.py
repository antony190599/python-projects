"""
NumPy Arrays: Creation and Manipulation
=======================================
Various ways to create and manipulate NumPy arrays.
"""

import numpy as np

# =============================================================================
# 1. CREATING ARRAYS FROM DATA
# =============================================================================

print("=== Arrays from Data ===\n")

# From list
production = np.array([500, 520, 480, 510])
print(f"From list: {production}")

# From nested list (2D)
batch_data = np.array([
    [100, 25.5, 7.0],
    [150, 26.0, 7.2],
    [120, 25.8, 6.9]
])
print(f"\n2D array:\n{batch_data}")

# From tuple
temps = np.array((22.5, 23.0, 22.8))
print(f"\nFrom tuple: {temps}")

# =============================================================================
# 2. ARRAYS OF ZEROS AND ONES
# =============================================================================

print("\n=== Zeros and Ones ===\n")

# Zeros
zeros_1d = np.zeros(5)
zeros_2d = np.zeros((3, 4))
print(f"1D zeros: {zeros_1d}")
print(f"2D zeros:\n{zeros_2d}")

# Ones
ones_1d = np.ones(5)
ones_2d = np.ones((2, 3))
print(f"\n1D ones: {ones_1d}")
print(f"2D ones:\n{ones_2d}")

# Full (any value)
full_array = np.full((3, 3), 7.5)
print(f"\nFull (7.5):\n{full_array}")

# =============================================================================
# 3. SEQUENTIAL ARRAYS
# =============================================================================

print("\n=== Sequential Arrays ===\n")

# arange (like range but for arrays)
batch_nums = np.arange(1001, 1011)  # 1001 to 1010
print(f"Batch numbers: {batch_nums}")

hourly = np.arange(0, 24, 3)  # Every 3 hours
print(f"3-hour intervals: {hourly}")

# linspace (evenly spaced)
temps = np.linspace(20, 30, 6)  # 6 values from 20 to 30
print(f"\nLinspace (20-30, 6 points): {temps}")

concentrations = np.linspace(0, 100, 11)  # 0%, 10%, 20%... 100%
print(f"Concentration levels: {concentrations}")

# logspace (logarithmically spaced)
log_values = np.logspace(0, 3, 4)  # 10^0 to 10^3
print(f"\nLogspace: {log_values}")

# =============================================================================
# 4. RANDOM ARRAYS
# =============================================================================

print("\n=== Random Arrays ===\n")

np.random.seed(42)  # For reproducibility

# Random floats 0-1
random_floats = np.random.random(5)
print(f"Random 0-1: {random_floats}")

# Random integers
random_ints = np.random.randint(100, 200, size=5)
print(f"Random ints 100-200: {random_ints}")

# Normal distribution (mean=0, std=1)
normal = np.random.randn(5)
print(f"Normal distribution: {normal}")

# Normal with specific mean and std
# Production with mean=500, std=20
production_sim = np.random.normal(500, 20, 10)
print(f"\nSimulated production: {production_sim.astype(int)}")

# Random 2D array
matrix = np.random.randint(1, 100, size=(3, 4))
print(f"\nRandom matrix:\n{matrix}")

# =============================================================================
# 5. IDENTITY AND DIAGONAL
# =============================================================================

print("\n=== Identity and Diagonal ===\n")

# Identity matrix
identity = np.eye(4)
print(f"4x4 Identity:\n{identity}")

# Diagonal matrix
diag_values = np.array([1, 2, 3, 4])
diag_matrix = np.diag(diag_values)
print(f"\nDiagonal matrix:\n{diag_matrix}")

# Extract diagonal from matrix
matrix = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
diagonal = np.diag(matrix)
print(f"\nExtracted diagonal: {diagonal}")

# =============================================================================
# 6. RESHAPING ARRAYS
# =============================================================================

print("\n=== Reshaping ===\n")

# Original array
data = np.arange(12)
print(f"Original: {data}")

# Reshape to 2D
reshaped_3x4 = data.reshape(3, 4)
print(f"\n3x4:\n{reshaped_3x4}")

reshaped_4x3 = data.reshape(4, 3)
print(f"\n4x3:\n{reshaped_4x3}")

reshaped_2x6 = data.reshape(2, 6)
print(f"\n2x6:\n{reshaped_2x6}")

# Flatten back to 1D
flattened = reshaped_3x4.flatten()
print(f"\nFlattened: {flattened}")

# Auto-calculate one dimension with -1
auto_shape = data.reshape(3, -1)  # 3 rows, auto columns
print(f"\nAuto shape (3, -1):\n{auto_shape}")

# =============================================================================
# 7. CONCATENATION AND SPLITTING
# =============================================================================

print("\n=== Concatenation ===\n")

# Concatenate 1D arrays
week1 = np.array([480, 490, 500])
week2 = np.array([510, 520, 505])
all_weeks = np.concatenate([week1, week2])
print(f"Week 1: {week1}")
print(f"Week 2: {week2}")
print(f"Combined: {all_weeks}")

# Stack vertically (vstack)
line_a = np.array([100, 110, 105])
line_b = np.array([95, 100, 98])
stacked = np.vstack([line_a, line_b])
print(f"\nVertical stack:\n{stacked}")

# Stack horizontally (hstack)
h_stacked = np.hstack([line_a, line_b])
print(f"\nHorizontal stack: {h_stacked}")

# Splitting
data = np.array([1, 2, 3, 4, 5, 6, 7, 8])
parts = np.split(data, 4)
print(f"\nSplit into 4 parts: {parts}")

# =============================================================================
# 8. COPYING ARRAYS
# =============================================================================

print("\n=== Copying ===\n")

original = np.array([1, 2, 3, 4, 5])

# View (shallow copy) - changes affect original
view = original.view()
view[0] = 999
print(f"After view change: {original}")

# Reset
original = np.array([1, 2, 3, 4, 5])

# Copy (deep copy) - independent
copy = original.copy()
copy[0] = 999
print(f"Original after copy change: {original}")
print(f"Copy: {copy}")

# =============================================================================
# 9. PRACTICAL EXAMPLE: PRODUCTION SCHEDULE
# =============================================================================

print("\n=== Production Schedule ===\n")

# Create weekly production schedule
days = 5  # Monday to Friday
lines = 3  # Production lines
hours = 8  # Hours per day

# Hourly production capacity per line
hourly_capacity = np.array([50, 45, 55])  # units per hour

# Create schedule matrix (days x lines)
base_production = np.outer(np.ones(days), hourly_capacity) * hours
print(f"Base daily production:\n{base_production}")

# Add random variation (+/- 10%)
np.random.seed(42)
variation = np.random.uniform(0.9, 1.1, size=(days, lines))
actual_production = (base_production * variation).astype(int)
print(f"\nActual production:\n{actual_production}")

# Summary
print(f"\nDaily totals: {np.sum(actual_production, axis=1)}")
print(f"Line totals: {np.sum(actual_production, axis=0)}")
print(f"Weekly total: {np.sum(actual_production)}")

# =============================================================================
# 10. EXERCISES
# =============================================================================

"""
Exercise 1: Create Arrays
- Create 5x5 identity matrix
- Create array of 10 evenly spaced values from 1 to 100
- Create 3x4 matrix of random integers 50-150

Exercise 2: Reshape Practice
- Create array 1-24, reshape to 4x6
- Reshape same to 2x3x4 (3D)
- Extract second row, third column

Exercise 3: Batch Data Generation
- Generate 30 days of production data
- 3 shifts per day, 3 lines per shift
- Use normal distribution (mean=100, std=10)
- Reshape to (30, 3, 3) for days x shifts x lines
"""

# Your code here:
# ...
