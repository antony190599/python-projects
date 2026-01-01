"""
Control Flow: Conditionals (if/elif/else)
==========================================
Decision making in industrial processes.
"""

# =============================================================================
# 1. BASIC IF STATEMENTS
# =============================================================================

print("=== Basic If Statements ===\n")

temperature = 75  # Celsius

if temperature > 80:
    print("WARNING: Temperature too high!")

if temperature < 60:
    print("WARNING: Temperature too low!")

if 60 <= temperature <= 80:
    print(f"Temperature {temperature}°C is within range")

# =============================================================================
# 2. IF-ELSE
# =============================================================================

print("\n=== If-Else ===\n")

ph_reading = 7.5
acceptable_min = 6.5
acceptable_max = 7.5

if acceptable_min <= ph_reading <= acceptable_max:
    print(f"pH {ph_reading}: PASSED quality control")
else:
    print(f"pH {ph_reading}: FAILED quality control")

# Batch approval
defect_rate = 2.5  # percentage

if defect_rate <= 3.0:
    status = "APPROVED"
else:
    status = "REJECTED"

print(f"Defect rate: {defect_rate}% - Status: {status}")

# =============================================================================
# 3. IF-ELIF-ELSE
# =============================================================================

print("\n=== If-Elif-Else ===\n")

concentration = 35

if concentration < 10:
    grade = "Light"
elif concentration < 25:
    grade = "Standard"
elif concentration < 40:
    grade = "Heavy Duty"
else:
    grade = "Industrial Strength"

print(f"Concentration {concentration}%: {grade}")

# Quality grading
score = 92

if score >= 95:
    quality = "A+"
elif score >= 90:
    quality = "A"
elif score >= 85:
    quality = "B"
elif score >= 80:
    quality = "C"
else:
    quality = "Reject"

print(f"Score {score}: Grade {quality}")

# =============================================================================
# 4. COMPARISON OPERATORS
# =============================================================================

print("\n=== Comparison Operators ===\n")

a, b = 10, 20

print(f"a = {a}, b = {b}")
print(f"a == b: {a == b}")
print(f"a != b: {a != b}")
print(f"a < b: {a < b}")
print(f"a > b: {a > b}")
print(f"a <= b: {a <= b}")
print(f"a >= b: {a >= b}")

# =============================================================================
# 5. LOGICAL OPERATORS
# =============================================================================

print("\n=== Logical Operators ===\n")

temp = 72
pressure = 1.5
ph = 7.0

# AND - all conditions must be true
if temp > 60 and temp < 80 and pressure < 2.0:
    print("Temperature AND pressure in range")

# OR - at least one condition must be true
if temp > 100 or pressure > 3.0:
    print("ALERT: Temperature OR pressure exceeded!")
else:
    print("All parameters normal")

# NOT - negation
is_hazardous = False
if not is_hazardous:
    print("Product is safe for regular handling")

# Combined conditions
if (temp > 60 and temp < 80) and (ph >= 6.5 and ph <= 7.5):
    print("All quality parameters PASSED")

# =============================================================================
# 6. TERNARY OPERATOR
# =============================================================================

print("\n=== Ternary Operator ===\n")

quantity = 150
reorder_point = 100

# Traditional if-else
if quantity < reorder_point:
    status = "REORDER"
else:
    status = "OK"

# Ternary (one-liner)
status = "REORDER" if quantity < reorder_point else "OK"
print(f"Inventory: {quantity}, Status: {status}")

# With calculation
discount = 0.10 if quantity >= 100 else 0.05
print(f"Discount: {discount*100}%")

# =============================================================================
# 7. NESTED CONDITIONS
# =============================================================================

print("\n=== Nested Conditions ===\n")

product_type = "chemical"
hazard_class = 3
quantity_kg = 500

if product_type == "chemical":
    if hazard_class >= 4:
        print("RESTRICTED: Special handling required")
        if quantity_kg > 100:
            print("ALERT: Large quantity hazardous material")
    else:
        print("Standard chemical handling procedures")
else:
    print("Non-chemical product")

# =============================================================================
# 8. PRACTICAL EXAMPLES
# =============================================================================

print("\n=== Production Line Check ===\n")

def check_batch_quality(temp, ph, concentration, pressure):
    """Check if batch meets all quality criteria."""
    issues = []

    if temp < 20 or temp > 30:
        issues.append(f"Temperature out of range: {temp}°C")

    if ph < 6.8 or ph > 7.2:
        issues.append(f"pH out of range: {ph}")

    if concentration < 24 or concentration > 26:
        issues.append(f"Concentration out of spec: {concentration}%")

    if pressure > 2.5:
        issues.append(f"Pressure too high: {pressure} bar")

    if not issues:
        return "PASSED", []
    else:
        return "FAILED", issues

# Test batches
batches = [
    {"id": "B001", "temp": 25, "ph": 7.0, "conc": 25.0, "press": 2.0},
    {"id": "B002", "temp": 32, "ph": 6.5, "conc": 25.0, "press": 2.0},
    {"id": "B003", "temp": 24, "ph": 7.1, "conc": 27.0, "press": 3.0},
]

for batch in batches:
    result, issues = check_batch_quality(
        batch["temp"], batch["ph"], batch["conc"], batch["press"]
    )
    print(f"Batch {batch['id']}: {result}")
    for issue in issues:
        print(f"  - {issue}")

# =============================================================================
# 9. EXERCISES
# =============================================================================

"""
Exercise 1: Temperature Control
Write conditions to categorize temperature:
- Below 0: "Frozen"
- 0-15: "Cold"
- 15-25: "Room temperature"
- 25-40: "Warm"
- Above 40: "Hot"

Exercise 2: Order Processing
Based on order value:
- < $100: No discount
- $100-500: 5% discount
- $500-1000: 10% discount
- > $1000: 15% discount
Calculate final price

Exercise 3: Safety Check
Given: flammable (bool), temperature, near_ignition_source (bool)
Write conditions to determine safety level:
- CRITICAL: flammable AND near ignition AND temp > 50
- WARNING: flammable AND (near ignition OR temp > 40)
- CAUTION: flammable
- SAFE: otherwise
"""

# Your code here:
# ...
