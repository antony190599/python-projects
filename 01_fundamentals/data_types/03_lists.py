"""
Data Types: Lists
=================
Ordered, mutable collections for managing production data.
"""

# =============================================================================
# 1. CREATING LISTS
# =============================================================================

print("=== Creating Lists ===\n")

# Empty list
inventory = []

# List with items
products = ["Degreaser", "Sanitizer", "Floor Cleaner", "Glass Cleaner"]
quantities = [500, 300, 750, 200]
prices = [24.99, 19.50, 15.75, 12.99]

print(f"Products: {products}")
print(f"Quantities: {quantities}")
print(f"Prices: {prices}")

# Mixed types
batch_info = ["Batch-2024-001", 500, 25.5, True, "2024-01-15"]
print(f"\nBatch info: {batch_info}")

# =============================================================================
# 2. ACCESSING ELEMENTS
# =============================================================================

print("\n=== Accessing Elements ===\n")

print(f"First product: {products[0]}")
print(f"Second product: {products[1]}")
print(f"Last product: {products[-1]}")
print(f"Second to last: {products[-2]}")

# Slicing
print(f"\nFirst two: {products[:2]}")
print(f"Last two: {products[-2:]}")
print(f"Middle: {products[1:3]}")

# =============================================================================
# 3. MODIFYING LISTS
# =============================================================================

print("\n=== Modifying Lists ===\n")

# Change element
products[0] = "Heavy Duty Degreaser"
print(f"Modified: {products}")

# Add elements
products.append("Disinfectant")
print(f"After append: {products}")

products.insert(0, "All-Purpose Cleaner")
print(f"After insert: {products}")

# Remove elements
removed = products.pop()  # Removes last
print(f"Removed: {removed}")
print(f"After pop: {products}")

products.remove("Sanitizer")  # Remove by value
print(f"After remove: {products}")

# =============================================================================
# 4. LIST OPERATIONS
# =============================================================================

print("\n=== List Operations ===\n")

numbers = [100, 250, 75, 500, 320]

print(f"Numbers: {numbers}")
print(f"Length: {len(numbers)}")
print(f"Sum: {sum(numbers)}")
print(f"Min: {min(numbers)}")
print(f"Max: {max(numbers)}")
print(f"Average: {sum(numbers)/len(numbers):.2f}")

# Sorting
numbers_sorted = sorted(numbers)
print(f"\nSorted: {numbers_sorted}")
print(f"Reversed: {sorted(numbers, reverse=True)}")

# In-place sort
numbers.sort()
print(f"After sort(): {numbers}")

# =============================================================================
# 5. LIST COMPREHENSIONS
# =============================================================================

print("\n=== List Comprehensions ===\n")

# Basic comprehension
quantities = [100, 200, 300, 400, 500]
doubled = [q * 2 for q in quantities]
print(f"Original: {quantities}")
print(f"Doubled: {doubled}")

# With condition
prices = [10, 25, 5, 30, 15, 40]
expensive = [p for p in prices if p > 20]
print(f"\nAll prices: {prices}")
print(f"Expensive (>20): {expensive}")

# Transform with condition
discounted = [p * 0.9 if p > 20 else p for p in prices]
print(f"Discounted (10% off if >20): {discounted}")

# =============================================================================
# 6. WORKING WITH PARALLEL LISTS
# =============================================================================

print("\n=== Parallel Lists ===\n")

products = ["Degreaser", "Sanitizer", "Floor Cleaner"]
quantities = [500, 300, 750]
prices = [24.99, 19.50, 15.75]

# Using zip
print("Inventory Report:")
print("-" * 45)
for product, qty, price in zip(products, quantities, prices):
    total = qty * price
    print(f"{product:<15} {qty:>5} units × ${price:>6.2f} = ${total:>10,.2f}")

# Using enumerate
print("\n\nNumbered List:")
for i, product in enumerate(products, 1):
    print(f"{i}. {product}")

# =============================================================================
# 7. NESTED LISTS (2D Data)
# =============================================================================

print("\n=== Nested Lists ===\n")

# Production data: [product, quantity, concentration]
batches = [
    ["Degreaser", 500, 25.0],
    ["Sanitizer", 300, 15.5],
    ["Floor Cleaner", 750, 10.0],
    ["Disinfectant", 400, 5.0]
]

print("Production Batches:")
print("-" * 40)
for batch in batches:
    print(f"{batch[0]:<15} {batch[1]:>5} units @ {batch[2]:>5.1f}%")

# Access specific element
print(f"\nSecond batch, quantity: {batches[1][1]}")

# =============================================================================
# 8. COMMON LIST PATTERNS
# =============================================================================

print("\n=== Common Patterns ===\n")

# Finding index
products = ["A", "B", "C", "D"]
index = products.index("C")
print(f"Index of 'C': {index}")

# Counting occurrences
readings = [7.0, 7.2, 7.0, 7.1, 7.0, 7.3]
count_7 = readings.count(7.0)
print(f"pH readings: {readings}")
print(f"Count of 7.0: {count_7}")

# Check if item exists
if "B" in products:
    print("'B' is in products")

# Copy a list (not reference)
original = [1, 2, 3]
copy = original.copy()  # or original[:]
copy[0] = 999
print(f"\nOriginal: {original}")
print(f"Copy: {copy}")

# =============================================================================
# 9. EXERCISES
# =============================================================================

"""
Exercise 1: Inventory Management
Create a list of 5 products with quantities.
- Add a new product
- Remove one product
- Calculate total inventory

Exercise 2: Quality Control
Given pH readings: [7.1, 6.8, 7.3, 6.9, 7.0, 7.4, 6.7]
- Find readings outside range 6.9-7.1
- Calculate average pH
- Count readings within specification

Exercise 3: Production Analysis
Create nested list with: [product, produced, defects]
Calculate and display defect rate for each product
"""

# Your code here:
# ...
