"""
Inventory Management Analysis
=============================
Tools for analyzing and optimizing inventory in production environments.
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime, timedelta

# =============================================================================
# 1. INVENTORY DATA STRUCTURE
# =============================================================================

print("=== Inventory Management System ===\n")


class InventoryItem:
    """Represents a single inventory item."""

    def __init__(self, sku, name, category, unit_cost, reorder_point,
                 reorder_quantity, lead_time_days):
        self.sku = sku
        self.name = name
        self.category = category
        self.unit_cost = unit_cost
        self.reorder_point = reorder_point
        self.reorder_quantity = reorder_quantity
        self.lead_time_days = lead_time_days
        self.current_stock = 0
        self.transactions = []

    def receive_stock(self, quantity, date=None):
        """Record stock receipt."""
        date = date or datetime.now()
        self.current_stock += quantity
        self.transactions.append({
            'date': date,
            'type': 'receipt',
            'quantity': quantity,
            'balance': self.current_stock
        })

    def issue_stock(self, quantity, date=None):
        """Record stock issue."""
        date = date or datetime.now()
        if quantity > self.current_stock:
            print(f"Warning: Insufficient stock for {self.name}")
            quantity = self.current_stock
        self.current_stock -= quantity
        self.transactions.append({
            'date': date,
            'type': 'issue',
            'quantity': -quantity,
            'balance': self.current_stock
        })

    def needs_reorder(self):
        """Check if reorder is needed."""
        return self.current_stock <= self.reorder_point

    def stock_value(self):
        """Calculate current stock value."""
        return self.current_stock * self.unit_cost


class InventoryManager:
    """Manages multiple inventory items."""

    def __init__(self):
        self.items = {}

    def add_item(self, item):
        """Add item to inventory."""
        self.items[item.sku] = item

    def get_item(self, sku):
        """Get item by SKU."""
        return self.items.get(sku)

    def total_value(self):
        """Calculate total inventory value."""
        return sum(item.stock_value() for item in self.items.values())

    def items_to_reorder(self):
        """Get list of items needing reorder."""
        return [item for item in self.items.values() if item.needs_reorder()]

    def generate_report(self):
        """Generate inventory status report."""
        data = []
        for item in self.items.values():
            data.append({
                'SKU': item.sku,
                'Name': item.name,
                'Category': item.category,
                'Stock': item.current_stock,
                'Reorder Point': item.reorder_point,
                'Value': item.stock_value(),
                'Status': 'REORDER' if item.needs_reorder() else 'OK'
            })
        return pd.DataFrame(data)


# =============================================================================
# 2. CREATE SAMPLE INVENTORY
# =============================================================================

print("Creating inventory...")

inv = InventoryManager()

# Add raw materials
materials = [
    ("RM-001", "Deionized Water", "Raw Material", 0.05, 5000, 10000, 2),
    ("RM-002", "SLES Surfactant", "Raw Material", 2.50, 500, 1000, 7),
    ("RM-003", "Sodium Hydroxide", "Raw Material", 0.80, 200, 500, 5),
    ("RM-004", "Citric Acid", "Raw Material", 3.00, 100, 300, 7),
    ("RM-005", "Fragrance Oil", "Raw Material", 15.00, 50, 100, 14),
    ("RM-006", "Colorant Blue", "Raw Material", 20.00, 20, 50, 10),
    ("RM-007", "Preservative", "Raw Material", 8.00, 30, 100, 7),
]

# Add packaging materials
packaging = [
    ("PK-001", "1L Bottles", "Packaging", 0.25, 2000, 5000, 14),
    ("PK-002", "5L Containers", "Packaging", 0.75, 500, 1000, 14),
    ("PK-003", "Labels", "Packaging", 0.05, 5000, 10000, 7),
    ("PK-004", "Caps", "Packaging", 0.10, 3000, 6000, 7),
    ("PK-005", "Cartons", "Packaging", 0.50, 500, 1000, 7),
]

for sku, name, cat, cost, rop, roq, lt in materials + packaging:
    item = InventoryItem(sku, name, cat, cost, rop, roq, lt)
    inv.add_item(item)

# Simulate stock levels
np.random.seed(42)
for item in inv.items.values():
    initial_stock = np.random.randint(
        int(item.reorder_point * 0.5),
        int(item.reorder_point * 3)
    )
    item.receive_stock(initial_stock)

print(f"Added {len(inv.items)} items to inventory")

# =============================================================================
# 3. INVENTORY REPORT
# =============================================================================

print("\n" + "=" * 70)
print("INVENTORY STATUS REPORT")
print("=" * 70)

report = inv.generate_report()
print(report.to_string(index=False))

print(f"\n{'Total Inventory Value:':<30} ${inv.total_value():,.2f}")

# Items needing reorder
reorder_items = inv.items_to_reorder()
if reorder_items:
    print(f"\n⚠ Items Needing Reorder: {len(reorder_items)}")
    for item in reorder_items:
        print(f"   - {item.name}: {item.current_stock} units (reorder at {item.reorder_point})")

# =============================================================================
# 4. ABC ANALYSIS
# =============================================================================

print("\n" + "=" * 70)
print("ABC ANALYSIS (by Value)")
print("=" * 70)

# Calculate annual usage value (simulated)
abc_data = []
for item in inv.items.values():
    annual_usage = np.random.randint(100, 5000)  # Simulated annual usage
    annual_value = annual_usage * item.unit_cost
    abc_data.append({
        'SKU': item.sku,
        'Name': item.name,
        'Annual Usage': annual_usage,
        'Unit Cost': item.unit_cost,
        'Annual Value': annual_value
    })

abc_df = pd.DataFrame(abc_data)
abc_df = abc_df.sort_values('Annual Value', ascending=False)
abc_df['Cumulative Value'] = abc_df['Annual Value'].cumsum()
abc_df['Cumulative %'] = abc_df['Cumulative Value'] / abc_df['Annual Value'].sum() * 100

# Assign ABC class
def assign_abc(pct):
    if pct <= 80:
        return 'A'
    elif pct <= 95:
        return 'B'
    else:
        return 'C'

abc_df['Class'] = abc_df['Cumulative %'].apply(assign_abc)

print("\nABC Classification:")
print(abc_df[['SKU', 'Name', 'Annual Value', 'Cumulative %', 'Class']].to_string(index=False))

# Summary
print("\nABC Summary:")
for cls in ['A', 'B', 'C']:
    class_items = abc_df[abc_df['Class'] == cls]
    count = len(class_items)
    value = class_items['Annual Value'].sum()
    pct = value / abc_df['Annual Value'].sum() * 100
    print(f"  Class {cls}: {count} items ({pct:.1f}% of value)")

# =============================================================================
# 5. EOQ CALCULATION (Economic Order Quantity)
# =============================================================================

print("\n" + "=" * 70)
print("ECONOMIC ORDER QUANTITY (EOQ)")
print("=" * 70)


def calculate_eoq(annual_demand, ordering_cost, holding_cost_rate, unit_cost):
    """
    Calculate Economic Order Quantity.

    EOQ = sqrt((2 * D * S) / H)
    where:
        D = Annual demand
        S = Ordering cost per order
        H = Holding cost per unit per year
    """
    holding_cost = unit_cost * holding_cost_rate
    eoq = np.sqrt((2 * annual_demand * ordering_cost) / holding_cost)
    return int(eoq)


# Parameters
ordering_cost = 50  # Cost per order ($)
holding_cost_rate = 0.25  # 25% of unit cost per year

print(f"\nAssumptions:")
print(f"  Ordering cost: ${ordering_cost} per order")
print(f"  Holding cost: {holding_cost_rate*100}% of unit cost per year")

print(f"\nEOQ Recommendations:")
print("-" * 60)

for _, row in abc_df.head(5).iterrows():
    item = inv.get_item(row['SKU'])
    eoq = calculate_eoq(
        row['Annual Usage'],
        ordering_cost,
        holding_cost_rate,
        item.unit_cost
    )
    orders_per_year = row['Annual Usage'] / eoq
    print(f"  {item.name}:")
    print(f"    Current ROQ: {item.reorder_quantity}")
    print(f"    Optimal EOQ: {eoq}")
    print(f"    Orders/year: {orders_per_year:.1f}")

# =============================================================================
# 6. INVENTORY TURNOVER
# =============================================================================

print("\n" + "=" * 70)
print("INVENTORY TURNOVER ANALYSIS")
print("=" * 70)


def calculate_turnover(annual_usage_value, average_inventory_value):
    """Calculate inventory turnover ratio."""
    if average_inventory_value == 0:
        return 0
    return annual_usage_value / average_inventory_value


# Calculate turnover for each category
categories = report.groupby('Category').agg({
    'Value': 'sum'
}).reset_index()

print("\nTurnover by Category:")
for _, row in categories.iterrows():
    cat = row['Category']
    cat_items = abc_df[abc_df['SKU'].isin(
        [i.sku for i in inv.items.values() if i.category == cat]
    )]
    annual_value = cat_items['Annual Value'].sum()
    avg_inv = row['Value']
    turnover = calculate_turnover(annual_value, avg_inv)
    days_of_supply = 365 / turnover if turnover > 0 else 0

    print(f"  {cat}:")
    print(f"    Turnover Ratio: {turnover:.1f}x")
    print(f"    Days of Supply: {days_of_supply:.0f} days")

# =============================================================================
# 7. STOCK MOVEMENT SIMULATION
# =============================================================================

print("\n" + "=" * 70)
print("STOCK MOVEMENT SIMULATION (30 days)")
print("=" * 70)

# Simulate 30 days of activity for one item
item = inv.get_item("RM-002")  # SLES Surfactant
item.current_stock = 800  # Reset

np.random.seed(42)
simulation = []

for day in range(30):
    date = datetime.now() + timedelta(days=day)

    # Random daily consumption
    daily_usage = np.random.randint(20, 50)
    item.issue_stock(daily_usage, date)

    # Check for reorder and receive if needed
    if item.needs_reorder() and day % 7 == 0:  # Weekly delivery
        item.receive_stock(item.reorder_quantity, date)

    simulation.append({
        'Day': day + 1,
        'Date': date.strftime('%Y-%m-%d'),
        'Usage': daily_usage,
        'Stock': item.current_stock,
        'Reorder': 'Yes' if item.needs_reorder() else 'No'
    })

sim_df = pd.DataFrame(simulation)
print(f"\nItem: {item.name}")
print(f"Reorder Point: {item.reorder_point}")
print(sim_df.to_string(index=False))

# =============================================================================
# 8. VISUALIZATION
# =============================================================================

print("\n" + "=" * 70)
print("GENERATING VISUALIZATIONS...")
print("=" * 70)

fig, axes = plt.subplots(2, 2, figsize=(14, 10))

# 1. Stock levels by category
ax1 = axes[0, 0]
cat_values = report.groupby('Category')['Value'].sum()
ax1.pie(cat_values, labels=cat_values.index, autopct='%1.1f%%',
        colors=['steelblue', 'coral'])
ax1.set_title('Inventory Value by Category', fontweight='bold')

# 2. ABC Analysis
ax2 = axes[0, 1]
abc_counts = abc_df['Class'].value_counts().sort_index()
colors = ['red', 'orange', 'green']
ax2.bar(abc_counts.index, abc_counts.values, color=colors, alpha=0.7)
ax2.set_title('ABC Classification', fontweight='bold')
ax2.set_xlabel('Class')
ax2.set_ylabel('Number of Items')

# 3. Stock simulation
ax3 = axes[1, 0]
ax3.plot(sim_df['Day'], sim_df['Stock'], 'b-', linewidth=2)
ax3.axhline(y=item.reorder_point, color='red', linestyle='--', label='Reorder Point')
ax3.fill_between(sim_df['Day'], 0, sim_df['Stock'], alpha=0.3)
ax3.set_title(f'Stock Level: {item.name}', fontweight='bold')
ax3.set_xlabel('Day')
ax3.set_ylabel('Stock Level')
ax3.legend()

# 4. Reorder status
ax4 = axes[1, 1]
status_counts = report['Status'].value_counts()
colors = ['green' if s == 'OK' else 'red' for s in status_counts.index]
ax4.bar(status_counts.index, status_counts.values, color=colors, alpha=0.7)
ax4.set_title('Inventory Status', fontweight='bold')
ax4.set_ylabel('Number of Items')

plt.suptitle('Inventory Management Dashboard', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig('/Users/jdiestra/Development/Projects/Antony/python-projects/05_industry_applications/production_industry/inventory_management/inventory_dashboard.png', dpi=100)
plt.close()

print("✓ Dashboard saved to inventory_dashboard.png")

print("\n" + "=" * 70)
print("✓ Inventory Management Analysis Complete!")
print("=" * 70)
