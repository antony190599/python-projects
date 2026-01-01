"""
Data Types: Dictionaries
========================
Key-value pairs for structured data storage.
"""

# =============================================================================
# 1. CREATING DICTIONARIES
# =============================================================================

print("=== Creating Dictionaries ===\n")

# Empty dictionary
product = {}

# Dictionary with data
product = {
    "name": "Industrial Degreaser",
    "batch": "2024-001",
    "concentration": 25.0,
    "volume_liters": 500,
    "price": 24.99,
    "approved": True
}

print("Product:")
for key, value in product.items():
    print(f"  {key}: {value}")

# =============================================================================
# 2. ACCESSING VALUES
# =============================================================================

print("\n=== Accessing Values ===\n")

# Direct access
print(f"Name: {product['name']}")
print(f"Concentration: {product['concentration']}%")

# Safe access with get()
print(f"Price: {product.get('price')}")
print(f"Expiry: {product.get('expiry', 'Not specified')}")  # Default value

# =============================================================================
# 3. MODIFYING DICTIONARIES
# =============================================================================

print("\n=== Modifying Dictionaries ===\n")

# Update value
product["price"] = 27.99
print(f"New price: ${product['price']}")

# Add new key
product["expiry_date"] = "2025-01-15"
product["storage_temp"] = "15-25°C"
print(f"Added fields: expiry_date, storage_temp")

# Remove key
del product["approved"]
print("Removed 'approved' field")

# Pop with default
removed = product.pop("storage_temp", None)
print(f"Popped: {removed}")

# =============================================================================
# 4. DICTIONARY METHODS
# =============================================================================

print("\n=== Dictionary Methods ===\n")

sample = {"a": 1, "b": 2, "c": 3}

print(f"Keys: {list(sample.keys())}")
print(f"Values: {list(sample.values())}")
print(f"Items: {list(sample.items())}")

# Check if key exists
if "concentration" in product:
    print(f"\nConcentration exists: {product['concentration']}%")

# Update multiple values
product.update({
    "color": "Blue",
    "fragrance": "Fresh"
})
print(f"After update: {list(product.keys())}")

# =============================================================================
# 5. NESTED DICTIONARIES
# =============================================================================

print("\n=== Nested Dictionaries ===\n")

batch = {
    "batch_id": "2024-001",
    "product": {
        "name": "Degreaser Pro",
        "type": "Industrial Cleaner"
    },
    "production": {
        "date": "2024-01-15",
        "quantity": 500,
        "line": "A1"
    },
    "quality": {
        "ph": 7.2,
        "concentration": 25.0,
        "passed": True
    }
}

print(f"Batch: {batch['batch_id']}")
print(f"Product: {batch['product']['name']}")
print(f"Quantity: {batch['production']['quantity']} units")
print(f"QC Passed: {batch['quality']['passed']}")

# =============================================================================
# 6. DICTIONARY COMPREHENSIONS
# =============================================================================

print("\n=== Dictionary Comprehensions ===\n")

# Create from lists
products = ["Degreaser", "Sanitizer", "Cleaner"]
prices = [24.99, 19.50, 15.75]

price_dict = {p: pr for p, pr in zip(products, prices)}
print(f"Price dictionary: {price_dict}")

# Transform values
discounted = {k: round(v * 0.9, 2) for k, v in price_dict.items()}
print(f"10% discount: {discounted}")

# Filter
expensive = {k: v for k, v in price_dict.items() if v > 18}
print(f"Expensive items: {expensive}")

# =============================================================================
# 7. PRACTICAL EXAMPLES
# =============================================================================

print("\n=== Practical Examples ===\n")

# Product inventory
inventory = {
    "DGR-001": {"name": "Degreaser", "qty": 500, "reorder": 100},
    "SAN-001": {"name": "Sanitizer", "qty": 75, "reorder": 100},
    "CLN-001": {"name": "Floor Cleaner", "qty": 300, "reorder": 150}
}

print("Inventory Status:")
print("-" * 50)
for code, data in inventory.items():
    status = "LOW STOCK" if data["qty"] < data["reorder"] else "OK"
    print(f"{code}: {data['name']:<15} Qty: {data['qty']:>4} [{status}]")

# Count products needing reorder
reorder_needed = sum(1 for data in inventory.values()
                     if data["qty"] < data["reorder"])
print(f"\nProducts needing reorder: {reorder_needed}")

# =============================================================================
# 8. CHEMICAL FORMULATION EXAMPLE
# =============================================================================

print("\n=== Chemical Formulation ===\n")

formulation = {
    "name": "All-Purpose Cleaner",
    "ingredients": {
        "Water": 85.0,
        "Surfactant": 8.0,
        "Sodium Hydroxide": 2.0,
        "Fragrance": 0.5,
        "Preservative": 0.3,
        "Dye": 0.1,
        "Other": 4.1
    },
    "ph_range": (9.0, 10.0),
    "shelf_life_months": 24
}

print(f"Product: {formulation['name']}")
print(f"pH Range: {formulation['ph_range'][0]} - {formulation['ph_range'][1]}")
print(f"\nIngredients:")
for ingredient, percent in formulation["ingredients"].items():
    print(f"  {ingredient:<20} {percent:>5.1f}%")

total = sum(formulation["ingredients"].values())
print(f"  {'Total:':<20} {total:>5.1f}%")

# =============================================================================
# 9. EXERCISES
# =============================================================================

"""
Exercise 1: Create Product Dictionary
Create a dictionary for a cleaning product with:
- Name, batch number, production date
- Concentration, volume, price
- Safety data (flammable, corrosive, toxic)

Exercise 2: Inventory Lookup
Create an inventory dictionary with product codes as keys.
Write code to:
- Look up a product by code
- Update quantity
- Find all low stock items

Exercise 3: Formulation Calculator
Given a formulation dictionary with percentages,
calculate actual amounts needed for a 1000L batch.
"""

# Your code here:
# ...
