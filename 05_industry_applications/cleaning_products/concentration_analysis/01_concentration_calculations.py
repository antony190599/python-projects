"""
Concentration Analysis
======================
Calculations for cleaning product concentrations and dilutions.
"""

import numpy as np
import pandas as pd

# =============================================================================
# 1. CONCENTRATION UNITS
# =============================================================================

print("=== Concentration Analysis ===\n")
print("=" * 60)
print("CONCENTRATION UNIT CONVERSIONS")
print("=" * 60)


def percent_to_ppm(percent):
    """Convert percentage to parts per million."""
    return percent * 10000


def ppm_to_percent(ppm):
    """Convert ppm to percentage."""
    return ppm / 10000


def molarity_to_percent(molarity, molar_mass, density=1.0):
    """Convert molarity (M) to weight percent."""
    # g/L = M × MW
    # w/w% = (g/L) / (density × 10)
    grams_per_liter = molarity * molar_mass
    return grams_per_liter / (density * 10)


def percent_to_molarity(percent, molar_mass, density=1.0):
    """Convert weight percent to molarity."""
    grams_per_liter = percent * density * 10
    return grams_per_liter / molar_mass


print("\nConcentration Conversions:")
print("-" * 40)

# Example conversions
conc_percent = 5.0  # 5%
print(f"  {conc_percent}% = {percent_to_ppm(conc_percent):,.0f} ppm")

conc_ppm = 500
print(f"  {conc_ppm} ppm = {ppm_to_percent(conc_ppm)}%")

# NaOH example
naoh_mw = 40.0  # g/mol
naoh_molarity = 1.0  # 1 M
naoh_percent = molarity_to_percent(naoh_molarity, naoh_mw)
print(f"\n  1 M NaOH = {naoh_percent:.2f}% w/w")

naoh_10pct = percent_to_molarity(10, naoh_mw)
print(f"  10% NaOH = {naoh_10pct:.2f} M")

# =============================================================================
# 2. DILUTION CALCULATIONS
# =============================================================================

print("\n" + "=" * 60)
print("DILUTION CALCULATIONS")
print("=" * 60)


def calculate_dilution(C1, V1=None, C2=0, V2=None, Vf=None):
    """
    C1V1 + C2V2 = Cf × Vf

    Calculate unknown variable in dilution equation.
    C1: Concentration of solution 1
    V1: Volume of solution 1
    C2: Concentration of solution 2 (default 0 for water)
    V2: Volume of solution 2
    Vf: Final volume
    """
    if V1 is None and V2 is not None and Vf is not None:
        # Calculate V1
        # C1*V1 + C2*V2 = Cf*(V1+V2)... Need Cf
        pass
    elif V2 is None and V1 is not None and Vf is not None:
        V2 = Vf - V1
        Cf = (C1 * V1 + C2 * V2) / Vf
        return {'V2': V2, 'Cf': Cf}
    elif Vf is None and V1 is not None and V2 is not None:
        Vf = V1 + V2
        Cf = (C1 * V1 + C2 * V2) / Vf
        return {'Vf': Vf, 'Cf': Cf}

    return None


def dilution_ratio(C1, Cf):
    """Calculate dilution ratio from concentration."""
    return C1 / Cf


# Example: Making ready-to-use from concentrate
print("\nExample: Diluting Concentrate to RTU")
print("-" * 40)

C_concentrate = 40  # 40% active
C_target = 2        # 2% active (RTU)
V_concentrate = 50  # 50 mL

ratio = dilution_ratio(C_concentrate, C_target)
V_water = V_concentrate * (ratio - 1)
V_total = V_concentrate * ratio

print(f"Concentrate: {C_concentrate}%")
print(f"Target: {C_target}%")
print(f"Concentrate volume: {V_concentrate} mL")
print(f"\nDilution ratio: 1:{ratio-1:.0f}")
print(f"Water needed: {V_water:.0f} mL")
print(f"Final volume: {V_total:.0f} mL")

# Verification
C_final = (C_concentrate * V_concentrate) / V_total
print(f"\nVerification: {C_final:.2f}%")

# =============================================================================
# 3. SERIAL DILUTION
# =============================================================================

print("\n" + "=" * 60)
print("SERIAL DILUTION")
print("=" * 60)


def serial_dilution(C_initial, dilution_factor, n_steps):
    """
    Calculate concentrations in a serial dilution.

    Args:
        C_initial: Starting concentration
        dilution_factor: Dilution factor per step (e.g., 2 for 1:1)
        n_steps: Number of dilution steps
    """
    concentrations = [C_initial]
    for i in range(n_steps):
        concentrations.append(concentrations[-1] / dilution_factor)
    return concentrations


# Example: Making test solutions
print("\nSerial Dilution for Efficacy Testing:")
print("-" * 40)

C_stock = 10  # 10% stock solution
dilution_factor = 2  # 1:1 dilution (halves each step)
n_steps = 6

concentrations = serial_dilution(C_stock, dilution_factor, n_steps)

print(f"Stock: {C_stock}%")
print(f"Dilution factor: 1:{dilution_factor-1}")
print(f"\nStep\tConcentration")
print("-" * 25)
for i, conc in enumerate(concentrations):
    print(f"  {i}\t{conc:.4f}%")

# =============================================================================
# 4. MIXING CALCULATIONS
# =============================================================================

print("\n" + "=" * 60)
print("MIXING CALCULATIONS")
print("=" * 60)


def mix_solutions(solutions):
    """
    Calculate final concentration when mixing multiple solutions.

    Args:
        solutions: list of (concentration, volume) tuples
    """
    total_mass = sum(c * v for c, v in solutions)
    total_volume = sum(v for _, v in solutions)
    final_concentration = total_mass / total_volume
    return final_concentration, total_volume


# Example: Blending products
print("\nBlending Multiple Solutions:")
print("-" * 40)

solutions = [
    (25.0, 100),  # 25% solution, 100 mL
    (10.0, 200),  # 10% solution, 200 mL
    (0.0, 50),    # Water, 50 mL
]

print("Components:")
for i, (conc, vol) in enumerate(solutions, 1):
    print(f"  Solution {i}: {conc}% × {vol} mL")

final_conc, final_vol = mix_solutions(solutions)
print(f"\nResult: {final_conc:.2f}% × {final_vol} mL")

# =============================================================================
# 5. TITRATION CALCULATIONS
# =============================================================================

print("\n" + "=" * 60)
print("TITRATION CALCULATIONS")
print("=" * 60)


def titration_concentration(V_titrant, M_titrant, V_sample, n_ratio=1):
    """
    Calculate unknown concentration from titration.

    C1V1 = C2V2 × n (for 1:n stoichiometry)
    """
    return (M_titrant * V_titrant * n_ratio) / V_sample


# Example: Determining NaOH concentration
print("\nTitration Analysis: NaOH with HCl")
print("-" * 40)

V_HCl = 25.5  # mL of HCl used
M_HCl = 0.1   # Molarity of HCl
V_NaOH = 10   # mL of NaOH sample
MW_NaOH = 40  # g/mol

# NaOH + HCl → NaCl + H2O (1:1 ratio)
M_NaOH = titration_concentration(V_HCl, M_HCl, V_NaOH)
percent_NaOH = molarity_to_percent(M_NaOH, MW_NaOH)

print(f"HCl: {V_HCl} mL of {M_HCl} M")
print(f"NaOH sample: {V_NaOH} mL")
print(f"\nNaOH concentration: {M_NaOH:.3f} M")
print(f"NaOH percentage: {percent_NaOH:.2f}%")

# =============================================================================
# 6. DILUTION TABLE GENERATOR
# =============================================================================

print("\n" + "=" * 60)
print("DILUTION TABLE")
print("=" * 60)


def generate_dilution_table(C_concentrate, target_concentrations, final_volume):
    """Generate a dilution table for multiple target concentrations."""
    data = []
    for C_target in target_concentrations:
        V_concentrate = (C_target / C_concentrate) * final_volume
        V_diluent = final_volume - V_concentrate
        ratio = C_concentrate / C_target
        data.append({
            'Target %': C_target,
            'Concentrate (mL)': round(V_concentrate, 1),
            'Water (mL)': round(V_diluent, 1),
            'Final (mL)': final_volume,
            'Ratio': f"1:{ratio-1:.0f}"
        })
    return pd.DataFrame(data)


# Generate table for common dilutions
print("\nDilution Table: 40% Concentrate → 1 Liter solutions")
print("-" * 60)

targets = [1, 2, 5, 10, 15, 20, 25]
table = generate_dilution_table(40, targets, 1000)
print(table.to_string(index=False))

# =============================================================================
# 7. CONCENTRATION VERIFICATION
# =============================================================================

print("\n" + "=" * 60)
print("CONCENTRATION VERIFICATION")
print("=" * 60)

# QC specification check
specs = {
    'min': 9.5,
    'max': 10.5,
    'target': 10.0
}

# Sample measurements
np.random.seed(42)
measurements = np.random.normal(10.0, 0.2, 10)

print(f"\nSpecification: {specs['min']}% - {specs['max']}% (Target: {specs['target']}%)")
print(f"\nMeasurements:")
for i, m in enumerate(measurements, 1):
    status = "✓" if specs['min'] <= m <= specs['max'] else "✗"
    print(f"  Sample {i}: {m:.2f}% {status}")

# Statistics
mean = np.mean(measurements)
std = np.std(measurements, ddof=1)
n_pass = np.sum((measurements >= specs['min']) & (measurements <= specs['max']))

print(f"\nStatistics:")
print(f"  Mean: {mean:.2f}%")
print(f"  Std Dev: {std:.3f}%")
print(f"  Pass Rate: {n_pass}/{len(measurements)} ({n_pass/len(measurements)*100:.0f}%)")

# =============================================================================
# 8. APPLICATION RATES
# =============================================================================

print("\n" + "=" * 60)
print("APPLICATION RATE CALCULATIONS")
print("=" * 60)


def coverage_rate(concentration, application_rate, surface_area):
    """
    Calculate product usage.

    Args:
        concentration: Product concentration (%)
        application_rate: mL per m²
        surface_area: Area to cover (m²)
    """
    volume_needed = application_rate * surface_area
    active_used = volume_needed * (concentration / 100)
    return volume_needed, active_used


# Example: Floor cleaner application
print("\nFloor Cleaner Application:")
print("-" * 40)

conc = 5  # 5% solution
rate = 50  # 50 mL per m²
area = 100  # 100 m² floor

volume, active = coverage_rate(conc, rate, area)
print(f"Solution concentration: {conc}%")
print(f"Application rate: {rate} mL/m²")
print(f"Floor area: {area} m²")
print(f"\nSolution needed: {volume/1000:.1f} L")
print(f"Active ingredient used: {active:.0f} mL ({active/1000:.2f} L)")

print("\n" + "=" * 60)
print("✓ Concentration Analysis Complete!")
print("=" * 60)
