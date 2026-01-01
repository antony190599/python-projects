"""
Chemical Batch Analysis System
==============================
Complete system for analyzing chemical production batches.
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime, timedelta

# =============================================================================
# 1. BATCH DATA STRUCTURE
# =============================================================================

print("=== Chemical Batch Analysis System ===\n")


class ChemicalBatch:
    """Represents a chemical production batch."""

    def __init__(self, batch_id, product, formulation):
        self.batch_id = batch_id
        self.product = product
        self.formulation = formulation
        self.production_date = None
        self.quantity = 0
        self.measurements = {}
        self.specifications = {}
        self.status = "Created"

    def set_production_details(self, date, quantity):
        """Set production date and quantity."""
        self.production_date = date
        self.quantity = quantity
        self.status = "Produced"

    def add_measurement(self, parameter, value, unit=""):
        """Add a quality measurement."""
        self.measurements[parameter] = {
            "value": value,
            "unit": unit,
            "timestamp": datetime.now()
        }

    def set_specifications(self, specs):
        """Set quality specifications: {parameter: (min, max, target)}"""
        self.specifications = specs

    def evaluate_quality(self):
        """Evaluate batch against specifications."""
        results = {}
        all_pass = True

        for param, spec in self.specifications.items():
            if param in self.measurements:
                value = self.measurements[param]["value"]
                min_val, max_val, target = spec

                in_spec = min_val <= value <= max_val
                deviation = value - target

                results[param] = {
                    "value": value,
                    "min": min_val,
                    "max": max_val,
                    "target": target,
                    "in_spec": in_spec,
                    "deviation": deviation
                }

                if not in_spec:
                    all_pass = False

        self.status = "Approved" if all_pass else "Rejected"
        return all_pass, results

    def generate_coa(self):
        """Generate Certificate of Analysis."""
        _, results = self.evaluate_quality()

        coa = f"""
╔══════════════════════════════════════════════════════════════════╗
║                    CERTIFICATE OF ANALYSIS                        ║
╠══════════════════════════════════════════════════════════════════╣
║  Batch ID:     {self.batch_id:<50} ║
║  Product:      {self.product:<50} ║
║  Date:         {self.production_date.strftime('%Y-%m-%d') if self.production_date else 'N/A':<50} ║
║  Quantity:     {self.quantity:,.0f} kg{' '*44} ║
║  Status:       {self.status:<50} ║
╠══════════════════════════════════════════════════════════════════╣
║  QUALITY PARAMETERS                                               ║
╠══════════════════════════════════════════════════════════════════╣"""

        for param, data in results.items():
            status = "PASS" if data["in_spec"] else "FAIL"
            line = f"║  {param:<15} {data['value']:>8.2f}  [{data['min']:.1f}-{data['max']:.1f}]  {status:<4}"
            coa += f"\n{line:<68}║"

        coa += f"""
╚══════════════════════════════════════════════════════════════════╝
"""
        return coa


# =============================================================================
# 2. BATCH MANAGEMENT SYSTEM
# =============================================================================

class BatchManagementSystem:
    """Manages multiple chemical batches."""

    def __init__(self):
        self.batches = {}
        self.specifications = {}

    def add_product_specs(self, product, specs):
        """Add specifications for a product."""
        self.specifications[product] = specs

    def create_batch(self, batch_id, product, formulation):
        """Create a new batch."""
        batch = ChemicalBatch(batch_id, product, formulation)
        if product in self.specifications:
            batch.set_specifications(self.specifications[product])
        self.batches[batch_id] = batch
        return batch

    def get_batch(self, batch_id):
        """Get a batch by ID."""
        return self.batches.get(batch_id)

    def get_batch_summary(self):
        """Get summary of all batches."""
        summary = []
        for batch_id, batch in self.batches.items():
            summary.append({
                "batch_id": batch_id,
                "product": batch.product,
                "date": batch.production_date,
                "quantity": batch.quantity,
                "status": batch.status
            })
        return pd.DataFrame(summary)

    def get_quality_report(self):
        """Get quality metrics across all batches."""
        total = len(self.batches)
        approved = sum(1 for b in self.batches.values() if b.status == "Approved")
        rejected = sum(1 for b in self.batches.values() if b.status == "Rejected")
        pending = total - approved - rejected

        return {
            "total_batches": total,
            "approved": approved,
            "rejected": rejected,
            "pending": pending,
            "approval_rate": approved / total * 100 if total > 0 else 0
        }


# =============================================================================
# 3. DEMO: CREATE AND ANALYZE BATCHES
# =============================================================================

print("Creating Batch Management System...")

bms = BatchManagementSystem()

# Define product specifications
bms.add_product_specs("Industrial Degreaser", {
    "pH": (11.0, 13.0, 12.0),
    "Concentration": (24.0, 26.0, 25.0),
    "Viscosity": (100, 200, 150),
    "Specific Gravity": (1.02, 1.08, 1.05)
})

bms.add_product_specs("All-Purpose Cleaner", {
    "pH": (9.0, 10.0, 9.5),
    "Concentration": (8.0, 12.0, 10.0),
    "Viscosity": (20, 50, 35),
    "Specific Gravity": (1.00, 1.04, 1.02)
})

# Generate sample batches
np.random.seed(42)
n_batches = 20

formulation = {"Water": 80, "Surfactant": 10, "Alkali": 5, "Other": 5}
products = ["Industrial Degreaser", "All-Purpose Cleaner"]

for i in range(1, n_batches + 1):
    batch_id = f"CHEM-2024-{i:04d}"
    product = np.random.choice(products)
    batch = bms.create_batch(batch_id, product, formulation)

    # Set production details
    date = datetime(2024, 1, 1) + timedelta(days=np.random.randint(0, 90))
    quantity = np.random.randint(500, 2000)
    batch.set_production_details(date, quantity)

    # Add measurements (with some variability)
    specs = bms.specifications[product]
    for param, (min_v, max_v, target) in specs.items():
        # Most measurements close to target, some out of spec
        if np.random.random() < 0.85:
            value = target + np.random.normal(0, (max_v - min_v) / 6)
        else:
            value = target + np.random.normal(0, (max_v - min_v) / 2)
        batch.add_measurement(param, value)

    # Evaluate
    batch.evaluate_quality()

print(f"Created {n_batches} batches")

# =============================================================================
# 4. BATCH SUMMARY REPORT
# =============================================================================

print("\n" + "=" * 60)
print("BATCH SUMMARY REPORT")
print("=" * 60)

summary = bms.get_batch_summary()
print(f"\nTotal Batches: {len(summary)}")

# By product
print("\nBy Product:")
for product in products:
    product_batches = summary[summary['product'] == product]
    approved = len(product_batches[product_batches['status'] == 'Approved'])
    total = len(product_batches)
    print(f"  {product}: {approved}/{total} approved ({approved/total*100:.1f}%)")

# By status
print("\nBy Status:")
status_counts = summary['status'].value_counts()
for status, count in status_counts.items():
    print(f"  {status}: {count}")

# Quality metrics
quality = bms.get_quality_report()
print(f"\nOverall Approval Rate: {quality['approval_rate']:.1f}%")

# =============================================================================
# 5. STATISTICAL ANALYSIS
# =============================================================================

print("\n" + "=" * 60)
print("STATISTICAL QUALITY ANALYSIS")
print("=" * 60)

# Collect all measurements
measurements_data = []
for batch_id, batch in bms.batches.items():
    for param, data in batch.measurements.items():
        measurements_data.append({
            "batch_id": batch_id,
            "product": batch.product,
            "parameter": param,
            "value": data["value"],
            "status": batch.status
        })

mdf = pd.DataFrame(measurements_data)

# Statistics by product and parameter
print("\nMeasurement Statistics:")
print("-" * 70)

for product in products:
    print(f"\n{product}:")
    product_data = mdf[mdf['product'] == product]

    for param in mdf['parameter'].unique():
        param_data = product_data[product_data['parameter'] == param]['value']
        specs = bms.specifications[product][param]

        print(f"  {param}:")
        print(f"    Mean: {param_data.mean():.2f} (Target: {specs[2]:.1f})")
        print(f"    Std:  {param_data.std():.2f}")
        print(f"    Range: {param_data.min():.2f} - {param_data.max():.2f}")

        # Calculate Cpk
        mean = param_data.mean()
        std = param_data.std()
        lsl, usl, target = specs
        if std > 0:
            cpu = (usl - mean) / (3 * std)
            cpl = (mean - lsl) / (3 * std)
            cpk = min(cpu, cpl)
            print(f"    Cpk:  {cpk:.2f} {'(Capable)' if cpk >= 1.33 else '(Needs Improvement)'}")

# =============================================================================
# 6. TREND ANALYSIS
# =============================================================================

print("\n" + "=" * 60)
print("TREND ANALYSIS")
print("=" * 60)

# Group by week
summary['week'] = summary['date'].dt.isocalendar().week

weekly_quality = summary.groupby('week').apply(
    lambda x: (x['status'] == 'Approved').sum() / len(x) * 100
)

print("\nWeekly Approval Rate:")
for week, rate in weekly_quality.items():
    bar = "█" * int(rate / 5)
    print(f"  Week {week}: {rate:5.1f}% {bar}")

# =============================================================================
# 7. GENERATE VISUALIZATIONS
# =============================================================================

print("\n" + "=" * 60)
print("GENERATING VISUALIZATIONS...")
print("=" * 60)

fig, axes = plt.subplots(2, 3, figsize=(15, 10))

# 1. Approval rate by product
ax1 = axes[0, 0]
product_approval = summary.groupby('product')['status'].apply(
    lambda x: (x == 'Approved').sum() / len(x) * 100
)
colors = ['green' if r >= 90 else 'orange' if r >= 80 else 'red' for r in product_approval]
ax1.bar(product_approval.index, product_approval.values, color=colors, alpha=0.7)
ax1.axhline(y=90, color='red', linestyle='--', label='Target: 90%')
ax1.set_title('Approval Rate by Product', fontweight='bold')
ax1.set_ylabel('Approval Rate (%)')
ax1.legend()
ax1.tick_params(axis='x', rotation=15)

# 2. Measurement distribution for pH
ax2 = axes[0, 1]
for product in products:
    ph_data = mdf[(mdf['product'] == product) & (mdf['parameter'] == 'pH')]['value']
    ax2.hist(ph_data, bins=15, alpha=0.5, label=product)
specs = bms.specifications['Industrial Degreaser']['pH']
ax2.axvline(x=specs[0], color='red', linestyle='--', alpha=0.7)
ax2.axvline(x=specs[1], color='red', linestyle='--', alpha=0.7)
ax2.set_title('pH Distribution by Product', fontweight='bold')
ax2.set_xlabel('pH')
ax2.legend()

# 3. Weekly trend
ax3 = axes[0, 2]
ax3.plot(weekly_quality.index, weekly_quality.values, 'bo-', markersize=8, linewidth=2)
ax3.axhline(y=90, color='red', linestyle='--', label='Target: 90%')
ax3.fill_between(weekly_quality.index, weekly_quality.values, alpha=0.3)
ax3.set_title('Weekly Approval Rate Trend', fontweight='bold')
ax3.set_xlabel('Week')
ax3.set_ylabel('Approval Rate (%)')
ax3.legend()

# 4. Status distribution (pie)
ax4 = axes[1, 0]
status_counts = summary['status'].value_counts()
colors = {'Approved': 'green', 'Rejected': 'red', 'Pending': 'orange'}
ax4.pie(status_counts.values, labels=status_counts.index,
        colors=[colors.get(s, 'gray') for s in status_counts.index],
        autopct='%1.1f%%', startangle=90)
ax4.set_title('Batch Status Distribution', fontweight='bold')

# 5. Production quantity timeline
ax5 = axes[1, 1]
summary_sorted = summary.sort_values('date')
ax5.bar(range(len(summary_sorted)), summary_sorted['quantity'],
        color=['green' if s == 'Approved' else 'red' for s in summary_sorted['status']],
        alpha=0.7)
ax5.set_title('Batch Quantities by Status', fontweight='bold')
ax5.set_xlabel('Batch Index')
ax5.set_ylabel('Quantity (kg)')

# 6. Parameter comparison
ax6 = axes[1, 2]
param = 'Concentration'
for product in products:
    conc_data = mdf[(mdf['product'] == product) & (mdf['parameter'] == param)]
    ax6.boxplot([conc_data['value'].values],
                positions=[products.index(product)],
                widths=0.6,
                patch_artist=True)
ax6.set_xticks(range(len(products)))
ax6.set_xticklabels(products, rotation=15)
ax6.set_title(f'{param} by Product', fontweight='bold')
ax6.set_ylabel(param)

plt.suptitle('Chemical Batch Analysis Dashboard', fontsize=14, fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig('/Users/jdiestra/Development/Projects/Antony/python-projects/06_projects/chemical_batch_analysis/batch_analysis_dashboard.png',
            dpi=150, bbox_inches='tight')
plt.close()

print("✓ Dashboard saved to batch_analysis_dashboard.png")

# =============================================================================
# 8. SAMPLE CERTIFICATE OF ANALYSIS
# =============================================================================

print("\n" + "=" * 60)
print("SAMPLE CERTIFICATE OF ANALYSIS")
print("=" * 60)

# Get first approved batch
for batch_id, batch in bms.batches.items():
    if batch.status == "Approved":
        print(batch.generate_coa())
        break

print("\n✓ Chemical Batch Analysis System Complete!")
