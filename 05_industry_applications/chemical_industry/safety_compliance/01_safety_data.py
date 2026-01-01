"""
Safety Data Analysis
====================
Tools for analyzing chemical safety data and compliance.
"""

import numpy as np
import pandas as pd
from datetime import datetime

# =============================================================================
# 1. SAFETY DATA SHEET (SDS) MANAGEMENT
# =============================================================================

print("=== Chemical Safety Data Analysis ===\n")
print("=" * 60)
print("SAFETY DATA SHEET MANAGEMENT")
print("=" * 60)


class ChemicalSDS:
    """Represents a Safety Data Sheet for a chemical."""

    def __init__(self, name, cas_number):
        self.name = name
        self.cas_number = cas_number
        self.hazards = []
        self.ghs_codes = []
        self.exposure_limits = {}
        self.ppe_required = []
        self.first_aid = {}
        self.storage = {}

    def add_hazard(self, hazard_class, category, statement):
        """Add a hazard classification."""
        self.hazards.append({
            'class': hazard_class,
            'category': category,
            'statement': statement
        })

    def add_ghs_code(self, code, description):
        """Add GHS hazard code."""
        self.ghs_codes.append({'code': code, 'description': description})

    def set_exposure_limits(self, twa=None, stel=None, ceiling=None):
        """Set occupational exposure limits (ppm or mg/m³)."""
        if twa:
            self.exposure_limits['TWA'] = twa
        if stel:
            self.exposure_limits['STEL'] = stel
        if ceiling:
            self.exposure_limits['Ceiling'] = ceiling

    def display(self):
        """Display SDS summary."""
        print(f"\n{'='*60}")
        print(f"SAFETY DATA SHEET: {self.name}")
        print(f"{'='*60}")
        print(f"CAS Number: {self.cas_number}")

        if self.hazards:
            print(f"\nHazard Classification:")
            for h in self.hazards:
                print(f"  • {h['class']} - Category {h['category']}")
                print(f"    {h['statement']}")

        if self.ghs_codes:
            print(f"\nGHS Codes:")
            for g in self.ghs_codes:
                print(f"  {g['code']}: {g['description']}")

        if self.exposure_limits:
            print(f"\nExposure Limits:")
            for limit, value in self.exposure_limits.items():
                print(f"  {limit}: {value}")


# Create sample SDS entries
print("Creating Safety Data Sheets...")

# Sodium Hydroxide
naoh = ChemicalSDS("Sodium Hydroxide", "1310-73-2")
naoh.add_hazard("Corrosive to Metals", 1, "May be corrosive to metals")
naoh.add_hazard("Skin Corrosion", "1A", "Causes severe skin burns and eye damage")
naoh.add_ghs_code("H290", "May be corrosive to metals")
naoh.add_ghs_code("H314", "Causes severe skin burns and eye damage")
naoh.set_exposure_limits(twa="2 mg/m³", ceiling="2 mg/m³")
naoh.ppe_required = ["Chemical goggles", "Face shield", "Chemical gloves", "Apron"]

# Isopropyl Alcohol
ipa = ChemicalSDS("Isopropyl Alcohol", "67-63-0")
ipa.add_hazard("Flammable Liquid", 2, "Highly flammable liquid and vapor")
ipa.add_hazard("Eye Irritation", "2A", "Causes serious eye irritation")
ipa.add_ghs_code("H225", "Highly flammable liquid and vapor")
ipa.add_ghs_code("H319", "Causes serious eye irritation")
ipa.set_exposure_limits(twa="400 ppm", stel="500 ppm")
ipa.ppe_required = ["Safety glasses", "Gloves"]

naoh.display()
ipa.display()

# =============================================================================
# 2. HAZARD ASSESSMENT
# =============================================================================

print("\n" + "=" * 60)
print("HAZARD ASSESSMENT MATRIX")
print("=" * 60)

# Risk matrix: Severity × Probability
risk_matrix = pd.DataFrame({
    'Probability': ['Rare', 'Unlikely', 'Possible', 'Likely', 'Almost Certain'],
    'Negligible': [1, 2, 3, 4, 5],
    'Minor': [2, 4, 6, 8, 10],
    'Moderate': [3, 6, 9, 12, 15],
    'Major': [4, 8, 12, 16, 20],
    'Catastrophic': [5, 10, 15, 20, 25]
})
risk_matrix.set_index('Probability', inplace=True)

print("\nRisk Assessment Matrix:")
print(risk_matrix.to_string())


def get_risk_level(score):
    """Determine risk level from score."""
    if score <= 4:
        return "LOW", "Acceptable with monitoring"
    elif score <= 9:
        return "MEDIUM", "Controls required"
    elif score <= 16:
        return "HIGH", "Significant controls required"
    else:
        return "CRITICAL", "Immediate action required"


# Sample hazard assessment
hazards = [
    {"hazard": "Chemical splash - NaOH", "severity": "Major", "probability": "Possible"},
    {"hazard": "Fire - IPA storage", "severity": "Moderate", "probability": "Unlikely"},
    {"hazard": "Inhalation - vapors", "severity": "Minor", "probability": "Likely"},
    {"hazard": "Spill - large container", "severity": "Moderate", "probability": "Rare"},
]

print("\n\nHazard Assessment Results:")
print("-" * 70)
print(f"{'Hazard':<30} {'Severity':<12} {'Probability':<15} {'Score':>6} {'Level':<10}")
print("-" * 70)

for h in hazards:
    score = risk_matrix.loc[h['probability'], h['severity']]
    level, action = get_risk_level(score)
    print(f"{h['hazard']:<30} {h['severity']:<12} {h['probability']:<15} {score:>6} {level:<10}")

# =============================================================================
# 3. EXPOSURE MONITORING
# =============================================================================

print("\n" + "=" * 60)
print("EXPOSURE MONITORING")
print("=" * 60)

# Simulated exposure readings
np.random.seed(42)
n_readings = 20

exposure_data = pd.DataFrame({
    'Date': pd.date_range('2024-01-01', periods=n_readings, freq='D'),
    'Location': np.random.choice(['Area A', 'Area B', 'Area C'], n_readings),
    'IPA_ppm': np.random.normal(150, 50, n_readings),
    'NaOH_mg_m3': np.random.normal(0.5, 0.3, n_readings)
})

# Exposure limits
limits = {
    'IPA_ppm': {'TWA': 400, 'Action': 200},  # 50% of TWA
    'NaOH_mg_m3': {'TWA': 2, 'Action': 1}
}

print("\nExposure Monitoring Results:")
print(exposure_data.head(10).to_string(index=False))

# Check for exceedances
print("\n\nCompliance Check:")
for chemical, limit in limits.items():
    max_val = exposure_data[chemical].max()
    exceedances = exposure_data[exposure_data[chemical] > limit['TWA']]
    action_level = exposure_data[exposure_data[chemical] > limit['Action']]

    print(f"\n{chemical}:")
    print(f"  TWA Limit: {limit['TWA']}")
    print(f"  Max Reading: {max_val:.2f}")
    print(f"  TWA Exceedances: {len(exceedances)}")
    print(f"  Above Action Level: {len(action_level)}")

    if len(exceedances) > 0:
        print(f"  ⚠ WARNING: TWA limit exceeded!")

# =============================================================================
# 4. INCIDENT TRACKING
# =============================================================================

print("\n" + "=" * 60)
print("INCIDENT TRACKING")
print("=" * 60)

incidents = pd.DataFrame({
    'Date': ['2024-01-15', '2024-02-03', '2024-02-20', '2024-03-05', '2024-03-18'],
    'Type': ['Spill', 'Near Miss', 'First Aid', 'Spill', 'Near Miss'],
    'Chemical': ['NaOH', 'IPA', 'NaOH', 'Surfactant', 'IPA'],
    'Location': ['Mixing', 'Storage', 'Filling', 'Mixing', 'Lab'],
    'Severity': ['Minor', 'None', 'Minor', 'Moderate', 'None'],
    'Root Cause': ['Procedure', 'Equipment', 'Training', 'Equipment', 'Procedure']
})

print("\nIncident Log (YTD):")
print(incidents.to_string(index=False))

# Summary statistics
print("\n\nIncident Summary:")
print(f"  Total incidents: {len(incidents)}")
print(f"\nBy Type:")
print(incidents['Type'].value_counts().to_string())
print(f"\nBy Root Cause:")
print(incidents['Root Cause'].value_counts().to_string())

# Calculate incident rate
work_hours = 50000  # Total work hours YTD
incident_rate = (len(incidents) / work_hours) * 200000  # Per 200,000 hours
print(f"\nIncident Rate: {incident_rate:.2f} per 200,000 hours")

# =============================================================================
# 5. PPE COMPLIANCE
# =============================================================================

print("\n" + "=" * 60)
print("PPE COMPLIANCE AUDIT")
print("=" * 60)

# Audit results
ppe_audit = pd.DataFrame({
    'Area': ['Mixing', 'Filling', 'Storage', 'Lab', 'Packaging'],
    'Safety Glasses': [100, 95, 100, 100, 90],
    'Gloves': [98, 100, 95, 100, 85],
    'Face Shield': [90, 85, 100, 95, 70],
    'Apron': [95, 92, 100, 90, 60]
})

print("\nPPE Compliance Rates (%):")
print(ppe_audit.to_string(index=False))

# Calculate overall compliance
ppe_cols = ['Safety Glasses', 'Gloves', 'Face Shield', 'Apron']
ppe_audit['Overall'] = ppe_audit[ppe_cols].mean(axis=1)

# Identify areas needing improvement
threshold = 90
low_compliance = []
for _, row in ppe_audit.iterrows():
    for col in ppe_cols:
        if row[col] < threshold:
            low_compliance.append(f"  {row['Area']} - {col}: {row[col]}%")

if low_compliance:
    print(f"\n⚠ Areas Below {threshold}% Compliance:")
    for item in low_compliance:
        print(item)

# =============================================================================
# 6. CHEMICAL INVENTORY
# =============================================================================

print("\n" + "=" * 60)
print("CHEMICAL INVENTORY & STORAGE")
print("=" * 60)

inventory = pd.DataFrame({
    'Chemical': ['Sodium Hydroxide', 'Isopropyl Alcohol', 'Hydrochloric Acid',
                 'Surfactant SLES', 'Fragrance Oil', 'Citric Acid'],
    'Quantity (kg)': [500, 200, 100, 800, 50, 150],
    'Storage Class': ['Corrosive', 'Flammable', 'Corrosive', 'General', 'Flammable', 'General'],
    'Location': ['Corrosive Cabinet', 'Flammable Storage', 'Corrosive Cabinet',
                 'Warehouse', 'Flammable Storage', 'Warehouse'],
    'SDS Current': [True, True, False, True, True, True]
})

print("\nChemical Inventory:")
print(inventory.to_string(index=False))

# Check for expired SDS
expired_sds = inventory[inventory['SDS Current'] == False]
if len(expired_sds) > 0:
    print(f"\n⚠ SDS Update Required for:")
    for _, row in expired_sds.iterrows():
        print(f"  - {row['Chemical']}")

# Storage compatibility check
print("\nStorage Summary:")
storage_summary = inventory.groupby('Storage Class')['Quantity (kg)'].sum()
print(storage_summary.to_string())

# =============================================================================
# 7. COMPLIANCE DASHBOARD
# =============================================================================

print("\n" + "=" * 60)
print("SAFETY COMPLIANCE DASHBOARD")
print("=" * 60)

dashboard = f"""
╔══════════════════════════════════════════════════════════════╗
║              SAFETY COMPLIANCE SUMMARY                        ║
╠══════════════════════════════════════════════════════════════╣
║                                                               ║
║  Incident Rate:        {incident_rate:>6.2f} / 200k hours              ║
║  Days Since Incident:  {(datetime.now() - pd.to_datetime('2024-03-18')).days:>6} days                      ║
║  PPE Compliance:       {ppe_audit['Overall'].mean():>6.1f}%                         ║
║  SDS Compliance:       {inventory['SDS Current'].mean()*100:>6.1f}%                         ║
║                                                               ║
║  Exposure Monitoring:                                         ║
║    IPA - Max: {exposure_data['IPA_ppm'].max():>6.1f} ppm (Limit: 400 ppm)          ║
║    NaOH - Max: {exposure_data['NaOH_mg_m3'].max():>5.2f} mg/m³ (Limit: 2 mg/m³)      ║
║                                                               ║
║  Open Actions:  3                                             ║
║  Audits Due:    2                                             ║
║                                                               ║
╚══════════════════════════════════════════════════════════════╝
"""
print(dashboard)

print("\n" + "=" * 60)
print("✓ Safety Data Analysis Complete!")
print("=" * 60)
