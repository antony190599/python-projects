"""
NumPy Linear Algebra: Matrix Operations
=======================================
Matrix operations for production planning and optimization.
"""

import numpy as np

# =============================================================================
# 1. MATRIX BASICS
# =============================================================================

print("=== Matrix Basics ===\n")

# Creating matrices
A = np.array([[1, 2, 3],
              [4, 5, 6],
              [7, 8, 9]])

B = np.array([[9, 8, 7],
              [6, 5, 4],
              [3, 2, 1]])

print(f"Matrix A:\n{A}")
print(f"\nMatrix B:\n{B}")

# Matrix properties
print(f"\nShape: {A.shape}")
print(f"Dimensions: {A.ndim}")
print(f"Trace (sum of diagonal): {np.trace(A)}")

# =============================================================================
# 2. MATRIX ARITHMETIC
# =============================================================================

print("\n=== Matrix Arithmetic ===\n")

# Element-wise operations
print(f"A + B:\n{A + B}\n")
print(f"A - B:\n{A - B}\n")
print(f"A * B (element-wise):\n{A * B}\n")

# Scalar operations
print(f"A * 2:\n{A * 2}\n")
print(f"A + 10:\n{A + 10}\n")

# =============================================================================
# 3. MATRIX MULTIPLICATION
# =============================================================================

print("\n=== Matrix Multiplication ===\n")

# Matrix multiplication (dot product)
C = np.dot(A, B)
print(f"A @ B (or np.dot(A, B)):\n{C}\n")

# Using @ operator
D = A @ B
print(f"Same result with @:\n{D}\n")

# Vector dot product
v1 = np.array([1, 2, 3])
v2 = np.array([4, 5, 6])
dot_product = np.dot(v1, v2)
print(f"v1 · v2 = {dot_product}")

# =============================================================================
# 4. TRANSPOSE AND INVERSE
# =============================================================================

print("\n=== Transpose and Inverse ===\n")

M = np.array([[1, 2],
              [3, 4]])

print(f"Matrix M:\n{M}")
print(f"\nTranspose M.T:\n{M.T}")

# Inverse
M_inv = np.linalg.inv(M)
print(f"\nInverse of M:\n{M_inv}")

# Verify: M @ M_inv = Identity
identity = M @ M_inv
print(f"\nM @ M_inv (should be identity):\n{np.round(identity, 10)}")

# =============================================================================
# 5. SOLVING LINEAR EQUATIONS
# =============================================================================

print("\n=== Solving Linear Equations ===\n")

# System of equations:
# 2x + 3y = 8
# 4x + 5y = 14

# In matrix form: Ax = b
A = np.array([[2, 3],
              [4, 5]])
b = np.array([8, 14])

# Solve using np.linalg.solve (preferred)
x = np.linalg.solve(A, b)
print(f"Coefficients A:\n{A}")
print(f"Constants b: {b}")
print(f"\nSolution: x = {x[0]:.2f}, y = {x[1]:.2f}")

# Verify
print(f"Verification: A @ x = {A @ x}")

# =============================================================================
# 6. EIGENVALUES AND EIGENVECTORS
# =============================================================================

print("\n=== Eigenvalues and Eigenvectors ===\n")

M = np.array([[4, 2],
              [1, 3]])

eigenvalues, eigenvectors = np.linalg.eig(M)

print(f"Matrix M:\n{M}")
print(f"\nEigenvalues: {eigenvalues}")
print(f"\nEigenvectors:\n{eigenvectors}")

# =============================================================================
# 7. DETERMINANT AND RANK
# =============================================================================

print("\n=== Determinant and Rank ===\n")

M1 = np.array([[1, 2],
               [3, 4]])

M2 = np.array([[1, 2],
               [2, 4]])  # Rows are linearly dependent

print(f"Matrix M1:\n{M1}")
print(f"Determinant: {np.linalg.det(M1):.2f}")
print(f"Rank: {np.linalg.matrix_rank(M1)}")

print(f"\nMatrix M2 (singular):\n{M2}")
print(f"Determinant: {np.linalg.det(M2):.2f}")
print(f"Rank: {np.linalg.matrix_rank(M2)}")

# =============================================================================
# 8. PRACTICAL EXAMPLE: MATERIAL BALANCE
# =============================================================================

print("\n=== Material Balance Example ===\n")

# Production planning: How much of each raw material needed?
#
# Product A requires: 2kg Raw1, 3kg Raw2, 1kg Raw3
# Product B requires: 1kg Raw1, 2kg Raw2, 2kg Raw3
# Product C requires: 3kg Raw1, 1kg Raw2, 2kg Raw3
#
# Need to produce: 100 units A, 150 units B, 80 units C

# Requirements matrix (rows=raw materials, cols=products)
requirements = np.array([
    [2, 1, 3],  # Raw1 per unit of A, B, C
    [3, 2, 1],  # Raw2 per unit of A, B, C
    [1, 2, 2]   # Raw3 per unit of A, B, C
])

# Production quantities
production = np.array([100, 150, 80])

# Calculate raw material needs
raw_materials = requirements @ production

print("Requirements matrix (kg per unit):")
print(f"        Product A  Product B  Product C")
for i, name in enumerate(["Raw 1", "Raw 2", "Raw 3"]):
    print(f"{name}:     {requirements[i]}")

print(f"\nProduction plan: A={production[0]}, B={production[1]}, C={production[2]}")
print(f"\nRaw material requirements:")
print(f"  Raw 1: {raw_materials[0]} kg")
print(f"  Raw 2: {raw_materials[1]} kg")
print(f"  Raw 3: {raw_materials[2]} kg")

# =============================================================================
# 9. PRACTICAL EXAMPLE: BLENDING OPTIMIZATION
# =============================================================================

print("\n=== Blending Example ===\n")

# Problem: Blend chemicals to achieve target concentration
#
# Chemical A: 40% active ingredient
# Chemical B: 25% active ingredient
# Chemical C: 15% active ingredient
#
# Target: 100L of 30% solution
# Constraint: Use exactly 100L total

# This is solving: concentration equations
# 0.40*a + 0.25*b + 0.15*c = 30  (target concentration)
# a + b + c = 100                 (total volume)
# Let's add: a = 2*c              (constraint for unique solution)

A = np.array([
    [0.40, 0.25, 0.15],  # Concentration equation
    [1, 1, 1],           # Total volume
    [1, 0, -2]           # a = 2c constraint
])

b = np.array([30, 100, 0])

solution = np.linalg.solve(A, b)

print("Blending Problem:")
print("Target: 100L of 30% solution")
print("\nChemical concentrations:")
print("  A: 40%, B: 25%, C: 15%")

print(f"\nBlend recipe:")
print(f"  Chemical A: {solution[0]:.2f} L")
print(f"  Chemical B: {solution[1]:.2f} L")
print(f"  Chemical C: {solution[2]:.2f} L")

# Verify
total_volume = sum(solution)
final_concentration = (0.40*solution[0] + 0.25*solution[1] + 0.15*solution[2])
print(f"\nVerification:")
print(f"  Total volume: {total_volume:.2f} L")
print(f"  Final concentration: {final_concentration:.2f}%")

# =============================================================================
# 10. EXERCISES
# =============================================================================

"""
Exercise 1: Production Matrix
3 products, 4 raw materials
Given: requirements matrix and available raw materials
Find: maximum production quantities

Exercise 2: Cost Optimization
Products have different profit margins
Given: production constraints and profit per unit
Find: optimal production mix to maximize profit

Exercise 3: Quality Control
Multiple measurements affect final quality score
Given: weights for each measurement and scores
Calculate: weighted quality scores using matrix multiplication
"""

# Your code here:
# ...
