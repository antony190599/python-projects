"""
Python Basics: User Input and Basic Operations
===============================================
Learn to get user input and perform calculations.
"""

# =============================================================================
# 1. USER INPUT
# =============================================================================

# Basic input (returns string)
# product_name = input("Enter product name: ")
# print(f"You entered: {product_name}")

# Converting input to numbers
# quantity = int(input("Enter quantity: "))
# price = float(input("Enter price: "))

# Example with fixed values (for practice)
product_name = "Degreaser Pro"
quantity = 100
unit_price = 29.99

# =============================================================================
# 2. ARITHMETIC OPERATIONS
# =============================================================================

print("=== Arithmetic Operations ===\n")

# Basic operations
a = 100
b = 30

print(f"Addition: {a} + {b} = {a + b}")
print(f"Subtraction: {a} - {b} = {a - b}")
print(f"Multiplication: {a} * {b} = {a * b}")
print(f"Division: {a} / {b} = {a / b:.2f}")
print(f"Floor Division: {a} // {b} = {a // b}")
print(f"Modulus: {a} % {b} = {a % b}")
print(f"Exponent: {a} ** 2 = {a ** 2}")

# =============================================================================
# 3. INDUSTRY CALCULATIONS
# =============================================================================

print("\n=== Production Calculations ===\n")

# Cost calculations
raw_material_cost = 5000.00
labor_cost = 2500.00
overhead = 1500.00
units_produced = 1000

total_cost = raw_material_cost + labor_cost + overhead
cost_per_unit = total_cost / units_produced

print(f"Total Production Cost: ${total_cost:,.2f}")
print(f"Cost per Unit: ${cost_per_unit:.2f}")

# Markup and selling price
markup_percent = 35
selling_price = cost_per_unit * (1 + markup_percent / 100)
profit_per_unit = selling_price - cost_per_unit

print(f"Selling Price (35% markup): ${selling_price:.2f}")
print(f"Profit per Unit: ${profit_per_unit:.2f}")

# =============================================================================
# 4. CHEMICAL CALCULATIONS
# =============================================================================

print("\n=== Chemical Dilution Calculations ===\n")

# Dilution calculation: C1 * V1 = C2 * V2
# Starting concentration (C1) and final concentration (C2)
initial_concentration = 40.0  # 40%
final_concentration = 10.0    # 10%
final_volume = 100.0          # 100 liters needed

# Calculate required volume of concentrate
initial_volume = (final_concentration * final_volume) / initial_concentration
water_needed = final_volume - initial_volume

print(f"To make {final_volume}L of {final_concentration}% solution:")
print(f"  Concentrate needed ({initial_concentration}%): {initial_volume:.2f} L")
print(f"  Water needed: {water_needed:.2f} L")

# =============================================================================
# 5. COMPOUND ASSIGNMENT OPERATORS
# =============================================================================

print("\n=== Tracking Inventory ===\n")

inventory = 1000
print(f"Starting inventory: {inventory}")

inventory += 500  # Received shipment
print(f"After receiving 500: {inventory}")

inventory -= 200  # Sold units
print(f"After selling 200: {inventory}")

inventory *= 1.1  # 10% adjustment
print(f"After 10% adjustment: {int(inventory)}")

# =============================================================================
# 6. EXERCISES
# =============================================================================

"""
Exercise 1: Production Cost Calculator
Calculate total cost and unit cost given:
- Raw materials: $8,500
- Labor: $3,200
- Utilities: $800
- Units produced: 2,000

Exercise 2: Dilution Calculator
You have a 50% concentrated cleaner.
How much concentrate and water do you need
to make 200 liters of 5% solution?

Exercise 3: Profit Margin
If cost per unit is $12.50 and selling price is $18.75,
what is the profit margin percentage?
"""

# Your code here:
# ...
