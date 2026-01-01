"""
Cost Analysis for Cleaning Products
====================================
Financial analysis tools for cleaning product manufacturing.
"""

import numpy as np
import pandas as pd

# =============================================================================
# 1. RAW MATERIAL COSTS
# =============================================================================

print("=== Cleaning Products Cost Analysis ===\n")
print("=" * 60)
print("RAW MATERIAL COST TRACKING")
print("=" * 60)

# Raw material price database
raw_materials = pd.DataFrame({
    'Material': ['Water', 'Surfactant SLES', 'Sodium Hydroxide', 'Citric Acid',
                 'Fragrance', 'Preservative', 'Colorant', 'Isopropyl Alcohol'],
    'Unit': ['kg', 'kg', 'kg', 'kg', 'kg', 'kg', 'kg', 'kg'],
    'Price_per_kg': [0.002, 2.50, 0.80, 1.50, 15.00, 8.00, 25.00, 1.20],
    'Min_Order': [1000, 500, 200, 100, 25, 10, 5, 200],
    'Lead_Time_Days': [1, 14, 7, 7, 21, 14, 7, 7]
})

print("\nRaw Material Price List:")
print(raw_materials.to_string(index=False))


def calculate_material_cost(formulation, batch_size):
    """
    Calculate raw material cost for a batch.

    Args:
        formulation: dict of {material: percentage}
        batch_size: total batch size in kg
    """
    costs = {}
    for material, percentage in formulation.items():
        quantity = batch_size * (percentage / 100)
        price = raw_materials[raw_materials['Material'] == material]['Price_per_kg'].values
        if len(price) > 0:
            costs[material] = {
                'quantity': quantity,
                'unit_price': price[0],
                'cost': quantity * price[0]
            }
    return costs


# Example: Cost for Floor Cleaner batch
print("\n" + "-" * 60)
print("Example: Floor Cleaner Batch Cost")
print("-" * 60)

floor_cleaner = {
    'Water': 85.0,
    'Surfactant SLES': 8.0,
    'Sodium Hydroxide': 2.0,
    'Citric Acid': 2.0,
    'Fragrance': 1.0,
    'Preservative': 0.5,
    'Colorant': 0.1
}

batch_size = 1000  # kg

costs = calculate_material_cost(floor_cleaner, batch_size)

print(f"\nBatch Size: {batch_size} kg")
print(f"\n{'Material':<20} {'Qty (kg)':>10} {'Price/kg':>10} {'Cost ($)':>12}")
print("-" * 55)

total_cost = 0
for material, data in costs.items():
    print(f"{material:<20} {data['quantity']:>10.1f} {data['unit_price']:>10.2f} {data['cost']:>12.2f}")
    total_cost += data['cost']

print("-" * 55)
print(f"{'TOTAL':<20} {batch_size:>10.1f} {'':<10} {total_cost:>12.2f}")
print(f"\nCost per kg: ${total_cost/batch_size:.4f}")

# =============================================================================
# 2. PRODUCT COSTING
# =============================================================================

print("\n" + "=" * 60)
print("FULL PRODUCT COSTING")
print("=" * 60)


def full_product_cost(material_cost, batch_size,
                      labor_hours, labor_rate,
                      packaging_cost_per_unit, units_per_batch,
                      overhead_rate=0.15):
    """
    Calculate full product cost including all components.
    """
    # Direct costs
    direct_material = material_cost
    direct_labor = labor_hours * labor_rate
    packaging = packaging_cost_per_unit * units_per_batch

    # Subtotal direct costs
    direct_costs = direct_material + direct_labor + packaging

    # Overhead (% of direct costs)
    overhead = direct_costs * overhead_rate

    # Total cost
    total = direct_costs + overhead

    return {
        'material': direct_material,
        'labor': direct_labor,
        'packaging': packaging,
        'overhead': overhead,
        'total': total,
        'cost_per_unit': total / units_per_batch,
        'cost_per_kg': total / batch_size
    }


# Example calculation
labor_hours = 4
labor_rate = 25  # $/hour
packaging_cost = 0.50  # per unit
units_per_batch = 1000  # 1kg units

product_cost = full_product_cost(
    total_cost, batch_size,
    labor_hours, labor_rate,
    packaging_cost, units_per_batch
)

print("\nFull Product Cost Breakdown:")
print("-" * 40)
print(f"  Raw Materials:     ${product_cost['material']:>10.2f}")
print(f"  Direct Labor:      ${product_cost['labor']:>10.2f}")
print(f"  Packaging:         ${product_cost['packaging']:>10.2f}")
print(f"  Overhead (15%):    ${product_cost['overhead']:>10.2f}")
print("-" * 40)
print(f"  TOTAL COST:        ${product_cost['total']:>10.2f}")
print(f"\n  Cost per unit:     ${product_cost['cost_per_unit']:.4f}")
print(f"  Cost per kg:       ${product_cost['cost_per_kg']:.4f}")

# =============================================================================
# 3. PRICING STRATEGY
# =============================================================================

print("\n" + "=" * 60)
print("PRICING STRATEGY")
print("=" * 60)


def calculate_pricing(cost_per_unit, target_margins):
    """Calculate selling prices for different margin targets."""
    prices = {}
    for margin in target_margins:
        # Price = Cost / (1 - margin)
        price = cost_per_unit / (1 - margin)
        gross_profit = price - cost_per_unit
        prices[margin] = {
            'price': price,
            'gross_profit': gross_profit,
            'margin_pct': margin * 100
        }
    return prices


# Calculate prices for different margins
target_margins = [0.20, 0.30, 0.40, 0.50]
prices = calculate_pricing(product_cost['cost_per_unit'], target_margins)

print(f"\nBase Cost per Unit: ${product_cost['cost_per_unit']:.4f}")
print(f"\n{'Target Margin':>15} {'Sell Price':>12} {'Gross Profit':>15}")
print("-" * 45)

for margin, data in prices.items():
    print(f"{data['margin_pct']:>14.0f}% ${data['price']:>11.4f} ${data['gross_profit']:>14.4f}")

# =============================================================================
# 4. BREAK-EVEN ANALYSIS
# =============================================================================

print("\n" + "=" * 60)
print("BREAK-EVEN ANALYSIS")
print("=" * 60)


def break_even_analysis(fixed_costs, variable_cost_per_unit, selling_price):
    """Calculate break-even point."""
    contribution_margin = selling_price - variable_cost_per_unit
    break_even_units = fixed_costs / contribution_margin
    break_even_revenue = break_even_units * selling_price

    return {
        'contribution_margin': contribution_margin,
        'break_even_units': break_even_units,
        'break_even_revenue': break_even_revenue
    }


# Example: Monthly break-even
fixed_costs_monthly = 15000  # Rent, salaries, utilities, etc.
variable_cost = product_cost['cost_per_unit']
selling_price = 2.00  # Selected price

be = break_even_analysis(fixed_costs_monthly, variable_cost, selling_price)

print(f"\nFixed Costs (Monthly): ${fixed_costs_monthly:,.2f}")
print(f"Variable Cost/Unit: ${variable_cost:.4f}")
print(f"Selling Price: ${selling_price:.2f}")
print(f"\nContribution Margin: ${be['contribution_margin']:.4f}")
print(f"Break-Even Point: {be['break_even_units']:,.0f} units")
print(f"Break-Even Revenue: ${be['break_even_revenue']:,.2f}")

# =============================================================================
# 5. COST COMPARISON
# =============================================================================

print("\n" + "=" * 60)
print("PRODUCT COST COMPARISON")
print("=" * 60)

# Compare different products
products = pd.DataFrame({
    'Product': ['Floor Cleaner', 'Glass Cleaner', 'Degreaser', 'Sanitizer', 'All-Purpose'],
    'Material_Cost': [0.45, 0.35, 0.65, 0.55, 0.40],
    'Labor_Cost': [0.10, 0.10, 0.12, 0.15, 0.10],
    'Packaging_Cost': [0.50, 0.45, 0.55, 0.50, 0.50],
    'Overhead': [0.16, 0.14, 0.20, 0.18, 0.15],
    'Selling_Price': [2.00, 1.80, 2.50, 2.20, 1.90]
})

products['Total_Cost'] = products['Material_Cost'] + products['Labor_Cost'] + \
                         products['Packaging_Cost'] + products['Overhead']
products['Gross_Profit'] = products['Selling_Price'] - products['Total_Cost']
products['Margin_%'] = (products['Gross_Profit'] / products['Selling_Price']) * 100

print("\nProduct Profitability Analysis:")
print(products.to_string(index=False))

# Most profitable product
best_margin = products.loc[products['Margin_%'].idxmax()]
print(f"\nMost Profitable: {best_margin['Product']} ({best_margin['Margin_%']:.1f}% margin)")

# =============================================================================
# 6. COST REDUCTION OPPORTUNITIES
# =============================================================================

print("\n" + "=" * 60)
print("COST REDUCTION ANALYSIS")
print("=" * 60)

# Scenario: Bulk purchasing discount
print("\nScenario: Bulk Purchasing Discounts")
print("-" * 50)

current_surfactant_price = 2.50
bulk_discount = 0.15  # 15% discount for larger orders
surfactant_usage = 8.0  # % of formulation
batch_size = 1000  # kg

current_cost = batch_size * (surfactant_usage/100) * current_surfactant_price
new_cost = batch_size * (surfactant_usage/100) * current_surfactant_price * (1 - bulk_discount)
savings = current_cost - new_cost

print(f"Current surfactant cost per batch: ${current_cost:.2f}")
print(f"With 15% bulk discount: ${new_cost:.2f}")
print(f"Savings per batch: ${savings:.2f}")

annual_batches = 500
annual_savings = savings * annual_batches
print(f"\nAnnual savings ({annual_batches} batches): ${annual_savings:,.2f}")

# =============================================================================
# 7. COST TRACKING DASHBOARD
# =============================================================================

print("\n" + "=" * 60)
print("MONTHLY COST TRACKING")
print("=" * 60)

# Simulated monthly data
np.random.seed(42)
months = pd.date_range('2024-01-01', periods=6, freq='ME')
monthly_data = pd.DataFrame({
    'Month': months.strftime('%b %Y'),
    'Production_Volume': np.random.randint(8000, 12000, 6),
    'Material_Cost': np.random.uniform(4000, 6000, 6),
    'Labor_Cost': np.random.uniform(1500, 2000, 6),
    'Packaging_Cost': np.random.uniform(4000, 5500, 6),
    'Overhead': np.random.uniform(2000, 2500, 6)
})

monthly_data['Total_Cost'] = monthly_data['Material_Cost'] + monthly_data['Labor_Cost'] + \
                              monthly_data['Packaging_Cost'] + monthly_data['Overhead']
monthly_data['Cost_per_Unit'] = monthly_data['Total_Cost'] / monthly_data['Production_Volume']

print("\nMonthly Production Costs:")
print(monthly_data.round(2).to_string(index=False))

# Trend analysis
avg_cost = monthly_data['Cost_per_Unit'].mean()
std_cost = monthly_data['Cost_per_Unit'].std()
trend = monthly_data['Cost_per_Unit'].iloc[-1] - monthly_data['Cost_per_Unit'].iloc[0]

print(f"\nCost Analysis:")
print(f"  Average cost/unit: ${avg_cost:.4f}")
print(f"  Std deviation: ${std_cost:.4f}")
print(f"  Trend (6 months): ${trend:+.4f}")

if trend > 0:
    print("  Status: Costs increasing - investigate!")
else:
    print("  Status: Costs stable or decreasing")

# =============================================================================
# 8. COST SUMMARY REPORT
# =============================================================================

print("\n" + "=" * 60)
print("COST SUMMARY REPORT")
print("=" * 60)

summary = f"""
+----------------------------------------------------------+
|              CLEANING PRODUCTS COST SUMMARY              |
+----------------------------------------------------------+
|                                                          |
|  Product: Floor Cleaner (1L units)                       |
|  Batch Size: {batch_size:,} kg                                  |
|  Units per Batch: {units_per_batch:,}                             |
|                                                          |
|  COST BREAKDOWN                                          |
|  ----------------                                        |
|  Raw Materials:         ${product_cost['material']:>8.2f}  ({product_cost['material']/product_cost['total']*100:>4.1f}%)        |
|  Direct Labor:          ${product_cost['labor']:>8.2f}  ({product_cost['labor']/product_cost['total']*100:>4.1f}%)        |
|  Packaging:             ${product_cost['packaging']:>8.2f}  ({product_cost['packaging']/product_cost['total']*100:>4.1f}%)        |
|  Manufacturing OH:      ${product_cost['overhead']:>8.2f}  ({product_cost['overhead']/product_cost['total']*100:>4.1f}%)        |
|  ----------------                                        |
|  TOTAL COST:            ${product_cost['total']:>8.2f}                  |
|                                                          |
|  Cost per Unit:         ${product_cost['cost_per_unit']:.4f}                      |
|  Selling Price:         $2.00                            |
|  Gross Margin:          {(2.00-product_cost['cost_per_unit'])/2.00*100:.1f}%                           |
|                                                          |
|  Break-Even:            {be['break_even_units']:,.0f} units/month            |
|                                                          |
+----------------------------------------------------------+
"""
print(summary)

print("=" * 60)
print("Cost Analysis Complete!")
print("=" * 60)
