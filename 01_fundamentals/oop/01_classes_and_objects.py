"""
Object-Oriented Programming: Classes and Objects
=================================================
Modeling industrial entities with OOP.
"""

# =============================================================================
# 1. BASIC CLASS DEFINITION
# =============================================================================

print("=== Basic Class ===\n")


class Product:
    """A basic product class."""

    def __init__(self, name, price):
        """Initialize product with name and price."""
        self.name = name
        self.price = price

    def display(self):
        """Display product information."""
        print(f"Product: {self.name}, Price: ${self.price:.2f}")


# Creating objects (instances)
product1 = Product("Industrial Degreaser", 24.99)
product2 = Product("Floor Cleaner", 15.75)

product1.display()
product2.display()


# =============================================================================
# 2. CLASS WITH MORE ATTRIBUTES
# =============================================================================

print("\n=== Chemical Product Class ===\n")


class ChemicalProduct:
    """Represents a chemical cleaning product."""

    def __init__(self, name, concentration, volume_liters, price_per_liter):
        self.name = name
        self.concentration = concentration  # percentage
        self.volume = volume_liters
        self.price_per_liter = price_per_liter

    def total_price(self):
        """Calculate total price."""
        return self.volume * self.price_per_liter

    def dilute(self, target_concentration, final_volume):
        """Calculate dilution requirements."""
        if target_concentration >= self.concentration:
            return None, None
        concentrate_needed = (target_concentration / self.concentration) * final_volume
        water_needed = final_volume - concentrate_needed
        return round(concentrate_needed, 2), round(water_needed, 2)

    def __str__(self):
        """String representation."""
        return f"{self.name} ({self.concentration}%) - {self.volume}L"


# Create and use
cleaner = ChemicalProduct("Heavy Duty Degreaser", 40.0, 20, 12.50)
print(cleaner)
print(f"Total price: ${cleaner.total_price():.2f}")

conc, water = cleaner.dilute(10.0, 100)
print(f"To make 100L of 10% solution: {conc}L concentrate + {water}L water")


# =============================================================================
# 3. CLASS ATTRIBUTES VS INSTANCE ATTRIBUTES
# =============================================================================

print("\n=== Class vs Instance Attributes ===\n")


class Batch:
    """Production batch with class-level tracking."""

    # Class attributes (shared by all instances)
    company = "ChemCorp Industries"
    total_batches = 0

    def __init__(self, batch_id, product, quantity):
        # Instance attributes (unique to each instance)
        self.batch_id = batch_id
        self.product = product
        self.quantity = quantity
        self.status = "Pending"

        # Update class attribute
        Batch.total_batches += 1

    def approve(self):
        self.status = "Approved"

    def __str__(self):
        return f"Batch {self.batch_id}: {self.product} ({self.quantity} units) - {self.status}"


batch1 = Batch("2024-001", "Degreaser", 500)
batch2 = Batch("2024-002", "Sanitizer", 300)
batch3 = Batch("2024-003", "Floor Cleaner", 750)

batch1.approve()

print(f"Company: {Batch.company}")
print(f"Total batches created: {Batch.total_batches}")
print(batch1)
print(batch2)
print(batch3)


# =============================================================================
# 4. ENCAPSULATION (PRIVATE ATTRIBUTES)
# =============================================================================

print("\n=== Encapsulation ===\n")


class Inventory:
    """Inventory management with controlled access."""

    def __init__(self, product_name, initial_quantity):
        self.product_name = product_name
        self._quantity = initial_quantity  # Protected (convention)
        self.__reorder_point = 100  # Private

    @property
    def quantity(self):
        """Get current quantity."""
        return self._quantity

    @quantity.setter
    def quantity(self, value):
        """Set quantity with validation."""
        if value < 0:
            raise ValueError("Quantity cannot be negative")
        self._quantity = value

    def add_stock(self, amount):
        """Add to inventory."""
        if amount > 0:
            self._quantity += amount
            print(f"Added {amount}. New quantity: {self._quantity}")

    def remove_stock(self, amount):
        """Remove from inventory."""
        if amount > self._quantity:
            print("Error: Insufficient stock")
            return False
        self._quantity -= amount
        print(f"Removed {amount}. New quantity: {self._quantity}")
        return True

    def needs_reorder(self):
        """Check if reorder is needed."""
        return self._quantity < self.__reorder_point


inv = Inventory("Degreaser", 150)
print(f"Current quantity: {inv.quantity}")
inv.remove_stock(75)
print(f"Needs reorder: {inv.needs_reorder()}")


# =============================================================================
# 5. INHERITANCE
# =============================================================================

print("\n=== Inheritance ===\n")


class Product:
    """Base product class."""

    def __init__(self, name, price, sku):
        self.name = name
        self.price = price
        self.sku = sku

    def display_info(self):
        print(f"SKU: {self.sku}")
        print(f"Name: {self.name}")
        print(f"Price: ${self.price:.2f}")


class ChemicalCleaningProduct(Product):
    """Chemical product inheriting from Product."""

    def __init__(self, name, price, sku, concentration, ph_level):
        super().__init__(name, price, sku)  # Call parent constructor
        self.concentration = concentration
        self.ph_level = ph_level

    def display_info(self):
        super().display_info()  # Call parent method
        print(f"Concentration: {self.concentration}%")
        print(f"pH Level: {self.ph_level}")

    def is_corrosive(self):
        return self.ph_level < 3 or self.ph_level > 11


class IndustrialProduct(Product):
    """Industrial product with additional specs."""

    def __init__(self, name, price, sku, hazard_class, storage_temp):
        super().__init__(name, price, sku)
        self.hazard_class = hazard_class
        self.storage_temp = storage_temp

    def display_info(self):
        super().display_info()
        print(f"Hazard Class: {self.hazard_class}")
        print(f"Storage: {self.storage_temp}")


# Using inheritance
print("Chemical Product:")
chem = ChemicalCleaningProduct("Degreaser Pro", 29.99, "CHM-001", 35.0, 12.5)
chem.display_info()
print(f"Corrosive: {chem.is_corrosive()}")

print("\nIndustrial Product:")
ind = IndustrialProduct("Acid Cleaner", 45.00, "IND-001", 8, "5-15°C")
ind.display_info()


# =============================================================================
# 6. COMPOSITION
# =============================================================================

print("\n=== Composition ===\n")


class QualityTest:
    """Quality test result."""

    def __init__(self, test_name, value, min_spec, max_spec):
        self.test_name = test_name
        self.value = value
        self.min_spec = min_spec
        self.max_spec = max_spec

    @property
    def passed(self):
        return self.min_spec <= self.value <= self.max_spec

    def __str__(self):
        status = "PASS" if self.passed else "FAIL"
        return f"{self.test_name}: {self.value} [{self.min_spec}-{self.max_spec}] {status}"


class ProductionBatch:
    """Batch with quality tests (composition)."""

    def __init__(self, batch_id, product):
        self.batch_id = batch_id
        self.product = product
        self.tests = []  # Composition: batch HAS tests

    def add_test(self, test):
        self.tests.append(test)

    def all_passed(self):
        return all(test.passed for test in self.tests)

    def generate_report(self):
        print(f"\n--- Quality Report: {self.batch_id} ---")
        print(f"Product: {self.product}")
        for test in self.tests:
            print(f"  {test}")
        status = "APPROVED" if self.all_passed() else "REJECTED"
        print(f"Overall: {status}")


# Create batch with tests
batch = ProductionBatch("2024-001", "Industrial Cleaner")
batch.add_test(QualityTest("pH", 7.2, 6.5, 7.5))
batch.add_test(QualityTest("Concentration", 24.8, 24.0, 26.0))
batch.add_test(QualityTest("Viscosity", 150, 100, 200))
batch.add_test(QualityTest("Color", 8.5, 8.0, 9.0))

batch.generate_report()


# =============================================================================
# 7. PRACTICAL EXAMPLE: INVENTORY SYSTEM
# =============================================================================

print("\n=== Complete Inventory System ===\n")


class InventoryItem:
    """Single inventory item."""

    def __init__(self, sku, name, quantity, min_stock, unit_cost):
        self.sku = sku
        self.name = name
        self.quantity = quantity
        self.min_stock = min_stock
        self.unit_cost = unit_cost

    @property
    def value(self):
        return self.quantity * self.unit_cost

    @property
    def needs_reorder(self):
        return self.quantity < self.min_stock


class InventoryManager:
    """Manages collection of inventory items."""

    def __init__(self):
        self.items = {}

    def add_item(self, item):
        self.items[item.sku] = item

    def get_item(self, sku):
        return self.items.get(sku)

    def total_value(self):
        return sum(item.value for item in self.items.values())

    def items_needing_reorder(self):
        return [item for item in self.items.values() if item.needs_reorder]

    def generate_report(self):
        print("\n--- Inventory Report ---")
        print(f"{'SKU':<10} {'Name':<20} {'Qty':>8} {'Value':>12} {'Status':<10}")
        print("-" * 62)
        for item in self.items.values():
            status = "LOW" if item.needs_reorder else "OK"
            print(f"{item.sku:<10} {item.name:<20} {item.quantity:>8} ${item.value:>10,.2f} {status:<10}")
        print("-" * 62)
        print(f"{'Total Value:':<40} ${self.total_value():>10,.2f}")


# Use the system
manager = InventoryManager()
manager.add_item(InventoryItem("DGR-001", "Degreaser", 500, 100, 12.50))
manager.add_item(InventoryItem("SAN-001", "Sanitizer", 75, 100, 8.75))
manager.add_item(InventoryItem("CLN-001", "Floor Cleaner", 300, 150, 6.25))

manager.generate_report()

print("\nItems needing reorder:")
for item in manager.items_needing_reorder():
    print(f"  - {item.name}: {item.quantity} units (min: {item.min_stock})")


# =============================================================================
# 8. EXERCISES
# =============================================================================

"""
Exercise 1: Create a ChemicalFormulation class
- Ingredients dictionary (name: percentage)
- Method to validate percentages sum to 100
- Method to calculate amounts for given batch size

Exercise 2: Create an Order class hierarchy
- Base Order class (order_id, customer, items)
- WholesaleOrder (with volume discount)
- RetailOrder (with tax calculation)

Exercise 3: Production Tracker
- ProductionRun class (start time, end time, quantity)
- ProductionLine class (contains multiple runs)
- Methods for efficiency calculation
"""

# Your code here:
# ...
