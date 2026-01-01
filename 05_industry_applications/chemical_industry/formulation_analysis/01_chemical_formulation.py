"""
Chemical Formulation Analysis
=============================
Tools for analyzing and optimizing chemical formulations.
"""

import numpy as np
import pandas as pd

# =============================================================================
# 1. FORMULATION BASICS
# =============================================================================

print("=== Formulation Basics ===\n")


class ChemicalFormulation:
    """Represents a chemical formulation with ingredients and properties."""

    def __init__(self, name):
        self.name = name
        self.ingredients = {}  # {ingredient: percentage}
        self.properties = {}

    def add_ingredient(self, name, percentage, properties=None):
        """Add an ingredient to the formulation."""
        self.ingredients[name] = {
            'percentage': percentage,
            'properties': properties or {}
        }

    def validate(self):
        """Validate that percentages sum to 100."""
        total = sum(ing['percentage'] for ing in self.ingredients.values())
        return abs(total - 100.0) < 0.01, total

    def calculate_amounts(self, batch_size_kg):
        """Calculate ingredient amounts for a given batch size."""
        amounts = {}
        for name, data in self.ingredients.items():
            amounts[name] = batch_size_kg * data['percentage'] / 100
        return amounts

    def estimate_cost(self, prices):
        """Estimate formulation cost per kg."""
        total_cost = 0
        for name, data in self.ingredients.items():
            if name in prices:
                total_cost += prices[name] * data['percentage'] / 100
        return total_cost

    def display(self):
        """Display formulation details."""
        print(f"\nFormulation: {self.name}")
        print("=" * 50)
        valid, total = self.validate()
        for name, data in sorted(self.ingredients.items(),
                                 key=lambda x: x[1]['percentage'],
                                 reverse=True):
            print(f"  {name:<25} {data['percentage']:>6.2f}%")
        print("-" * 50)
        print(f"  {'Total:':<25} {total:>6.2f}%")
        if not valid:
            print("  ⚠ WARNING: Percentages do not sum to 100%!")


# Create an all-purpose cleaner formulation
cleaner = ChemicalFormulation("All-Purpose Cleaner")
cleaner.add_ingredient("Water (Deionized)", 85.0)
cleaner.add_ingredient("Surfactant (SLES)", 8.0)
cleaner.add_ingredient("Sodium Hydroxide", 2.0)
cleaner.add_ingredient("Citric Acid", 1.5)
cleaner.add_ingredient("Fragrance", 0.5)
cleaner.add_ingredient("Preservative", 0.3)
cleaner.add_ingredient("Colorant", 0.1)
cleaner.add_ingredient("Chelating Agent", 2.6)

cleaner.display()

# Calculate batch amounts
batch_size = 1000  # kg
amounts = cleaner.calculate_amounts(batch_size)
print(f"\nAmounts for {batch_size} kg batch:")
for name, amount in sorted(amounts.items(), key=lambda x: x[1], reverse=True):
    print(f"  {name:<25} {amount:>8.2f} kg")

# Estimate cost
prices = {  # $/kg
    "Water (Deionized)": 0.05,
    "Surfactant (SLES)": 2.50,
    "Sodium Hydroxide": 0.80,
    "Citric Acid": 3.00,
    "Fragrance": 15.00,
    "Preservative": 8.00,
    "Colorant": 20.00,
    "Chelating Agent": 4.00
}

cost_per_kg = cleaner.estimate_cost(prices)
print(f"\nEstimated cost: ${cost_per_kg:.2f}/kg")
print(f"Batch cost ({batch_size} kg): ${cost_per_kg * batch_size:,.2f}")

# =============================================================================
# 2. DILUTION CALCULATIONS
# =============================================================================

print("\n\n=== Dilution Calculations ===\n")


def calculate_dilution(c1, c2, v2):
    """
    C1V1 = C2V2 dilution formula.

    Args:
        c1: Initial concentration (%)
        c2: Final concentration (%)
        v2: Final volume (L)

    Returns:
        v1: Volume of concentrate needed
        water: Volume of water needed
    """
    v1 = (c2 * v2) / c1
    water = v2 - v1
    return v1, water


# Example: Dilute 40% concentrate to make 10% solution
conc_initial = 40  # %
conc_final = 10    # %
volume_needed = 100  # L

concentrate, water = calculate_dilution(conc_initial, conc_final, volume_needed)

print(f"Dilution Calculation:")
print(f"  Initial concentration: {conc_initial}%")
print(f"  Target concentration: {conc_final}%")
print(f"  Target volume: {volume_needed} L")
print(f"\nResult:")
print(f"  Concentrate needed: {concentrate:.2f} L")
print(f"  Water needed: {water:.2f} L")
print(f"  Dilution ratio: 1:{(volume_needed/concentrate - 1):.1f}")

# Batch dilution table
print("\n\nDilution Table for 40% Concentrate:")
print("-" * 45)
print(f"{'Target %':<12} {'Concentrate (L)':<18} {'Water (L)':<15}")
print("-" * 45)
for target in [5, 10, 15, 20, 25]:
    c, w = calculate_dilution(40, target, 100)
    print(f"{target:<12} {c:<18.2f} {w:<15.2f}")

# =============================================================================
# 3. pH CALCULATIONS
# =============================================================================

print("\n\n=== pH Calculations ===\n")


def calculate_ph(H_concentration):
    """Calculate pH from hydrogen ion concentration."""
    return -np.log10(H_concentration)


def calculate_H_from_ph(ph):
    """Calculate hydrogen ion concentration from pH."""
    return 10 ** (-ph)


def mix_ph(volumes, ph_values):
    """
    Calculate resulting pH when mixing solutions.
    Simplified for strong acids/bases.
    """
    H_total = sum(v * calculate_H_from_ph(ph) for v, ph in zip(volumes, ph_values))
    V_total = sum(volumes)
    return calculate_ph(H_total / V_total)


# pH examples
print("pH Calculations:")
print(f"  [H+] = 1×10⁻⁷ M → pH = {calculate_ph(1e-7):.1f} (neutral)")
print(f"  [H+] = 1×10⁻³ M → pH = {calculate_ph(1e-3):.1f} (acidic)")
print(f"  [H+] = 1×10⁻¹⁰ M → pH = {calculate_ph(1e-10):.1f} (basic)")

# pH of common cleaning products
products = [
    ("Drain cleaner (NaOH)", 14.0),
    ("Bleach", 12.5),
    ("Ammonia solution", 11.5),
    ("Baking soda solution", 8.5),
    ("Pure water", 7.0),
    ("Vinegar", 2.5),
    ("Lemon juice", 2.0),
]

print("\npH of Common Products:")
for name, ph in products:
    if ph < 7:
        nature = "Acidic"
    elif ph > 7:
        nature = "Alkaline"
    else:
        nature = "Neutral"
    print(f"  {name:<25} pH {ph:<5} ({nature})")

# =============================================================================
# 4. VISCOSITY AND DENSITY
# =============================================================================

print("\n\n=== Viscosity and Density ===\n")


def calculate_kinematic_viscosity(dynamic_viscosity, density):
    """
    Calculate kinematic viscosity.
    ν = μ / ρ

    Args:
        dynamic_viscosity: in cP (centipoise)
        density: in g/cm³

    Returns:
        kinematic viscosity in cSt (centistokes)
    """
    return dynamic_viscosity / density


def estimate_mixing_viscosity(viscosities, fractions):
    """
    Estimate viscosity of mixture (Arrhenius equation approximation).
    """
    log_visc = sum(f * np.log(v) for f, v in zip(fractions, viscosities))
    return np.exp(log_visc)


# Example calculations
print("Viscosity Calculations:")

# Product viscosity
dynamic_visc = 150  # cP
density = 1.05  # g/cm³
kinematic = calculate_kinematic_viscosity(dynamic_visc, density)

print(f"  Dynamic viscosity: {dynamic_visc} cP")
print(f"  Density: {density} g/cm³")
print(f"  Kinematic viscosity: {kinematic:.2f} cSt")

# Mixing viscosity
visc1, visc2 = 100, 500  # cP
frac1, frac2 = 0.6, 0.4
mixed_visc = estimate_mixing_viscosity([visc1, visc2], [frac1, frac2])
print(f"\nMixing {frac1*100}% of {visc1} cP with {frac2*100}% of {visc2} cP:")
print(f"  Estimated mixture viscosity: {mixed_visc:.1f} cP")

# =============================================================================
# 5. STABILITY AND SHELF LIFE
# =============================================================================

print("\n\n=== Stability and Shelf Life ===\n")


def arrhenius_shelf_life(k_ref, Ea, T_ref, T_storage, R=8.314):
    """
    Calculate relative shelf life using Arrhenius equation.

    Args:
        k_ref: Rate constant at reference temperature
        Ea: Activation energy (J/mol)
        T_ref: Reference temperature (K)
        T_storage: Storage temperature (K)
        R: Gas constant

    Returns:
        Relative shelf life factor
    """
    k_storage = k_ref * np.exp((Ea / R) * (1/T_ref - 1/T_storage))
    return k_ref / k_storage


# Shelf life at different temperatures
T_ref = 273.15 + 25  # 25°C reference
Ea = 80000  # Typical Ea for chemical degradation (J/mol)
shelf_life_25 = 24  # months at 25°C

print("Shelf Life vs Temperature:")
print("-" * 40)
print(f"{'Temperature':<15} {'Relative Rate':<15} {'Shelf Life':<10}")
print("-" * 40)

for T in [5, 15, 25, 35, 45]:
    T_K = 273.15 + T
    factor = arrhenius_shelf_life(1, Ea, T_ref, T_K)
    shelf_life = shelf_life_25 * factor
    print(f"{T}°C{'':<12} {1/factor:<15.2f} {shelf_life:<10.1f} months")

# =============================================================================
# 6. FORMULATION OPTIMIZATION
# =============================================================================

print("\n\n=== Formulation Optimization ===\n")


class FormulationOptimizer:
    """Optimize formulation for cost or performance."""

    def __init__(self, ingredients_data):
        """
        Args:
            ingredients_data: dict of {name: {cost, min%, max%, properties}}
        """
        self.ingredients = ingredients_data

    def optimize_cost(self, constraints):
        """
        Find lowest cost formulation meeting constraints.
        Simplified greedy approach.
        """
        formulation = {}

        # First, add minimum required amounts
        total = 0
        for name, data in self.ingredients.items():
            formulation[name] = data['min']
            total += data['min']

        # Fill remaining with cheapest ingredients
        remaining = 100 - total
        sorted_by_cost = sorted(self.ingredients.items(),
                                key=lambda x: x[1]['cost'])

        for name, data in sorted_by_cost:
            can_add = min(remaining, data['max'] - formulation[name])
            formulation[name] += can_add
            remaining -= can_add
            if remaining <= 0:
                break

        return formulation


# Define ingredients with constraints
ingredients_data = {
    "Water": {"cost": 0.05, "min": 70, "max": 90},
    "Surfactant A": {"cost": 2.50, "min": 5, "max": 15},
    "Surfactant B": {"cost": 3.50, "min": 0, "max": 10},
    "Builder": {"cost": 1.20, "min": 2, "max": 8},
    "Fragrance": {"cost": 15.00, "min": 0.3, "max": 1.0},
    "Preservative": {"cost": 8.00, "min": 0.2, "max": 0.5},
}

optimizer = FormulationOptimizer(ingredients_data)
optimal = optimizer.optimize_cost({})

print("Cost-Optimized Formulation:")
print("-" * 50)
total_cost = 0
for name, pct in sorted(optimal.items(), key=lambda x: x[1], reverse=True):
    cost_contrib = pct / 100 * ingredients_data[name]["cost"]
    total_cost += cost_contrib
    print(f"  {name:<20} {pct:>6.2f}%  (${cost_contrib:.3f}/kg)")
print("-" * 50)
print(f"  {'Total:':<20} {sum(optimal.values()):>6.2f}%  (${total_cost:.3f}/kg)")

# =============================================================================
# 7. BATCH RECORD
# =============================================================================

print("\n\n=== Batch Record ===\n")


def create_batch_record(formulation, batch_size, batch_id):
    """Create a complete batch manufacturing record."""

    is_valid, total = formulation.validate()
    amounts = formulation.calculate_amounts(batch_size)

    record = {
        "Batch ID": batch_id,
        "Product": formulation.name,
        "Batch Size": f"{batch_size} kg",
        "Date": pd.Timestamp.now().strftime("%Y-%m-%d"),
        "Ingredients": []
    }

    for name, data in formulation.ingredients.items():
        record["Ingredients"].append({
            "Material": name,
            "Percentage": f"{data['percentage']:.2f}%",
            "Amount": f"{amounts[name]:.2f} kg",
            "Added": "___________",
            "Verified": "___________"
        })

    return record


record = create_batch_record(cleaner, 500, "CLN-2024-001")

print(f"BATCH MANUFACTURING RECORD")
print("=" * 60)
print(f"Batch ID: {record['Batch ID']}")
print(f"Product: {record['Product']}")
print(f"Batch Size: {record['Batch Size']}")
print(f"Date: {record['Date']}")
print("\n" + "-" * 60)
print(f"{'Material':<25} {'%':>8} {'Amount':>10} {'Added':>8} {'Verified':>8}")
print("-" * 60)

for ing in record["Ingredients"]:
    print(f"{ing['Material']:<25} {ing['Percentage']:>8} {ing['Amount']:>10}")

print("\n\n✓ Chemical Formulation Analysis Complete!")
