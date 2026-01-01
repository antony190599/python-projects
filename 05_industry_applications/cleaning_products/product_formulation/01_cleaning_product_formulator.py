"""
Cleaning Product Formulator
===========================
Tools for developing and analyzing cleaning product formulations.
"""

import numpy as np
import pandas as pd

# =============================================================================
# 1. CLEANING PRODUCT DATABASE
# =============================================================================

print("=== Cleaning Product Components Database ===\n")

# Common cleaning product ingredients
INGREDIENTS_DB = {
    # Surfactants (cleaning agents)
    "SLES (Sodium Laureth Sulfate)": {
        "category": "Surfactant",
        "function": "Primary cleaner, foam generator",
        "typical_range": (5, 15),
        "cost_per_kg": 2.50,
        "hazard_class": "Irritant"
    },
    "LAS (Linear Alkylbenzene Sulfonate)": {
        "category": "Surfactant",
        "function": "Degreaser, industrial cleaner",
        "typical_range": (3, 12),
        "cost_per_kg": 2.20,
        "hazard_class": "Irritant"
    },
    "CAPB (Cocamidopropyl Betaine)": {
        "category": "Surfactant",
        "function": "Foam booster, mildness",
        "typical_range": (2, 6),
        "cost_per_kg": 3.50,
        "hazard_class": "Low"
    },

    # Builders and Boosters
    "Sodium Carbonate": {
        "category": "Builder",
        "function": "Water softener, pH buffer",
        "typical_range": (2, 10),
        "cost_per_kg": 0.50,
        "hazard_class": "Irritant"
    },
    "Sodium Tripolyphosphate": {
        "category": "Builder",
        "function": "Water softener, sequestrant",
        "typical_range": (5, 20),
        "cost_per_kg": 1.20,
        "hazard_class": "Low"
    },
    "Citric Acid": {
        "category": "Builder",
        "function": "Descaler, pH adjuster",
        "typical_range": (1, 5),
        "cost_per_kg": 3.00,
        "hazard_class": "Low"
    },

    # Solvents
    "Isopropyl Alcohol": {
        "category": "Solvent",
        "function": "Grease cutter, quick drying",
        "typical_range": (1, 10),
        "cost_per_kg": 2.00,
        "hazard_class": "Flammable"
    },
    "Glycol Ether": {
        "category": "Solvent",
        "function": "Grease solvent, coupling agent",
        "typical_range": (1, 5),
        "cost_per_kg": 3.50,
        "hazard_class": "Irritant"
    },

    # Alkalis
    "Sodium Hydroxide": {
        "category": "Alkali",
        "function": "Degreaser, saponifier",
        "typical_range": (0.5, 5),
        "cost_per_kg": 0.80,
        "hazard_class": "Corrosive"
    },
    "Ammonia": {
        "category": "Alkali",
        "function": "Grease cutter, glass cleaner",
        "typical_range": (0.5, 3),
        "cost_per_kg": 0.60,
        "hazard_class": "Toxic"
    },

    # Additives
    "Fragrance": {
        "category": "Additive",
        "function": "Odor masking, consumer appeal",
        "typical_range": (0.1, 1.0),
        "cost_per_kg": 15.00,
        "hazard_class": "Sensitizer"
    },
    "Colorant": {
        "category": "Additive",
        "function": "Product identification",
        "typical_range": (0.01, 0.1),
        "cost_per_kg": 20.00,
        "hazard_class": "Low"
    },
    "Preservative": {
        "category": "Additive",
        "function": "Microbial protection",
        "typical_range": (0.1, 0.5),
        "cost_per_kg": 8.00,
        "hazard_class": "Irritant"
    },
    "Thickener": {
        "category": "Additive",
        "function": "Viscosity control",
        "typical_range": (0.5, 2.0),
        "cost_per_kg": 5.00,
        "hazard_class": "Low"
    },

    # Base
    "Deionized Water": {
        "category": "Base",
        "function": "Carrier, diluent",
        "typical_range": (50, 95),
        "cost_per_kg": 0.05,
        "hazard_class": "None"
    }
}

# Display database
print("Available Ingredients:")
print("-" * 80)
for name, data in sorted(INGREDIENTS_DB.items(), key=lambda x: x[1]['category']):
    range_str = f"{data['typical_range'][0]}-{data['typical_range'][1]}%"
    print(f"{name:<35} {data['category']:<12} {range_str:<10} ${data['cost_per_kg']:.2f}/kg")

# =============================================================================
# 2. PRODUCT TYPE TEMPLATES
# =============================================================================

print("\n\n=== Product Templates ===\n")

PRODUCT_TEMPLATES = {
    "All-Purpose Cleaner": {
        "base": "Deionized Water",
        "base_range": (80, 90),
        "required": ["SLES (Sodium Laureth Sulfate)", "Sodium Carbonate"],
        "optional": ["CAPB (Cocamidopropyl Betaine)", "Fragrance", "Colorant", "Preservative"],
        "target_ph": (9, 10),
        "target_viscosity": (10, 100)  # cP
    },
    "Glass Cleaner": {
        "base": "Deionized Water",
        "base_range": (85, 95),
        "required": ["Isopropyl Alcohol", "Ammonia"],
        "optional": ["SLES (Sodium Laureth Sulfate)", "Colorant"],
        "target_ph": (9.5, 11),
        "target_viscosity": (1, 10)
    },
    "Degreaser": {
        "base": "Deionized Water",
        "base_range": (60, 80),
        "required": ["LAS (Linear Alkylbenzene Sulfonate)", "Sodium Hydroxide", "Glycol Ether"],
        "optional": ["Sodium Carbonate", "Fragrance"],
        "target_ph": (11, 13),
        "target_viscosity": (10, 50)
    },
    "Bathroom Cleaner": {
        "base": "Deionized Water",
        "base_range": (75, 85),
        "required": ["SLES (Sodium Laureth Sulfate)", "Citric Acid"],
        "optional": ["Thickener", "Fragrance", "Colorant", "Preservative"],
        "target_ph": (2, 4),
        "target_viscosity": (50, 200)
    },
    "Floor Cleaner": {
        "base": "Deionized Water",
        "base_range": (85, 92),
        "required": ["SLES (Sodium Laureth Sulfate)", "Sodium Tripolyphosphate"],
        "optional": ["CAPB (Cocamidopropyl Betaine)", "Fragrance", "Colorant"],
        "target_ph": (7, 9),
        "target_viscosity": (10, 50)
    }
}

for product_type, template in PRODUCT_TEMPLATES.items():
    print(f"\n{product_type}:")
    print(f"  Target pH: {template['target_ph'][0]} - {template['target_ph'][1]}")
    print(f"  Required: {', '.join(template['required'])}")

# =============================================================================
# 3. FORMULATION BUILDER
# =============================================================================

print("\n\n=== Formulation Builder ===\n")


class CleaningProductFormulator:
    """Build and analyze cleaning product formulations."""

    def __init__(self, product_type):
        if product_type not in PRODUCT_TEMPLATES:
            raise ValueError(f"Unknown product type: {product_type}")
        self.product_type = product_type
        self.template = PRODUCT_TEMPLATES[product_type]
        self.ingredients = {}

    def add_ingredient(self, name, percentage):
        """Add an ingredient to the formulation."""
        if name not in INGREDIENTS_DB:
            print(f"Warning: {name} not in database")
        self.ingredients[name] = percentage

    def auto_formulate(self, premium=False):
        """Auto-generate a formulation based on template."""
        self.ingredients = {}

        # Add water to middle of range
        base_range = self.template["base_range"]
        water_pct = (base_range[0] + base_range[1]) / 2

        # Add required ingredients at typical levels
        used = 0
        for ing in self.template["required"]:
            if ing in INGREDIENTS_DB:
                data = INGREDIENTS_DB[ing]
                typical = (data["typical_range"][0] + data["typical_range"][1]) / 2
                self.ingredients[ing] = typical
                used += typical

        # Add optional ingredients for premium
        if premium:
            for ing in self.template["optional"]:
                if ing in INGREDIENTS_DB:
                    data = INGREDIENTS_DB[ing]
                    typical = (data["typical_range"][0] + data["typical_range"][1]) / 2
                    self.ingredients[ing] = typical
                    used += typical

        # Fill remainder with water
        self.ingredients["Deionized Water"] = 100 - used

        return self.ingredients

    def validate(self):
        """Validate the formulation."""
        issues = []

        # Check total
        total = sum(self.ingredients.values())
        if abs(total - 100) > 0.1:
            issues.append(f"Total is {total:.2f}%, not 100%")

        # Check required ingredients
        for ing in self.template["required"]:
            if ing not in self.ingredients or self.ingredients[ing] == 0:
                issues.append(f"Missing required ingredient: {ing}")

        # Check ranges
        for ing, pct in self.ingredients.items():
            if ing in INGREDIENTS_DB:
                min_pct, max_pct = INGREDIENTS_DB[ing]["typical_range"]
                if pct < min_pct * 0.5 or pct > max_pct * 1.5:
                    issues.append(f"{ing}: {pct:.1f}% outside typical range ({min_pct}-{max_pct}%)")

        return len(issues) == 0, issues

    def calculate_cost(self):
        """Calculate formulation cost per kg."""
        cost = 0
        for ing, pct in self.ingredients.items():
            if ing in INGREDIENTS_DB:
                cost += INGREDIENTS_DB[ing]["cost_per_kg"] * pct / 100
        return cost

    def safety_assessment(self):
        """Assess safety profile of formulation."""
        hazards = []
        for ing, pct in self.ingredients.items():
            if ing in INGREDIENTS_DB:
                hazard = INGREDIENTS_DB[ing]["hazard_class"]
                if hazard not in ["None", "Low"] and pct > 1:
                    hazards.append((ing, hazard, pct))
        return sorted(hazards, key=lambda x: x[2], reverse=True)

    def display(self):
        """Display formulation summary."""
        print(f"\n{'=' * 60}")
        print(f"FORMULATION: {self.product_type}")
        print(f"{'=' * 60}")

        valid, issues = self.validate()
        cost = self.calculate_cost()
        hazards = self.safety_assessment()

        print(f"\n{'Ingredient':<35} {'%':>8} {'$/kg':>8} {'Cost':>8}")
        print("-" * 60)

        total_pct = 0
        for ing, pct in sorted(self.ingredients.items(),
                               key=lambda x: x[1], reverse=True):
            if pct > 0:
                ing_cost = INGREDIENTS_DB.get(ing, {"cost_per_kg": 0})["cost_per_kg"]
                contrib = ing_cost * pct / 100
                print(f"{ing:<35} {pct:>7.2f}% ${ing_cost:>6.2f} ${contrib:>6.3f}")
                total_pct += pct

        print("-" * 60)
        print(f"{'TOTAL':<35} {total_pct:>7.2f}% {'':<9} ${cost:>6.3f}/kg")

        print(f"\nValidation: {'PASS' if valid else 'FAIL'}")
        if not valid:
            for issue in issues:
                print(f"  - {issue}")

        if hazards:
            print(f"\nSafety Considerations:")
            for ing, hazard, pct in hazards:
                print(f"  - {ing}: {hazard} ({pct:.1f}%)")


# Create an all-purpose cleaner
print("\nCreating All-Purpose Cleaner...")
formulator = CleaningProductFormulator("All-Purpose Cleaner")
formulator.auto_formulate(premium=True)
formulator.display()

# Create a degreaser
print("\n\nCreating Industrial Degreaser...")
degreaser = CleaningProductFormulator("Degreaser")
degreaser.auto_formulate(premium=False)
degreaser.display()

# =============================================================================
# 4. EFFICACY TESTING FRAMEWORK
# =============================================================================

print("\n\n=== Efficacy Testing Framework ===\n")


def simulate_cleaning_test(formulation, soil_type, conditions):
    """
    Simulate cleaning efficacy test.
    Returns percentage of soil removed.
    """
    # Base efficacy from surfactant content
    surfactant_content = sum(
        pct for ing, pct in formulation.items()
        if ing in INGREDIENTS_DB and INGREDIENTS_DB[ing]["category"] == "Surfactant"
    )

    # Soil type factors
    soil_factors = {
        "grease": 0.8,
        "soap_scum": 0.9,
        "hard_water": 0.7,
        "general_dirt": 1.0
    }

    # Temperature factor
    temp_factor = 0.8 + (conditions.get("temperature", 20) - 20) * 0.01

    # Contact time factor
    time_factor = min(1.0, conditions.get("contact_time", 5) / 10)

    # Calculate efficacy
    base_efficacy = min(100, surfactant_content * 8)  # 8% per % surfactant
    efficacy = base_efficacy * soil_factors.get(soil_type, 0.9) * temp_factor * time_factor

    # Add some randomness
    np.random.seed(42)
    efficacy += np.random.normal(0, 3)

    return max(0, min(100, efficacy))


# Test the all-purpose cleaner
print("Efficacy Testing: All-Purpose Cleaner")
print("-" * 50)

soil_types = ["grease", "soap_scum", "hard_water", "general_dirt"]
for soil in soil_types:
    efficacy = simulate_cleaning_test(
        formulator.ingredients,
        soil,
        {"temperature": 25, "contact_time": 5}
    )
    status = "PASS" if efficacy >= 80 else "MARGINAL" if efficacy >= 60 else "FAIL"
    print(f"  {soil:<15}: {efficacy:>5.1f}% soil removal [{status}]")

# =============================================================================
# 5. COST COMPARISON
# =============================================================================

print("\n\n=== Product Cost Comparison ===\n")

products = []
for product_type in PRODUCT_TEMPLATES:
    form = CleaningProductFormulator(product_type)

    # Standard version
    form.auto_formulate(premium=False)
    std_cost = form.calculate_cost()

    # Premium version
    form.auto_formulate(premium=True)
    prem_cost = form.calculate_cost()

    products.append({
        "Product": product_type,
        "Standard Cost": std_cost,
        "Premium Cost": prem_cost,
        "Difference": prem_cost - std_cost
    })

df = pd.DataFrame(products)
print(df.to_string(index=False))

print("\n\n✓ Cleaning Product Formulator Complete!")
