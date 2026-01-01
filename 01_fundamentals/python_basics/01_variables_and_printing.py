"""
Python Basics: Variables and Printing
=====================================
Learn the fundamentals of Python variables and output.
"""

# =============================================================================
# 1. PRINTING OUTPUT
# =============================================================================

print("Hello, Data Analytics World!")
print("Welcome to Python for Industrial Applications")

# Multiple items
print("Production", "Chemical", "Cleaning")
print("Values:", 100, 200, 300)

# =============================================================================
# 2. VARIABLES
# =============================================================================

# String variables
company_name = "ChemCorp Industries"
product_name = "Industrial Cleaner X100"

# Numeric variables
batch_number = 2024001
production_quantity = 5000
concentration_percent = 15.5
price_per_unit = 24.99

# Boolean variables
is_approved = True
requires_inspection = False

# Print variables
print("\n--- Company Information ---")
print("Company:", company_name)
print("Product:", product_name)
print("Batch #:", batch_number)
print("Quantity:", production_quantity, "units")
print("Concentration:", concentration_percent, "%")

# =============================================================================
# 3. VARIABLE NAMING CONVENTIONS
# =============================================================================

# Good naming (snake_case for Python)
total_production = 1000
raw_material_cost = 150.75
safety_factor = 1.5

# Descriptive names for industry context
sodium_hydroxide_concentration = 25.0  # percentage
production_line_efficiency = 0.85      # 85%
daily_output_liters = 10000

# =============================================================================
# 4. STRING FORMATTING
# =============================================================================

# f-strings (recommended - Python 3.6+)
print(f"\nProduct: {product_name}")
print(f"Batch: {batch_number}")
print(f"Concentration: {concentration_percent}%")
print(f"Unit Price: ${price_per_unit:.2f}")

# Formatted calculations
total_value = production_quantity * price_per_unit
print(f"Total Production Value: ${total_value:,.2f}")

# =============================================================================
# 5. EXERCISES
# =============================================================================

"""
Exercise 1: Create variables for a cleaning product batch
- Product name
- Batch date
- Volume in liters
- Active ingredient percentage
- Print all information using f-strings

Exercise 2: Calculate and print:
- Total cost for 500 units at $15.99 each
- Dilution ratio (1:10 means 1 part product, 10 parts water)
"""

# Your code here:
# ...
