"""
Functions: Basic Functions
==========================
Reusable code blocks for industrial calculations.
"""

# =============================================================================
# 1. DEFINING FUNCTIONS
# =============================================================================

print("=== Defining Functions ===\n")


def greet():
    """Simple function with no parameters."""
    print("Welcome to the Production Management System")


def print_separator():
    """Print a visual separator."""
    print("=" * 50)


# Calling functions
greet()
print_separator()


# =============================================================================
# 2. FUNCTIONS WITH PARAMETERS
# =============================================================================

print("\n=== Functions with Parameters ===\n")


def calculate_total_cost(quantity, unit_price):
    """Calculate total cost from quantity and price."""
    total = quantity * unit_price
    print(f"{quantity} units × ${unit_price:.2f} = ${total:.2f}")


calculate_total_cost(100, 24.99)
calculate_total_cost(500, 15.50)


def print_batch_info(batch_id, product, quantity):
    """Display formatted batch information."""
    print(f"Batch: {batch_id}")
    print(f"  Product: {product}")
    print(f"  Quantity: {quantity} units")


print()
print_batch_info("2024-001", "Degreaser", 500)


# =============================================================================
# 3. RETURN VALUES
# =============================================================================

print("\n=== Return Values ===\n")


def calculate_area(length, width):
    """Calculate and return area."""
    return length * width


def calculate_cost(quantity, unit_price, discount=0):
    """Calculate total cost with optional discount."""
    subtotal = quantity * unit_price
    discount_amount = subtotal * discount
    total = subtotal - discount_amount
    return total


# Using return values
area = calculate_area(10, 5)
print(f"Area: {area} sq units")

cost = calculate_cost(100, 25.00, 0.10)
print(f"Cost with 10% discount: ${cost:.2f}")


def get_batch_stats(quantities):
    """Return multiple values: min, max, average."""
    return min(quantities), max(quantities), sum(quantities) / len(quantities)


quantities = [100, 250, 175, 300, 225]
min_qty, max_qty, avg_qty = get_batch_stats(quantities)
print(f"\nBatch Stats: Min={min_qty}, Max={max_qty}, Avg={avg_qty:.1f}")


# =============================================================================
# 4. DEFAULT PARAMETERS
# =============================================================================

print("\n=== Default Parameters ===\n")


def create_product_code(category, year=2024, sequence=1):
    """Generate product code with defaults."""
    return f"{category}-{year}-{sequence:04d}"


print(create_product_code("CLN"))
print(create_product_code("DGR", 2024, 42))
print(create_product_code("SAN", sequence=100))


def calculate_dilution(concentrate_percent, target_percent=10, total_volume=100):
    """Calculate dilution requirements."""
    concentrate_needed = (target_percent / concentrate_percent) * total_volume
    water_needed = total_volume - concentrate_needed
    return concentrate_needed, water_needed


conc, water = calculate_dilution(40)
print(f"\nDilution: {conc:.1f}L concentrate + {water:.1f}L water")

conc, water = calculate_dilution(50, target_percent=5, total_volume=200)
print(f"Dilution: {conc:.1f}L concentrate + {water:.1f}L water")


# =============================================================================
# 5. KEYWORD ARGUMENTS
# =============================================================================

print("\n=== Keyword Arguments ===\n")


def create_batch_record(batch_id, product, quantity, concentration,
                        temperature=25, operator="System"):
    """Create a batch record with named parameters."""
    return {
        "batch_id": batch_id,
        "product": product,
        "quantity": quantity,
        "concentration": concentration,
        "temperature": temperature,
        "operator": operator
    }


# Positional arguments
batch1 = create_batch_record("B001", "Cleaner", 500, 25.0)

# Keyword arguments (more readable)
batch2 = create_batch_record(
    batch_id="B002",
    product="Degreaser",
    quantity=300,
    concentration=35.0,
    temperature=28,
    operator="John"
)

print(f"Batch 1: {batch1['batch_id']} - {batch1['product']}")
print(f"Batch 2: {batch2['batch_id']} - {batch2['product']} by {batch2['operator']}")


# =============================================================================
# 6. VARIABLE-LENGTH ARGUMENTS
# =============================================================================

print("\n=== Variable-Length Arguments ===\n")


def calculate_average(*values):
    """Calculate average of any number of values."""
    if not values:
        return 0
    return sum(values) / len(values)


print(f"Average of 10, 20, 30: {calculate_average(10, 20, 30):.2f}")
print(f"Average of 5 values: {calculate_average(85, 90, 88, 92, 87):.2f}")


def create_report(**data):
    """Create report from keyword arguments."""
    print("--- Report ---")
    for key, value in data.items():
        print(f"  {key}: {value}")


create_report(
    product="Degreaser",
    batch="2024-001",
    quantity=500,
    status="Approved"
)


# =============================================================================
# 7. DOCSTRINGS AND TYPE HINTS
# =============================================================================

print("\n=== Docstrings and Type Hints ===\n")


def calculate_yield(actual: float, theoretical: float) -> float:
    """
    Calculate percentage yield of a chemical process.

    Args:
        actual: Actual amount produced (kg)
        theoretical: Expected amount (kg)

    Returns:
        Percentage yield as float

    Example:
        >>> calculate_yield(475, 500)
        95.0
    """
    if theoretical <= 0:
        return 0.0
    return (actual / theoretical) * 100


yield_percent = calculate_yield(475, 500)
print(f"Yield: {yield_percent}%")

# Access docstring
print(f"\nFunction documentation:")
print(calculate_yield.__doc__)


# =============================================================================
# 8. PRACTICAL EXAMPLES
# =============================================================================

print("\n=== Practical Functions ===\n")


def check_ph_range(ph: float, min_ph: float = 6.5, max_ph: float = 7.5) -> tuple:
    """Check if pH is within acceptable range."""
    if ph < min_ph:
        return False, "Too acidic"
    elif ph > max_ph:
        return False, "Too alkaline"
    return True, "Within range"


def process_quality_batch(readings: list) -> dict:
    """Analyze batch quality readings."""
    passed = 0
    failed = 0
    results = []

    for reading in readings:
        ok, message = check_ph_range(reading)
        results.append({"ph": reading, "passed": ok, "message": message})
        if ok:
            passed += 1
        else:
            failed += 1

    return {
        "total": len(readings),
        "passed": passed,
        "failed": failed,
        "pass_rate": passed / len(readings) * 100 if readings else 0,
        "results": results
    }


# Test the functions
readings = [7.0, 6.8, 7.2, 5.5, 7.1, 8.0, 6.9]
report = process_quality_batch(readings)

print(f"Quality Report:")
print(f"  Samples: {report['total']}")
print(f"  Passed: {report['passed']}")
print(f"  Failed: {report['failed']}")
print(f"  Pass Rate: {report['pass_rate']:.1f}%")


# =============================================================================
# 9. EXERCISES
# =============================================================================

"""
Exercise 1: Unit Converter
Create functions to convert between:
- Liters and gallons (1 gallon = 3.785 liters)
- Celsius and Fahrenheit
- Kilograms and pounds

Exercise 2: Cost Calculator
Create a function that takes:
- Raw material cost
- Labor cost
- Overhead cost
- Units produced
- Markup percentage (default 30%)
Returns: cost per unit, selling price, profit per unit

Exercise 3: Batch Validator
Create a function that validates a batch dictionary:
- Must have: batch_id, product, quantity, date
- Quantity must be > 0
- Returns: (is_valid, list of errors)
"""

# Your code here:
# ...
