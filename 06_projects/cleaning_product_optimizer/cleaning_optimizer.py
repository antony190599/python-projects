"""
Cleaning Product Optimizer
==========================
A comprehensive tool for optimizing cleaning product formulations,
production, and cost efficiency.
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

# =============================================================================
# CLEANING PRODUCT OPTIMIZER SYSTEM
# =============================================================================

print("=" * 70)
print("     CLEANING PRODUCT OPTIMIZER SYSTEM")
print("=" * 70)
print(f"\n  Date: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
print("  Version: 1.0.0")
print("=" * 70)


# =============================================================================
# 1. INGREDIENT DATABASE
# =============================================================================

class IngredientDatabase:
    """Database of cleaning product ingredients with properties and costs."""

    def __init__(self):
        self.ingredients = pd.DataFrame({
            'Name': [
                'Water', 'SLES (Surfactant)', 'Sodium Hydroxide', 'Citric Acid',
                'Isopropyl Alcohol', 'Glycerin', 'Fragrance', 'Preservative',
                'Colorant', 'EDTA', 'Sodium Chloride', 'Propylene Glycol'
            ],
            'Category': [
                'Solvent', 'Surfactant', 'Alkali', 'Acid',
                'Solvent', 'Humectant', 'Fragrance', 'Preservative',
                'Colorant', 'Chelator', 'Thickener', 'Solvent'
            ],
            'Cost_per_kg': [
                0.002, 2.50, 0.80, 1.50,
                1.20, 3.00, 15.00, 8.00,
                25.00, 4.50, 0.15, 2.20
            ],
            'Min_Percent': [
                50, 0, 0, 0,
                0, 0, 0, 0,
                0, 0, 0, 0
            ],
            'Max_Percent': [
                99, 15, 10, 5,
                30, 5, 3, 1,
                0.5, 2, 5, 10
            ],
            'pH_Effect': [
                0, 0, 2.0, -1.5,
                0, 0, 0, -0.2,
                0, 0.1, 0, 0
            ],
            'Cleaning_Power': [
                0, 8, 6, 3,
                5, 1, 0, 0,
                0, 2, 0, 2
            ]
        })

    def get_ingredient(self, name):
        """Get ingredient properties by name."""
        return self.ingredients[self.ingredients['Name'] == name].iloc[0]

    def display(self):
        """Display all ingredients."""
        print("\n" + "=" * 60)
        print("INGREDIENT DATABASE")
        print("=" * 60)
        print(self.ingredients.to_string(index=False))


# =============================================================================
# 2. FORMULATION OPTIMIZER
# =============================================================================

class FormulationOptimizer:
    """Optimize cleaning product formulations."""

    def __init__(self, ingredient_db):
        self.db = ingredient_db

    def create_base_formula(self, product_type):
        """Create base formula for product type."""
        base_formulas = {
            'all_purpose': {
                'Water': 85,
                'SLES (Surfactant)': 8,
                'Isopropyl Alcohol': 3,
                'Sodium Hydroxide': 1,
                'Fragrance': 1,
                'Preservative': 0.3,
                'Colorant': 0.1,
                'EDTA': 0.5
            },
            'glass_cleaner': {
                'Water': 70,
                'Isopropyl Alcohol': 25,
                'SLES (Surfactant)': 2,
                'Fragrance': 0.5,
                'Colorant': 0.1,
                'Preservative': 0.2
            },
            'degreaser': {
                'Water': 75,
                'SLES (Surfactant)': 12,
                'Sodium Hydroxide': 5,
                'Isopropyl Alcohol': 5,
                'EDTA': 1,
                'Fragrance': 0.5,
                'Preservative': 0.3
            },
            'sanitizer': {
                'Water': 60,
                'Isopropyl Alcohol': 30,
                'SLES (Surfactant)': 5,
                'Glycerin': 2,
                'Fragrance': 1,
                'Preservative': 0.5
            }
        }
        return base_formulas.get(product_type, {})

    def calculate_formula_cost(self, formula, batch_size=1000):
        """Calculate cost of a formula."""
        total_cost = 0
        cost_breakdown = {}

        for ingredient, percentage in formula.items():
            quantity = batch_size * (percentage / 100)
            try:
                unit_cost = self.db.get_ingredient(ingredient)['Cost_per_kg']
                cost = quantity * unit_cost
                cost_breakdown[ingredient] = {
                    'quantity': quantity,
                    'unit_cost': unit_cost,
                    'total_cost': cost
                }
                total_cost += cost
            except (IndexError, KeyError):
                pass

        return {
            'total_cost': total_cost,
            'cost_per_kg': total_cost / batch_size,
            'breakdown': cost_breakdown
        }

    def estimate_cleaning_power(self, formula):
        """Estimate cleaning power score (0-100)."""
        power = 0
        for ingredient, percentage in formula.items():
            try:
                cleaning_power = self.db.get_ingredient(ingredient)['Cleaning_Power']
                power += cleaning_power * (percentage / 10)
            except (IndexError, KeyError):
                pass
        return min(100, power)

    def estimate_ph(self, formula):
        """Estimate pH of formula."""
        ph = 7.0  # Start at neutral
        for ingredient, percentage in formula.items():
            try:
                ph_effect = self.db.get_ingredient(ingredient)['pH_Effect']
                ph += ph_effect * (percentage / 10)
            except (IndexError, KeyError):
                pass
        return max(0, min(14, ph))

    def optimize_for_cost(self, base_formula, target_cost_reduction=0.10):
        """Optimize formula to reduce cost while maintaining efficacy."""
        optimized = base_formula.copy()
        original_cost = self.calculate_formula_cost(base_formula)['cost_per_kg']
        original_power = self.estimate_cleaning_power(base_formula)

        # Strategy: Reduce expensive ingredients slightly, increase water
        expensive = ['Fragrance', 'SLES (Surfactant)', 'Isopropyl Alcohol']

        water_increase = 0
        for ingredient in expensive:
            if ingredient in optimized:
                reduction = optimized[ingredient] * 0.15
                optimized[ingredient] -= reduction
                water_increase += reduction

        if 'Water' in optimized:
            optimized['Water'] += water_increase

        new_cost = self.calculate_formula_cost(optimized)['cost_per_kg']
        new_power = self.estimate_cleaning_power(optimized)

        return {
            'original_formula': base_formula,
            'optimized_formula': optimized,
            'original_cost': original_cost,
            'new_cost': new_cost,
            'cost_savings': (original_cost - new_cost) / original_cost * 100,
            'original_power': original_power,
            'new_power': new_power,
            'power_reduction': (original_power - new_power) / original_power * 100
        }


# =============================================================================
# 3. PRODUCTION OPTIMIZER
# =============================================================================

class ProductionOptimizer:
    """Optimize production scheduling and batch sizing."""

    def __init__(self):
        self.products = {}
        self.production_capacity = 10000  # kg per day

    def add_product(self, name, demand, setup_time, production_rate):
        """Add product to production schedule."""
        self.products[name] = {
            'demand': demand,  # units per week
            'setup_time': setup_time,  # hours
            'production_rate': production_rate,  # kg per hour
            'unit_weight': 1  # kg per unit (default)
        }

    def calculate_eoq(self, annual_demand, setup_cost, holding_cost_rate, unit_cost):
        """Calculate Economic Order Quantity."""
        holding_cost = unit_cost * holding_cost_rate
        eoq = np.sqrt((2 * annual_demand * setup_cost) / holding_cost)
        return eoq

    def optimize_batch_sizes(self, setup_cost=500, holding_rate=0.20):
        """Optimize batch sizes for all products."""
        optimized = {}

        for name, data in self.products.items():
            annual_demand = data['demand'] * 52
            # Assume unit cost based on production time
            unit_cost = 2.0  # Default

            eoq = self.calculate_eoq(annual_demand, setup_cost, holding_rate, unit_cost)
            batches_per_year = annual_demand / eoq
            time_between_batches = 365 / batches_per_year

            optimized[name] = {
                'eoq': eoq,
                'batches_per_year': batches_per_year,
                'days_between_batches': time_between_batches,
                'annual_demand': annual_demand
            }

        return optimized

    def create_schedule(self, planning_days=5):
        """Create production schedule for given days."""
        schedule = []
        daily_capacity = self.production_capacity

        for day in range(1, planning_days + 1):
            remaining_capacity = daily_capacity
            day_schedule = []

            for product, data in self.products.items():
                if remaining_capacity > 0:
                    # Allocate based on demand priority
                    weekly_need = data['demand'] * data['unit_weight']
                    daily_need = weekly_need / 5

                    production = min(daily_need, remaining_capacity)
                    remaining_capacity -= production

                    day_schedule.append({
                        'product': product,
                        'quantity': production,
                        'hours': production / data['production_rate']
                    })

            schedule.append({
                'day': day,
                'schedule': day_schedule,
                'utilization': (daily_capacity - remaining_capacity) / daily_capacity * 100
            })

        return schedule


# =============================================================================
# 4. COST OPTIMIZER
# =============================================================================

class CostOptimizer:
    """Optimize costs across production and formulation."""

    def __init__(self, formulation_optimizer, production_optimizer):
        self.form_opt = formulation_optimizer
        self.prod_opt = production_optimizer

    def total_cost_analysis(self, product_type, annual_volume):
        """Comprehensive cost analysis."""
        formula = self.form_opt.create_base_formula(product_type)
        formula_cost = self.form_opt.calculate_formula_cost(formula)

        # Production costs
        labor_cost_per_kg = 0.10
        overhead_per_kg = 0.15
        packaging_per_unit = 0.50

        total_material = formula_cost['cost_per_kg'] * annual_volume
        total_labor = labor_cost_per_kg * annual_volume
        total_overhead = overhead_per_kg * annual_volume
        total_packaging = packaging_per_unit * annual_volume

        total_cost = total_material + total_labor + total_overhead + total_packaging

        return {
            'material_cost': total_material,
            'labor_cost': total_labor,
            'overhead_cost': total_overhead,
            'packaging_cost': total_packaging,
            'total_cost': total_cost,
            'cost_per_unit': total_cost / annual_volume,
            'breakdown_pct': {
                'materials': total_material / total_cost * 100,
                'labor': total_labor / total_cost * 100,
                'overhead': total_overhead / total_cost * 100,
                'packaging': total_packaging / total_cost * 100
            }
        }

    def identify_savings_opportunities(self, cost_analysis):
        """Identify cost reduction opportunities."""
        opportunities = []

        breakdown = cost_analysis['breakdown_pct']

        if breakdown['materials'] > 40:
            opportunities.append({
                'area': 'Materials',
                'current_pct': breakdown['materials'],
                'suggestion': 'Consider bulk purchasing or alternative suppliers',
                'potential_savings': '5-15%'
            })

        if breakdown['labor'] > 15:
            opportunities.append({
                'area': 'Labor',
                'current_pct': breakdown['labor'],
                'suggestion': 'Evaluate automation opportunities',
                'potential_savings': '10-20%'
            })

        if breakdown['packaging'] > 30:
            opportunities.append({
                'area': 'Packaging',
                'current_pct': breakdown['packaging'],
                'suggestion': 'Consider packaging redesign or larger sizes',
                'potential_savings': '5-10%'
            })

        return opportunities


# =============================================================================
# 5. MAIN OPTIMIZER SYSTEM
# =============================================================================

class CleaningProductOptimizer:
    """Main optimizer system integrating all components."""

    def __init__(self):
        self.ingredient_db = IngredientDatabase()
        self.form_optimizer = FormulationOptimizer(self.ingredient_db)
        self.prod_optimizer = ProductionOptimizer()
        self.cost_optimizer = CostOptimizer(self.form_optimizer, self.prod_optimizer)

        # Setup default products
        self.prod_optimizer.add_product('All-Purpose Cleaner', 5000, 0.5, 500)
        self.prod_optimizer.add_product('Glass Cleaner', 3000, 0.5, 600)
        self.prod_optimizer.add_product('Degreaser', 2000, 1.0, 400)
        self.prod_optimizer.add_product('Sanitizer', 4000, 0.5, 550)

    def run_full_analysis(self, product_type='all_purpose'):
        """Run complete optimization analysis."""
        print("\n" + "=" * 70)
        print(f"  FULL OPTIMIZATION ANALYSIS: {product_type.upper()}")
        print("=" * 70)

        # 1. Display ingredient database
        self.ingredient_db.display()

        # 2. Formulation analysis
        print("\n" + "=" * 60)
        print("FORMULATION ANALYSIS")
        print("=" * 60)

        base_formula = self.form_optimizer.create_base_formula(product_type)
        print(f"\nBase Formula ({product_type}):")
        print("-" * 40)
        for ingredient, pct in base_formula.items():
            print(f"  {ingredient}: {pct}%")

        # Formula properties
        cost_info = self.form_optimizer.calculate_formula_cost(base_formula)
        power = self.form_optimizer.estimate_cleaning_power(base_formula)
        ph = self.form_optimizer.estimate_ph(base_formula)

        print(f"\nFormula Properties:")
        print(f"  Cost per kg: ${cost_info['cost_per_kg']:.4f}")
        print(f"  Cleaning Power Score: {power:.1f}/100")
        print(f"  Estimated pH: {ph:.1f}")

        # 3. Cost optimization
        print("\n" + "=" * 60)
        print("COST OPTIMIZATION")
        print("=" * 60)

        optimization = self.form_optimizer.optimize_for_cost(base_formula)

        print("\nOptimized Formula:")
        print("-" * 40)
        for ingredient, pct in optimization['optimized_formula'].items():
            original = base_formula.get(ingredient, 0)
            change = pct - original
            if abs(change) > 0.01:
                print(f"  {ingredient}: {pct:.1f}% ({change:+.1f}%)")
            else:
                print(f"  {ingredient}: {pct:.1f}%")

        print(f"\nOptimization Results:")
        print(f"  Original cost: ${optimization['original_cost']:.4f}/kg")
        print(f"  Optimized cost: ${optimization['new_cost']:.4f}/kg")
        print(f"  Cost savings: {optimization['cost_savings']:.1f}%")
        print(f"  Cleaning power change: -{optimization['power_reduction']:.1f}%")

        # 4. Production optimization
        print("\n" + "=" * 60)
        print("PRODUCTION OPTIMIZATION")
        print("=" * 60)

        batch_sizes = self.prod_optimizer.optimize_batch_sizes()
        print("\nOptimal Batch Sizes:")
        print("-" * 60)
        print(f"{'Product':<25} {'EOQ (kg)':>12} {'Batches/Year':>14} {'Days Between':>12}")
        print("-" * 60)
        for product, data in batch_sizes.items():
            print(f"{product:<25} {data['eoq']:>12,.0f} {data['batches_per_year']:>14.1f} {data['days_between_batches']:>12.1f}")

        # 5. Production schedule
        schedule = self.prod_optimizer.create_schedule(5)
        print("\n5-Day Production Schedule:")
        print("-" * 50)
        for day_data in schedule:
            print(f"\nDay {day_data['day']} (Utilization: {day_data['utilization']:.1f}%):")
            for item in day_data['schedule']:
                print(f"  - {item['product']}: {item['quantity']:.0f} kg ({item['hours']:.1f} hours)")

        # 6. Total cost analysis
        print("\n" + "=" * 60)
        print("ANNUAL COST ANALYSIS")
        print("=" * 60)

        annual_volume = 500000  # kg
        cost_analysis = self.cost_optimizer.total_cost_analysis(product_type, annual_volume)

        print(f"\nAnnual Production: {annual_volume:,} kg")
        print("\nCost Breakdown:")
        print("-" * 40)
        print(f"  Materials:    ${cost_analysis['material_cost']:>12,.2f} ({cost_analysis['breakdown_pct']['materials']:.1f}%)")
        print(f"  Labor:        ${cost_analysis['labor_cost']:>12,.2f} ({cost_analysis['breakdown_pct']['labor']:.1f}%)")
        print(f"  Overhead:     ${cost_analysis['overhead_cost']:>12,.2f} ({cost_analysis['breakdown_pct']['overhead']:.1f}%)")
        print(f"  Packaging:    ${cost_analysis['packaging_cost']:>12,.2f} ({cost_analysis['breakdown_pct']['packaging']:.1f}%)")
        print("-" * 40)
        print(f"  TOTAL:        ${cost_analysis['total_cost']:>12,.2f}")
        print(f"\n  Cost per unit: ${cost_analysis['cost_per_unit']:.4f}")

        # 7. Savings opportunities
        print("\n" + "=" * 60)
        print("COST REDUCTION OPPORTUNITIES")
        print("=" * 60)

        opportunities = self.cost_optimizer.identify_savings_opportunities(cost_analysis)
        for opp in opportunities:
            print(f"\n  [{opp['area']}]")
            print(f"    Current: {opp['current_pct']:.1f}% of total cost")
            print(f"    Suggestion: {opp['suggestion']}")
            print(f"    Potential Savings: {opp['potential_savings']}")

        return {
            'formula': base_formula,
            'optimization': optimization,
            'batch_sizes': batch_sizes,
            'cost_analysis': cost_analysis,
            'opportunities': opportunities
        }


# =============================================================================
# 6. RUN THE OPTIMIZER
# =============================================================================

if __name__ == "__main__":
    # Initialize the optimizer system
    optimizer = CleaningProductOptimizer()

    # Run analysis for all-purpose cleaner
    results = optimizer.run_full_analysis('all_purpose')

    # Generate dashboard visualization
    print("\n" + "=" * 60)
    print("GENERATING OPTIMIZATION DASHBOARD...")
    print("=" * 60)

    fig, axes = plt.subplots(2, 2, figsize=(14, 10))

    # 1. Cost breakdown pie chart
    ax1 = axes[0, 0]
    cost_data = results['cost_analysis']['breakdown_pct']
    labels = list(cost_data.keys())
    sizes = list(cost_data.values())
    colors = ['#ff9999', '#66b3ff', '#99ff99', '#ffcc99']
    ax1.pie(sizes, labels=labels, colors=colors, autopct='%1.1f%%', startangle=90)
    ax1.set_title('Cost Breakdown by Category', fontweight='bold')

    # 2. Formula comparison
    ax2 = axes[0, 1]
    orig = results['optimization']['original_formula']
    opt = results['optimization']['optimized_formula']
    ingredients = list(orig.keys())[:6]  # Top 6 ingredients
    orig_vals = [orig.get(i, 0) for i in ingredients]
    opt_vals = [opt.get(i, 0) for i in ingredients]

    x = np.arange(len(ingredients))
    width = 0.35
    ax2.bar(x - width/2, orig_vals, width, label='Original', color='steelblue', alpha=0.7)
    ax2.bar(x + width/2, opt_vals, width, label='Optimized', color='coral', alpha=0.7)
    ax2.set_ylabel('Percentage')
    ax2.set_title('Formula Optimization Comparison', fontweight='bold')
    ax2.set_xticks(x)
    ax2.set_xticklabels([i[:10] for i in ingredients], rotation=45, ha='right')
    ax2.legend()

    # 3. Batch size optimization
    ax3 = axes[1, 0]
    batch_data = results['batch_sizes']
    products = list(batch_data.keys())
    eoq_values = [batch_data[p]['eoq'] for p in products]
    ax3.barh(products, eoq_values, color='teal', alpha=0.7)
    ax3.set_xlabel('Economic Order Quantity (kg)')
    ax3.set_title('Optimal Batch Sizes', fontweight='bold')

    # 4. Savings summary
    ax4 = axes[1, 1]
    savings_categories = ['Formula\nOptimization', 'Bulk\nPurchasing', 'Process\nImprovement']
    potential_savings = [
        results['optimization']['cost_savings'],
        8.5,  # Estimated
        5.0   # Estimated
    ]
    colors = ['green' if s > 5 else 'orange' for s in potential_savings]
    ax4.bar(savings_categories, potential_savings, color=colors, alpha=0.7)
    ax4.set_ylabel('Potential Savings (%)')
    ax4.set_title('Cost Reduction Opportunities', fontweight='bold')
    ax4.axhline(y=5, color='red', linestyle='--', alpha=0.5, label='Target (5%)')
    ax4.legend()

    plt.suptitle('Cleaning Product Optimization Dashboard', fontsize=14, fontweight='bold')
    plt.tight_layout()
    plt.savefig('/Users/jdiestra/Development/Projects/Antony/python-projects/06_projects/cleaning_product_optimizer/optimizer_dashboard.png', dpi=100)
    plt.close()

    print("Dashboard saved to optimizer_dashboard.png")

    # Final summary
    print("\n" + "=" * 70)
    print("                    OPTIMIZATION SUMMARY")
    print("=" * 70)
    print(f"""
    Formula Optimization:
      - Cost reduction achieved: {results['optimization']['cost_savings']:.1f}%
      - Cleaning power maintained: {100 - results['optimization']['power_reduction']:.1f}%

    Production Optimization:
      - Optimal batch sizes calculated for 4 products
      - 5-day production schedule generated

    Annual Cost Analysis:
      - Total annual cost: ${results['cost_analysis']['total_cost']:,.2f}
      - Cost per unit: ${results['cost_analysis']['cost_per_unit']:.4f}

    Identified Opportunities:
      - {len(results['opportunities'])} areas for improvement identified
    """)
    print("=" * 70)
    print("  OPTIMIZATION COMPLETE!")
    print("=" * 70)
