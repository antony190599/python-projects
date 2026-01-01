"""
Data Types: Strings
===================
Working with text data for product labels, reports, and data processing.
"""

# =============================================================================
# 1. CREATING STRINGS
# =============================================================================

print("=== Creating Strings ===\n")

# Single and double quotes
product_name = 'Industrial Degreaser'
company = "ChemCorp Industries"
description = "Heavy-duty cleaning solution"

# Multi-line strings
safety_warning = """WARNING:
- Keep out of reach of children
- Use in well-ventilated area
- Wear protective gloves"""

print(product_name)
print(safety_warning)

# =============================================================================
# 2. STRING OPERATIONS
# =============================================================================

print("\n=== String Operations ===\n")

# Concatenation
full_name = company + " - " + product_name
print(f"Full name: {full_name}")

# Repetition
separator = "=" * 40
print(separator)

# Length
print(f"Product name length: {len(product_name)} characters")

# =============================================================================
# 3. STRING METHODS
# =============================================================================

print("\n=== String Methods ===\n")

sample = "  Industrial Cleaner XL-500  "

# Case methods
print(f"Original: '{sample}'")
print(f"upper(): '{sample.upper()}'")
print(f"lower(): '{sample.lower()}'")
print(f"title(): '{sample.title()}'")
print(f"strip(): '{sample.strip()}'")

# Search methods
product = "Sodium Hydroxide Solution 25%"
print(f"\nProduct: {product}")
print(f"find('Sodium'): {product.find('Sodium')}")
print(f"find('Chloride'): {product.find('Chloride')}")  # -1 = not found
print(f"'Hydroxide' in product: {'Hydroxide' in product}")
print(f"startswith('Sodium'): {product.startswith('Sodium')}")
print(f"endswith('%'): {product.endswith('%')}")

# Replace
new_product = product.replace("25%", "50%")
print(f"Replaced: {new_product}")

# =============================================================================
# 4. STRING FORMATTING
# =============================================================================

print("\n=== String Formatting ===\n")

product = "Cleaner Pro"
batch = 2024001
concentration = 15.5
price = 24.99

# f-strings (recommended)
print(f"Product: {product}")
print(f"Batch: {batch}")
print(f"Concentration: {concentration:.1f}%")
print(f"Price: ${price:.2f}")

# Number formatting
quantity = 1500000
print(f"Quantity: {quantity:,}")           # Thousand separator
print(f"Quantity: {quantity:>15,}")        # Right-aligned
print(f"Batch: {batch:08d}")               # Zero-padded

# Alignment
print("\n--- Product Report ---")
print(f"{'Product:':<15} {product}")
print(f"{'Batch:':<15} {batch}")
print(f"{'Price:':<15} ${price:.2f}")

# =============================================================================
# 5. SPLITTING AND JOINING
# =============================================================================

print("\n=== Split and Join ===\n")

# Splitting strings
ingredient_list = "Water,Sodium Hydroxide,Surfactant,Fragrance"
ingredients = ingredient_list.split(",")
print(f"Ingredients: {ingredients}")

# Joining lists
components = ["Degreaser", "Sanitizer", "Brightener"]
combined = " + ".join(components)
print(f"Combined: {combined}")

# Parsing data
data_line = "2024-01-15|Batch-001|500|25.5"
parts = data_line.split("|")
date, batch, quantity, concentration = parts
print(f"\nParsed data:")
print(f"  Date: {date}")
print(f"  Batch: {batch}")
print(f"  Quantity: {quantity}")
print(f"  Concentration: {concentration}%")

# =============================================================================
# 6. STRING SLICING
# =============================================================================

print("\n=== String Slicing ===\n")

product_code = "CL-DGR-2024-001"

print(f"Code: {product_code}")
print(f"First 2 chars: {product_code[:2]}")      # CL
print(f"Category: {product_code[3:6]}")           # DGR
print(f"Year: {product_code[7:11]}")              # 2024
print(f"Last 3 chars: {product_code[-3:]}")       # 001

# =============================================================================
# 7. PRACTICAL EXAMPLES
# =============================================================================

print("\n=== Practical Examples ===\n")

# Generate product label
def create_label(name, batch, concentration, volume):
    label = f"""
╔══════════════════════════════════════╗
║  {name.upper():^36}  ║
╠══════════════════════════════════════╣
║  Batch: {batch:<28}  ║
║  Concentration: {concentration:>5.1f}%{' '*17}  ║
║  Volume: {volume:>6} mL{' '*18}  ║
╚══════════════════════════════════════╝
"""
    return label

print(create_label("Industrial Cleaner", "2024-001", 15.5, 1000))

# =============================================================================
# 8. EXERCISES
# =============================================================================

"""
Exercise 1: Parse a product code
Code format: "PRD-CAT-YYYY-NNN"
Extract: Product type, Category, Year, Number

Exercise 2: Create a formatted price list
Products and prices:
- Degreaser: $24.99
- Sanitizer: $19.50
- Floor Cleaner: $15.75
Display aligned columns

Exercise 3: Clean and standardize
Input: "  SODIUM hydroxide SOLUTION  "
Output: "Sodium Hydroxide Solution"
"""

# Your code here:
# ...
