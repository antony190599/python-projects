"""
Material Balance
================
Mass balance calculations for chemical processes.
"""

import numpy as np
import pandas as pd

# =============================================================================
# 1. BASIC MASS BALANCE
# =============================================================================

print("=== Material Balance Calculations ===\n")
print("=" * 60)
print("FUNDAMENTAL MASS BALANCE")
print("=" * 60)

# Law of Conservation of Mass:
# Input + Generation = Output + Accumulation + Consumption

print("""
Mass Balance Equation:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Input + Generation = Output + Accumulation + Consumption

For steady-state (no accumulation):
Input + Generation = Output + Consumption

For non-reactive systems:
Input = Output
""")


def simple_balance(inputs, outputs=None):
    """Calculate simple mass balance."""
    total_in = sum(inputs.values())
    if outputs:
        total_out = sum(outputs.values())
        unaccounted = total_in - total_out
        return total_in, total_out, unaccounted
    return total_in


# Example: Mixing tank
print("\nExample 1: Mixing Tank")
print("-" * 40)

stream_A = {'Water': 800, 'Surfactant': 100}  # kg/hr
stream_B = {'Water': 150, 'Additive': 50}     # kg/hr

print("Input Streams:")
print(f"  Stream A: {stream_A}")
print(f"  Stream B: {stream_B}")

# Calculate output
output = {}
for component in set(list(stream_A.keys()) + list(stream_B.keys())):
    output[component] = stream_A.get(component, 0) + stream_B.get(component, 0)

print(f"\nOutput Stream: {output}")
print(f"Total mass flow: {sum(output.values())} kg/hr")

# =============================================================================
# 2. COMPONENT BALANCE
# =============================================================================

print("\n" + "=" * 60)
print("COMPONENT MASS BALANCE")
print("=" * 60)


def component_balance(streams_in, streams_out=None):
    """
    Calculate component-wise mass balance.

    Args:
        streams_in: dict of {stream_name: {component: mass_flow}}
        streams_out: dict of output streams (optional)
    """
    # Total input by component
    components_in = {}
    for stream, composition in streams_in.items():
        for comp, flow in composition.items():
            components_in[comp] = components_in.get(comp, 0) + flow

    if streams_out:
        components_out = {}
        for stream, composition in streams_out.items():
            for comp, flow in composition.items():
                components_out[comp] = components_out.get(comp, 0) + flow
        return components_in, components_out

    return components_in


# Example: Blending operation
print("\nExample 2: Product Blending")
print("-" * 40)

feeds = {
    'Concentrate': {'Active': 50, 'Water': 50},     # 100 kg
    'Diluent': {'Water': 400},                       # 400 kg
    'Additives': {'Fragrance': 2, 'Color': 1}       # 3 kg
}

print("Feed Streams:")
for name, comp in feeds.items():
    total = sum(comp.values())
    print(f"  {name}: {total} kg - {comp}")

total_by_component = component_balance(feeds)
print(f"\nTotal by Component:")
for comp, mass in total_by_component.items():
    total = sum(total_by_component.values())
    pct = mass / total * 100
    print(f"  {comp}: {mass} kg ({pct:.1f}%)")

# =============================================================================
# 3. DILUTION CALCULATIONS
# =============================================================================

print("\n" + "=" * 60)
print("DILUTION CALCULATIONS")
print("=" * 60)


def dilution_balance(C1, V1, C2, V2=None, Cf=None):
    """
    Dilution equation: C1*V1 + C2*V2 = Cf*(V1+V2)

    Given any 4 values, calculate the 5th.
    """
    if V2 is None:
        # Calculate volume of diluent needed
        V2 = V1 * (C1 - Cf) / (Cf - C2)
        return V2
    elif Cf is None:
        # Calculate final concentration
        Cf = (C1 * V1 + C2 * V2) / (V1 + V2)
        return Cf
    return None


# Example: Diluting concentrated cleaner
print("\nExample 3: Diluting Concentrate")
print("-" * 40)

C1 = 40  # Concentrate: 40% active
V1 = 25  # 25 liters of concentrate
C2 = 0   # Water: 0% active
Cf = 10  # Target: 10% active

V2 = dilution_balance(C1, V1, C2, Cf=Cf)
V_total = V1 + V2

print(f"Concentrate: {C1}% active, {V1} L")
print(f"Target concentration: {Cf}%")
print(f"\nWater needed: {V2:.1f} L")
print(f"Final volume: {V_total:.1f} L")
print(f"Dilution ratio: 1:{V2/V1:.1f}")

# Verification
check_Cf = dilution_balance(C1, V1, C2, V2)
print(f"\nVerification: Final concentration = {check_Cf:.1f}%")

# =============================================================================
# 4. REACTION STOICHIOMETRY
# =============================================================================

print("\n" + "=" * 60)
print("REACTION STOICHIOMETRY")
print("=" * 60)

# Example: Neutralization reaction
# NaOH + HCl → NaCl + H2O

print("\nExample 4: Neutralization Reaction")
print("NaOH + HCl → NaCl + H₂O")
print("-" * 40)

# Molar masses (g/mol)
MW = {
    'NaOH': 40.0,
    'HCl': 36.5,
    'NaCl': 58.5,
    'H2O': 18.0
}

# Input: 100 kg NaOH, excess HCl
mass_NaOH = 100  # kg

# Calculate moles
moles_NaOH = mass_NaOH * 1000 / MW['NaOH']  # Convert to grams first

# From stoichiometry (1:1:1:1)
moles_HCl_needed = moles_NaOH
moles_NaCl_produced = moles_NaOH
moles_H2O_produced = moles_NaOH

# Convert back to mass
mass_HCl = moles_HCl_needed * MW['HCl'] / 1000  # kg
mass_NaCl = moles_NaCl_produced * MW['NaCl'] / 1000
mass_H2O = moles_H2O_produced * MW['H2O'] / 1000

print(f"Input: {mass_NaOH} kg NaOH")
print(f"\nStoichiometric Requirements:")
print(f"  HCl needed: {mass_HCl:.1f} kg")
print(f"\nProducts:")
print(f"  NaCl produced: {mass_NaCl:.1f} kg")
print(f"  H₂O produced: {mass_H2O:.1f} kg")
print(f"\nMass Balance Check:")
print(f"  Input: {mass_NaOH + mass_HCl:.1f} kg")
print(f"  Output: {mass_NaCl + mass_H2O:.1f} kg")

# =============================================================================
# 5. YIELD CALCULATIONS
# =============================================================================

print("\n" + "=" * 60)
print("YIELD CALCULATIONS")
print("=" * 60)


def calculate_yield(actual_product, theoretical_product):
    """Calculate percentage yield."""
    return (actual_product / theoretical_product) * 100


def calculate_conversion(reactant_consumed, reactant_fed):
    """Calculate conversion percentage."""
    return (reactant_consumed / reactant_fed) * 100


def calculate_selectivity(desired_product, all_products):
    """Calculate selectivity percentage."""
    return (desired_product / sum(all_products)) * 100


# Example: Batch production
print("\nExample 5: Batch Production Analysis")
print("-" * 40)

theoretical_yield = 950  # kg expected
actual_yield = 875       # kg produced
raw_material_fed = 1000  # kg
raw_material_remaining = 80  # kg

percent_yield = calculate_yield(actual_yield, theoretical_yield)
conversion = calculate_conversion(raw_material_fed - raw_material_remaining, raw_material_fed)

print(f"Theoretical yield: {theoretical_yield} kg")
print(f"Actual yield: {actual_yield} kg")
print(f"Percent yield: {percent_yield:.1f}%")
print(f"\nRaw material fed: {raw_material_fed} kg")
print(f"Raw material remaining: {raw_material_remaining} kg")
print(f"Conversion: {conversion:.1f}%")

# Losses
losses = raw_material_fed - raw_material_remaining - actual_yield
print(f"\nUnaccounted losses: {losses} kg ({losses/raw_material_fed*100:.1f}%)")

# =============================================================================
# 6. RECYCLE STREAMS
# =============================================================================

print("\n" + "=" * 60)
print("RECYCLE STREAM CALCULATIONS")
print("=" * 60)

print("""
System with Recycle:

    Fresh Feed (F) ──┐
                     ├──→ [Mixer] ──→ [Reactor] ──→ [Separator] ──→ Product (P)
    Recycle (R) ─────┘                                  │
         ↑                                              │
         └──────────────────────────────────────────────┘
""")

# Example with recycle
print("Example 6: Reactor with Recycle")
print("-" * 40)

# Fresh feed
F = 100  # kg/hr of reactant

# Single-pass conversion
single_pass_conversion = 0.60  # 60%

# Separator efficiency (how much unconverted is recycled)
recycle_fraction = 0.95

# Solve for recycle rate
# At steady state:
# Feed to reactor = F + R
# Product out = (F + R) × conversion
# Recycle = (F + R) × (1 - conversion) × recycle_fraction
# R = (F + R) × (1 - conversion) × recycle_fraction

# Solving: R = F × (1-X) × f / [1 - (1-X) × f]
X = single_pass_conversion
f = recycle_fraction
R = F * (1 - X) * f / (1 - (1 - X) * f)

reactor_feed = F + R
product = reactor_feed * X
waste = reactor_feed * (1 - X) * (1 - f)

print(f"Fresh feed: {F} kg/hr")
print(f"Single-pass conversion: {X*100}%")
print(f"Recycle fraction: {f*100}%")
print(f"\nRecycle stream: {R:.1f} kg/hr")
print(f"Reactor feed: {reactor_feed:.1f} kg/hr")
print(f"Product: {product:.1f} kg/hr")
print(f"Waste: {waste:.1f} kg/hr")

overall_conversion = product / F * 100
print(f"\nOverall conversion: {overall_conversion:.1f}%")

# =============================================================================
# 7. BATCH FORMULATION
# =============================================================================

print("\n" + "=" * 60)
print("BATCH FORMULATION BALANCE")
print("=" * 60)

# Formulation recipe (percentages)
recipe = {
    'Water': 85.0,
    'Surfactant': 8.0,
    'Builder': 3.0,
    'Sodium Hydroxide': 2.0,
    'Fragrance': 0.5,
    'Preservative': 0.3,
    'Colorant': 0.1,
    'Other': 1.1
}

batch_size = 1000  # kg

print(f"Batch Size: {batch_size} kg\n")
print(f"{'Component':<20} {'Recipe %':>10} {'Amount (kg)':>12}")
print("-" * 44)

total_pct = 0
total_kg = 0
for component, pct in recipe.items():
    amount = batch_size * pct / 100
    total_pct += pct
    total_kg += amount
    print(f"{component:<20} {pct:>10.1f}% {amount:>12.2f}")

print("-" * 44)
print(f"{'TOTAL':<20} {total_pct:>10.1f}% {total_kg:>12.2f}")

# Check balance
if abs(total_pct - 100) < 0.01:
    print("\n✓ Formulation balanced (100%)")
else:
    print(f"\n⚠ Formulation unbalanced: {total_pct}%")

# =============================================================================
# 8. SUMMARY TABLE
# =============================================================================

print("\n" + "=" * 60)
print("MASS BALANCE SUMMARY")
print("=" * 60)

summary = pd.DataFrame({
    'Stream': ['Fresh Feed', 'Recycle', 'Reactor Feed', 'Product', 'Waste'],
    'Flow (kg/hr)': [F, R, reactor_feed, product, waste],
    '% of Feed': [100, R/F*100, reactor_feed/F*100, product/F*100, waste/F*100]
})

print("\nReactor System Mass Balance:")
print(summary.to_string(index=False))

print("\nBalance Check:")
print(f"  Total In: {F:.1f} kg/hr (Fresh Feed)")
print(f"  Total Out: {product + waste:.1f} kg/hr (Product + Waste)")
print(f"  Difference: {F - product - waste:.2f} kg/hr")

print("\n" + "=" * 60)
print("✓ Material Balance Analysis Complete!")
print("=" * 60)
