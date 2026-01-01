"""
Control Flow: Loops (for, while)
================================
Iteration for batch processing and data analysis.
"""

# =============================================================================
# 1. FOR LOOPS
# =============================================================================

print("=== For Loops ===\n")

# Iterating over list
products = ["Degreaser", "Sanitizer", "Floor Cleaner", "Disinfectant"]

print("Product List:")
for product in products:
    print(f"  - {product}")

# With index using enumerate
print("\nNumbered List:")
for i, product in enumerate(products, 1):
    print(f"  {i}. {product}")

# =============================================================================
# 2. RANGE FUNCTION
# =============================================================================

print("\n=== Range Function ===\n")

# Basic range
print("Batch numbers:")
for i in range(1, 6):
    print(f"  Batch-2024-{i:03d}")

# With step
print("\nEvery 5th unit inspection:")
for unit in range(0, 51, 10):
    print(f"  Inspect unit {unit}")

# Countdown
print("\nProcess countdown:")
for i in range(5, 0, -1):
    print(f"  {i}...")
print("  Process complete!")

# =============================================================================
# 3. ITERATING OVER DICTIONARIES
# =============================================================================

print("\n=== Dictionary Iteration ===\n")

inventory = {
    "Degreaser": 500,
    "Sanitizer": 300,
    "Floor Cleaner": 750,
    "Glass Cleaner": 200
}

# Keys only
print("Products:")
for product in inventory:
    print(f"  {product}")

# Values only
print("\nQuantities:")
for qty in inventory.values():
    print(f"  {qty} units")

# Key-value pairs
print("\nInventory Report:")
for product, qty in inventory.items():
    status = "LOW" if qty < 250 else "OK"
    print(f"  {product}: {qty} [{status}]")

# =============================================================================
# 4. WHILE LOOPS
# =============================================================================

print("\n=== While Loops ===\n")

# Basic while loop
tank_level = 100  # percentage
print("Tank draining simulation:")
while tank_level > 0:
    print(f"  Level: {tank_level}%")
    tank_level -= 25

print("  Tank empty!")

# Production until target
print("\nProduction run:")
produced = 0
target = 500
batch_size = 100

while produced < target:
    produced += batch_size
    remaining = target - produced if target > produced else 0
    print(f"  Produced: {produced}, Remaining: {remaining}")

# =============================================================================
# 5. LOOP CONTROL: BREAK AND CONTINUE
# =============================================================================

print("\n=== Break and Continue ===\n")

# Break - exit loop early
print("Quality check (stop at first failure):")
readings = [7.0, 7.1, 6.9, 5.5, 7.0, 7.2]

for i, ph in enumerate(readings, 1):
    if ph < 6.5 or ph > 7.5:
        print(f"  Sample {i}: pH {ph} - FAILED! Stopping inspection.")
        break
    print(f"  Sample {i}: pH {ph} - Passed")

# Continue - skip current iteration
print("\nProcess only valid readings:")
readings = [25.0, -1, 26.5, None, 24.8, 0, 25.2]

valid_readings = []
for reading in readings:
    if reading is None or reading <= 0:
        continue  # Skip invalid
    valid_readings.append(reading)
    print(f"  Valid reading: {reading}")

print(f"  Total valid: {len(valid_readings)}")

# =============================================================================
# 6. NESTED LOOPS
# =============================================================================

print("\n=== Nested Loops ===\n")

# Production lines × Shifts
lines = ["Line A", "Line B"]
shifts = ["Morning", "Afternoon", "Night"]

print("Production Schedule:")
for line in lines:
    print(f"\n{line}:")
    for shift in shifts:
        print(f"    {shift} shift - Scheduled")

# Quality matrix
products = ["P1", "P2", "P3"]
tests = ["pH", "Conc", "Color"]

print("\n\nQuality Test Matrix:")
print("         ", end="")
for test in tests:
    print(f"{test:>8}", end="")
print()

for product in products:
    print(f"{product:>8} ", end="")
    for test in tests:
        print(f"{'  Pass':>8}", end="")
    print()

# =============================================================================
# 7. LIST COMPREHENSIONS WITH LOOPS
# =============================================================================

print("\n=== Comprehensions ===\n")

# Standard loop
quantities = [100, 200, 300, 400, 500]
doubled = []
for q in quantities:
    doubled.append(q * 2)
print(f"Doubled (loop): {doubled}")

# List comprehension (more Pythonic)
doubled = [q * 2 for q in quantities]
print(f"Doubled (comp): {doubled}")

# With condition
valid = [q for q in quantities if q >= 200]
print(f"Filter >=200: {valid}")

# =============================================================================
# 8. PRACTICAL EXAMPLES
# =============================================================================

print("\n=== Batch Processing ===\n")

batches = [
    {"id": "B001", "temp": 25, "ph": 7.0, "status": None},
    {"id": "B002", "temp": 32, "ph": 6.8, "status": None},
    {"id": "B003", "temp": 24, "ph": 7.2, "status": None},
    {"id": "B004", "temp": 28, "ph": 8.0, "status": None},
]

passed = 0
failed = 0

for batch in batches:
    # Check criteria
    temp_ok = 20 <= batch["temp"] <= 30
    ph_ok = 6.5 <= batch["ph"] <= 7.5

    if temp_ok and ph_ok:
        batch["status"] = "PASSED"
        passed += 1
    else:
        batch["status"] = "FAILED"
        failed += 1

    print(f"{batch['id']}: Temp={batch['temp']}°C, pH={batch['ph']} -> {batch['status']}")

print(f"\nSummary: {passed} passed, {failed} failed")
print(f"Pass rate: {passed/len(batches)*100:.1f}%")

# =============================================================================
# 9. EXERCISES
# =============================================================================

"""
Exercise 1: Production Counter
Simulate production: Start at 0, add random 80-120 units each hour
Stop when reaching 1000 units. Count hours needed.

Exercise 2: Quality Sampling
Given 100 items, inspect every 10th item (10, 20, 30...)
If any fails (random), stop and report position

Exercise 3: Inventory Reorder
Loop through inventory dictionary
Create reorder list for items below minimum quantity
Print reorder report with quantities needed
"""

# Your code here:
# ...
