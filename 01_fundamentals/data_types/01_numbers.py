"""
Data Types: Numbers (int, float, complex)
=========================================
Understanding numeric data types for industrial calculations.
"""

# =============================================================================
# 1. INTEGERS (int)
# =============================================================================

print("=== Integers ===\n")

# Whole numbers without decimals
batch_number = 20240115
units_produced = 5000
employees = 45
days_in_production = 22

print(f"Batch Number: {batch_number}")
print(f"Type: {type(batch_number)}")

# Large numbers with underscores for readability
annual_production = 1_000_000
budget = 2_500_000

print(f"\nAnnual Production: {annual_production:,} units")

# =============================================================================
# 2. FLOATS (Floating-point numbers)
# =============================================================================

print("\n=== Floats ===\n")

# Numbers with decimals
concentration = 15.75      # percentage
temperature = 25.5         # Celsius
ph_level = 7.2
density = 1.025            # g/mL
price = 24.99

print(f"Concentration: {concentration}%")
print(f"Temperature: {temperature}°C")
print(f"pH Level: {ph_level}")
print(f"Density: {density} g/mL")

# Scientific notation
avogadro = 6.022e23
tiny_concentration = 1.5e-6  # 1.5 ppm

print(f"\nAvogadro's Number: {avogadro}")
print(f"Trace concentration: {tiny_concentration}")

# =============================================================================
# 3. TYPE CONVERSION
# =============================================================================

print("\n=== Type Conversion ===\n")

# Float to int (truncates decimal)
volume_measured = 150.7
volume_int = int(volume_measured)
print(f"Measured: {volume_measured} -> Integer: {volume_int}")

# Int to float
units = 100
units_float = float(units)
print(f"Units: {units} -> Float: {units_float}")

# String to number
quantity_str = "500"
price_str = "29.99"

quantity = int(quantity_str)
price = float(price_str)
total = quantity * price
print(f"\n{quantity} units × ${price} = ${total:,.2f}")

# =============================================================================
# 4. ROUNDING AND PRECISION
# =============================================================================

print("\n=== Rounding ===\n")

calculated_value = 15.7893456

print(f"Original: {calculated_value}")
print(f"round(): {round(calculated_value)}")
print(f"round(2): {round(calculated_value, 2)}")
print(f"round(4): {round(calculated_value, 4)}")

# Industry example: rounding for labeling
actual_concentration = 24.567
label_concentration = round(actual_concentration, 1)
print(f"\nActual concentration: {actual_concentration}%")
print(f"Label concentration: {label_concentration}%")

# =============================================================================
# 5. MATHEMATICAL FUNCTIONS
# =============================================================================

print("\n=== Math Functions ===\n")

import math

# Common functions
print(f"abs(-25.5): {abs(-25.5)}")
print(f"pow(2, 10): {pow(2, 10)}")
print(f"max(10, 25, 5): {max(10, 25, 5)}")
print(f"min(10, 25, 5): {min(10, 25, 5)}")

# Math module functions
print(f"\nmath.sqrt(144): {math.sqrt(144)}")
print(f"math.ceil(4.2): {math.ceil(4.2)}")
print(f"math.floor(4.8): {math.floor(4.8)}")
print(f"math.log10(1000): {math.log10(1000)}")
print(f"math.pi: {math.pi}")

# =============================================================================
# 6. INDUSTRY APPLICATIONS
# =============================================================================

print("\n=== Industry Calculations ===\n")

# pH calculation: pH = -log10[H+]
hydrogen_concentration = 1e-7  # mol/L
ph = -math.log10(hydrogen_concentration)
print(f"[H+] = {hydrogen_concentration} mol/L")
print(f"pH = {ph}")

# Percentage yield
theoretical_yield = 500  # kg
actual_yield = 475       # kg
percent_yield = (actual_yield / theoretical_yield) * 100
print(f"\nTheoretical yield: {theoretical_yield} kg")
print(f"Actual yield: {actual_yield} kg")
print(f"Percent yield: {percent_yield}%")

# =============================================================================
# 7. EXERCISES
# =============================================================================

"""
Exercise 1: Convert temperature
- Convert 98.6°F to Celsius: C = (F - 32) × 5/9
- Round to 2 decimal places

Exercise 2: Calculate molarity
- Moles of solute: 2.5
- Volume of solution: 0.5 liters
- Molarity = moles / liters

Exercise 3: Production efficiency
- Target production: 10,000 units
- Actual production: 9,750 units
- Calculate efficiency percentage
"""

# Your code here:
# ...
