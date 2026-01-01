"""
NumPy Basics: Introduction
==========================
NumPy is the fundamental package for numerical computing in Python.
Essential for data analytics in production and chemical industries.
"""

import numpy as np

# =============================================================================
# 1. WHY NUMPY?
# =============================================================================

print("=== Why NumPy? ===\n")

# Python lists are slow for numerical operations
python_list = [1, 2, 3, 4, 5]

# NumPy arrays are much faster and more efficient
numpy_array = np.array([1, 2, 3, 4, 5])

print(f"Python list: {python_list}")
print(f"NumPy array: {numpy_array}")
print(f"Type: {type(numpy_array)}")

# Element-wise operations (impossible with regular lists)
print(f"\nDouble values: {numpy_array * 2}")
print(f"Square values: {numpy_array ** 2}")

# =============================================================================
# 2. CREATING ARRAYS
# =============================================================================

print("\n=== Creating Arrays ===\n")

# From Python list
production_data = np.array([500, 520, 480, 510, 495])
print(f"Production data: {production_data}")

# 2D array (matrix)
quality_matrix = np.array([
    [7.0, 7.2, 6.9],
    [7.1, 7.0, 7.3],
    [6.8, 7.1, 7.0]
])
print(f"\nQuality matrix:\n{quality_matrix}")

# Special arrays
print(f"\nZeros: {np.zeros(5)}")
print(f"Ones: {np.ones(5)}")
print(f"Range: {np.arange(0, 10, 2)}")  # start, stop, step
print(f"Linspace: {np.linspace(0, 100, 5)}")  # 5 evenly spaced values

# =============================================================================
# 3. ARRAY ATTRIBUTES
# =============================================================================

print("\n=== Array Attributes ===\n")

data = np.array([[1, 2, 3], [4, 5, 6]])

print(f"Array:\n{data}")
print(f"Shape: {data.shape}")       # Dimensions
print(f"Dimensions: {data.ndim}")   # Number of dimensions
print(f"Size: {data.size}")         # Total elements
print(f"Data type: {data.dtype}")   # Data type

# =============================================================================
# 4. DATA TYPES
# =============================================================================

print("\n=== Data Types ===\n")

# Integer array
batch_numbers = np.array([1001, 1002, 1003], dtype=np.int32)
print(f"Integers: {batch_numbers} (dtype: {batch_numbers.dtype})")

# Float array
concentrations = np.array([25.5, 30.2, 28.8], dtype=np.float64)
print(f"Floats: {concentrations} (dtype: {concentrations.dtype})")

# Boolean array
passed_qc = np.array([True, False, True, True])
print(f"Booleans: {passed_qc} (dtype: {passed_qc.dtype})")

# Convert type
int_data = np.array([1, 2, 3])
float_data = int_data.astype(np.float64)
print(f"\nConverted: {float_data} (dtype: {float_data.dtype})")

# =============================================================================
# 5. INDEXING AND SLICING
# =============================================================================

print("\n=== Indexing and Slicing ===\n")

# 1D array
temps = np.array([22.5, 23.1, 22.8, 24.0, 23.5, 22.9])
print(f"Temperatures: {temps}")
print(f"First: {temps[0]}")
print(f"Last: {temps[-1]}")
print(f"First 3: {temps[:3]}")
print(f"Last 3: {temps[-3:]}")

# 2D array
matrix = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])
print(f"\nMatrix:\n{matrix}")
print(f"Element [1,2]: {matrix[1, 2]}")  # Row 1, Col 2 = 60
print(f"Row 0: {matrix[0]}")
print(f"Column 1: {matrix[:, 1]}")

# =============================================================================
# 6. BASIC OPERATIONS
# =============================================================================

print("\n=== Basic Operations ===\n")

quantities = np.array([100, 200, 300, 400, 500])
prices = np.array([10.5, 12.0, 9.5, 11.0, 10.0])

# Arithmetic
print(f"Quantities: {quantities}")
print(f"Prices: {prices}")
print(f"Revenues: {quantities * prices}")
print(f"Double quantities: {quantities * 2}")
print(f"10% discount: {prices * 0.9}")

# Array with scalar
temps_c = np.array([20, 25, 30, 35])
temps_f = temps_c * 9/5 + 32
print(f"\nCelsius: {temps_c}")
print(f"Fahrenheit: {temps_f}")

# =============================================================================
# 7. AGGREGATE FUNCTIONS
# =============================================================================

print("\n=== Aggregate Functions ===\n")

production = np.array([480, 520, 495, 510, 505, 490, 515])

print(f"Production data: {production}")
print(f"Sum: {np.sum(production)}")
print(f"Mean: {np.mean(production):.2f}")
print(f"Median: {np.median(production):.2f}")
print(f"Std Dev: {np.std(production):.2f}")
print(f"Min: {np.min(production)}")
print(f"Max: {np.max(production)}")
print(f"Range: {np.ptp(production)}")  # Peak to peak

# Position of min/max
print(f"\nIndex of min: {np.argmin(production)} (value: {production[np.argmin(production)]})")
print(f"Index of max: {np.argmax(production)} (value: {production[np.argmax(production)]})")

# =============================================================================
# 8. PRACTICAL EXAMPLE: PRODUCTION ANALYSIS
# =============================================================================

print("\n=== Production Analysis ===\n")

# Weekly production data (7 days x 3 production lines)
weekly_production = np.array([
    [450, 470, 460],  # Monday
    [480, 490, 485],  # Tuesday
    [470, 475, 480],  # Wednesday
    [490, 500, 495],  # Thursday
    [485, 480, 490],  # Friday
    [300, 310, 305],  # Saturday (half day)
    [0, 0, 0]         # Sunday (closed)
])

lines = ["Line A", "Line B", "Line C"]
days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]

print("Weekly Production Report:")
print("-" * 50)

# Total per line
line_totals = np.sum(weekly_production, axis=0)  # Sum down columns
for i, line in enumerate(lines):
    print(f"{line}: {line_totals[i]} units")

# Total per day
day_totals = np.sum(weekly_production, axis=1)  # Sum across rows
print(f"\nBest day: {days[np.argmax(day_totals)]} ({np.max(day_totals)} units)")

# Overall statistics
print(f"\nWeekly total: {np.sum(weekly_production)}")
print(f"Daily average (weekdays): {np.mean(day_totals[:5]):.1f}")
print(f"Best performing line: {lines[np.argmax(line_totals)]}")

# =============================================================================
# 9. EXERCISES
# =============================================================================

"""
Exercise 1: Create Arrays
- Create array of 10 temperature readings (20-30°C)
- Create 3x4 matrix of random production values
- Calculate mean, std, min, max for each

Exercise 2: Quality Control Data
pH readings for 5 batches, 3 samples each (2D array)
- Calculate average pH per batch
- Find batch with highest variation
- Identify any readings outside 6.5-7.5 range

Exercise 3: Cost Analysis
Given: quantities array and unit_costs array
- Calculate total cost per item
- Find most/least expensive items
- Calculate weighted average cost
"""

# Your code here:
# ...
