"""
Reaction Kinetics
=================
Tools for analyzing chemical reaction rates and kinetics.
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# =============================================================================
# 1. REACTION RATE BASICS
# =============================================================================

print("=== Reaction Kinetics Analysis ===\n")
print("=" * 60)
print("REACTION RATE FUNDAMENTALS")
print("=" * 60)

# For reaction: A → Products
# Rate = k[A]^n

# Zero-order kinetics: Rate = k
# First-order kinetics: Rate = k[A]
# Second-order kinetics: Rate = k[A]²


def zero_order_concentration(C0, k, t):
    """Zero-order: [A] = [A]₀ - kt"""
    return np.maximum(C0 - k * t, 0)


def first_order_concentration(C0, k, t):
    """First-order: [A] = [A]₀ × e^(-kt)"""
    return C0 * np.exp(-k * t)


def second_order_concentration(C0, k, t):
    """Second-order: 1/[A] = 1/[A]₀ + kt"""
    return C0 / (1 + C0 * k * t)


# Example: Compare reaction orders
C0 = 1.0  # Initial concentration (M)
k_values = {'Zero': 0.1, 'First': 0.2, 'Second': 0.5}
t = np.linspace(0, 10, 100)

print("\nConcentration vs Time for Different Reaction Orders:")
print(f"Initial concentration: {C0} M")
print(f"\nAt t=5:")
for order, k in k_values.items():
    if order == 'Zero':
        C = zero_order_concentration(C0, k, 5)
    elif order == 'First':
        C = first_order_concentration(C0, k, 5)
    else:
        C = second_order_concentration(C0, k, 5)
    print(f"  {order}-order (k={k}): [A] = {C:.4f} M")

# =============================================================================
# 2. HALF-LIFE CALCULATIONS
# =============================================================================

print("\n" + "=" * 60)
print("HALF-LIFE CALCULATIONS")
print("=" * 60)


def half_life_zero_order(C0, k):
    """t½ = [A]₀ / (2k)"""
    return C0 / (2 * k)


def half_life_first_order(k):
    """t½ = ln(2) / k = 0.693 / k"""
    return np.log(2) / k


def half_life_second_order(C0, k):
    """t½ = 1 / (k[A]₀)"""
    return 1 / (k * C0)


print("\nHalf-life Calculations:")
print(f"Initial concentration: {C0} M")

for order, k in k_values.items():
    if order == 'Zero':
        t_half = half_life_zero_order(C0, k)
    elif order == 'First':
        t_half = half_life_first_order(k)
    else:
        t_half = half_life_second_order(C0, k)
    print(f"  {order}-order (k={k}): t½ = {t_half:.2f} units")

print("\nNote: Only first-order half-life is independent of concentration")

# =============================================================================
# 3. ARRHENIUS EQUATION
# =============================================================================

print("\n" + "=" * 60)
print("ARRHENIUS EQUATION - TEMPERATURE DEPENDENCE")
print("=" * 60)

# k = A × exp(-Ea/RT)
# ln(k) = ln(A) - Ea/(RT)


def arrhenius_k(A, Ea, T, R=8.314):
    """
    Calculate rate constant at temperature T.

    Args:
        A: Pre-exponential factor
        Ea: Activation energy (J/mol)
        T: Temperature (K)
        R: Gas constant (J/mol·K)
    """
    return A * np.exp(-Ea / (R * T))


def arrhenius_ratio(Ea, T1, T2, R=8.314):
    """Calculate k2/k1 ratio for temperature change."""
    return np.exp((Ea / R) * (1/T1 - 1/T2))


# Example: Effect of temperature on reaction rate
A = 1e10  # Pre-exponential factor
Ea = 50000  # Activation energy (J/mol) = 50 kJ/mol

temperatures_C = [20, 25, 30, 35, 40, 50, 60]
temperatures_K = [T + 273.15 for T in temperatures_C]

print(f"\nArrhenius Analysis:")
print(f"  Activation Energy: {Ea/1000:.1f} kJ/mol")
print(f"  Pre-exponential factor: {A:.2e}")

print(f"\n{'Temp (°C)':<12} {'Temp (K)':<12} {'k (s⁻¹)':<15} {'Relative Rate':<15}")
print("-" * 55)

k_ref = arrhenius_k(A, Ea, 298.15)  # Reference at 25°C
for T_C, T_K in zip(temperatures_C, temperatures_K):
    k = arrhenius_k(A, Ea, T_K)
    relative = k / k_ref
    print(f"{T_C:<12} {T_K:<12.2f} {k:<15.4e} {relative:<15.2f}")

# Rule of thumb: rate doubles for every 10°C
ratio_10C = arrhenius_ratio(Ea, 298.15, 308.15)
print(f"\nRate increase for 10°C rise: {ratio_10C:.2f}x")

# =============================================================================
# 4. DETERMINING REACTION ORDER
# =============================================================================

print("\n" + "=" * 60)
print("DETERMINING REACTION ORDER FROM DATA")
print("=" * 60)

# Experimental data
time_data = np.array([0, 10, 20, 30, 40, 50, 60])
concentration_data = np.array([1.00, 0.82, 0.67, 0.55, 0.45, 0.37, 0.30])

print("\nExperimental Data:")
print(f"{'Time (min)':<12} {'[A] (M)':<12}")
for t, c in zip(time_data, concentration_data):
    print(f"{t:<12} {c:<12.2f}")

# Test for first-order: plot ln[A] vs t
ln_conc = np.log(concentration_data)
slope_1st, intercept_1st = np.polyfit(time_data, ln_conc, 1)
k_first = -slope_1st

# Test for second-order: plot 1/[A] vs t
inv_conc = 1 / concentration_data
slope_2nd, intercept_2nd = np.polyfit(time_data, inv_conc, 1)
k_second = slope_2nd

# Calculate R² for each
from numpy.polynomial import polynomial as P

residuals_1st = ln_conc - (slope_1st * time_data + intercept_1st)
ss_res_1st = np.sum(residuals_1st**2)
ss_tot_1st = np.sum((ln_conc - np.mean(ln_conc))**2)
r2_1st = 1 - (ss_res_1st / ss_tot_1st)

residuals_2nd = inv_conc - (slope_2nd * time_data + intercept_2nd)
ss_res_2nd = np.sum(residuals_2nd**2)
ss_tot_2nd = np.sum((inv_conc - np.mean(inv_conc))**2)
r2_2nd = 1 - (ss_res_2nd / ss_tot_2nd)

print("\nOrder Determination:")
print(f"  First-order test (ln[A] vs t):  R² = {r2_1st:.4f}, k = {k_first:.4f} min⁻¹")
print(f"  Second-order test (1/[A] vs t): R² = {r2_2nd:.4f}, k = {k_second:.4f} M⁻¹min⁻¹")

if r2_1st > r2_2nd:
    print(f"\n  → Reaction is FIRST-ORDER (k = {k_first:.4f} min⁻¹)")
    t_half = half_life_first_order(k_first)
    print(f"  → Half-life: {t_half:.1f} min")
else:
    print(f"\n  → Reaction is SECOND-ORDER (k = {k_second:.4f} M⁻¹min⁻¹)")

# =============================================================================
# 5. BATCH REACTOR CALCULATIONS
# =============================================================================

print("\n" + "=" * 60)
print("BATCH REACTOR CALCULATIONS")
print("=" * 60)


def batch_reactor_time(C0, Cf, k, order):
    """Calculate time to reach final concentration in batch reactor."""
    if order == 0:
        return (C0 - Cf) / k
    elif order == 1:
        return np.log(C0 / Cf) / k
    elif order == 2:
        return (1/Cf - 1/C0) / k
    else:
        raise ValueError("Order must be 0, 1, or 2")


# Example: First-order reaction
C0 = 2.0  # M
k = 0.05  # min⁻¹
conversions = [0.50, 0.75, 0.90, 0.95, 0.99]

print(f"\nBatch Reactor: First-Order Reaction")
print(f"Initial concentration: {C0} M")
print(f"Rate constant: {k} min⁻¹")

print(f"\n{'Conversion':<12} {'Final [A]':<12} {'Time (min)':<12}")
print("-" * 36)

for X in conversions:
    Cf = C0 * (1 - X)
    t = batch_reactor_time(C0, Cf, k, 1)
    print(f"{X*100:.0f}%{'':<8} {Cf:<12.3f} {t:<12.1f}")

# =============================================================================
# 6. REACTION PROGRESS MONITORING
# =============================================================================

print("\n" + "=" * 60)
print("REACTION PROGRESS MONITORING")
print("=" * 60)

# Simulate reaction progress
np.random.seed(42)
sample_times = np.arange(0, 65, 5)
true_k = 0.04
true_conc = first_order_concentration(1.0, true_k, sample_times)
measured_conc = true_conc + np.random.normal(0, 0.02, len(sample_times))

reaction_data = pd.DataFrame({
    'Time (min)': sample_times,
    'Measured [A]': measured_conc,
    'Conversion %': (1 - measured_conc) * 100
})

print("\nReaction Progress:")
print(reaction_data.to_string(index=False))

# =============================================================================
# 7. VISUALIZATION
# =============================================================================

print("\n" + "=" * 60)
print("GENERATING VISUALIZATIONS...")
print("=" * 60)

fig, axes = plt.subplots(2, 2, figsize=(14, 10))

# 1. Concentration profiles for different orders
ax1 = axes[0, 0]
t_plot = np.linspace(0, 10, 100)
ax1.plot(t_plot, zero_order_concentration(1.0, 0.1, t_plot), 'b-', label='Zero-order', linewidth=2)
ax1.plot(t_plot, first_order_concentration(1.0, 0.2, t_plot), 'r-', label='First-order', linewidth=2)
ax1.plot(t_plot, second_order_concentration(1.0, 0.5, t_plot), 'g-', label='Second-order', linewidth=2)
ax1.set_xlabel('Time')
ax1.set_ylabel('Concentration [A]')
ax1.set_title('Concentration vs Time by Reaction Order', fontweight='bold')
ax1.legend()
ax1.grid(True, alpha=0.3)

# 2. Arrhenius plot
ax2 = axes[0, 1]
T_range = np.linspace(280, 350, 50)
k_range = arrhenius_k(A, Ea, T_range)
ax2.plot(1000/T_range, np.log(k_range), 'b-', linewidth=2)
ax2.set_xlabel('1000/T (K⁻¹)')
ax2.set_ylabel('ln(k)')
ax2.set_title('Arrhenius Plot', fontweight='bold')
ax2.grid(True, alpha=0.3)

# 3. Order determination
ax3 = axes[1, 0]
ax3.scatter(time_data, ln_conc, color='blue', s=50, label='Data')
ax3.plot(time_data, slope_1st * time_data + intercept_1st, 'r--',
         label=f'Linear fit (R²={r2_1st:.3f})', linewidth=2)
ax3.set_xlabel('Time (min)')
ax3.set_ylabel('ln[A]')
ax3.set_title('First-Order Test: ln[A] vs Time', fontweight='bold')
ax3.legend()
ax3.grid(True, alpha=0.3)

# 4. Reaction progress
ax4 = axes[1, 1]
ax4.plot(reaction_data['Time (min)'], reaction_data['Measured [A]'], 'bo-',
         label='Measured', markersize=6)
ax4.axhline(y=0.5, color='red', linestyle='--', alpha=0.7, label='50% remaining')
ax4.set_xlabel('Time (min)')
ax4.set_ylabel('Concentration [A]')
ax4.set_title('Reaction Progress Monitoring', fontweight='bold')
ax4.legend()
ax4.grid(True, alpha=0.3)

plt.suptitle('Reaction Kinetics Dashboard', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig('/Users/jdiestra/Development/Projects/Antony/python-projects/05_industry_applications/chemical_industry/reaction_kinetics/kinetics_dashboard.png', dpi=100)
plt.close()

print("✓ Dashboard saved to kinetics_dashboard.png")

print("\n" + "=" * 60)
print("✓ Reaction Kinetics Analysis Complete!")
print("=" * 60)
