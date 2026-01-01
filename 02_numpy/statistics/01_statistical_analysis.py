"""
NumPy Statistics: Statistical Analysis
======================================
Statistical methods for production and quality analysis.
"""

import numpy as np

# =============================================================================
# 1. DESCRIPTIVE STATISTICS
# =============================================================================

print("=== Descriptive Statistics ===\n")

# Daily production data (units)
production = np.array([485, 520, 495, 510, 478, 530, 505,
                       490, 515, 498, 522, 488, 512, 500])

print(f"Production data: {production}")
print(f"\nSample size (n): {len(production)}")
print(f"Sum: {np.sum(production)}")
print(f"Mean: {np.mean(production):.2f}")
print(f"Median: {np.median(production):.2f}")
print(f"Min: {np.min(production)}")
print(f"Max: {np.max(production)}")
print(f"Range: {np.ptp(production)}")  # Peak to peak

# =============================================================================
# 2. MEASURES OF DISPERSION
# =============================================================================

print("\n=== Measures of Dispersion ===\n")

# Variance and Standard Deviation
print(f"Variance (population): {np.var(production):.2f}")
print(f"Variance (sample): {np.var(production, ddof=1):.2f}")
print(f"Std Dev (population): {np.std(production):.2f}")
print(f"Std Dev (sample): {np.std(production, ddof=1):.2f}")

# Coefficient of Variation (CV)
cv = (np.std(production) / np.mean(production)) * 100
print(f"Coefficient of Variation: {cv:.2f}%")

# =============================================================================
# 3. PERCENTILES AND QUARTILES
# =============================================================================

print("\n=== Percentiles and Quartiles ===\n")

# pH readings from quality control
ph_data = np.array([6.8, 7.0, 7.2, 6.9, 7.1, 7.3, 6.7, 7.0, 7.4, 7.1,
                    6.9, 7.2, 7.0, 6.8, 7.3, 7.1, 6.9, 7.0, 7.2, 7.1])

print(f"pH data (n={len(ph_data)}): {ph_data}")

# Percentiles
print(f"\n25th percentile (Q1): {np.percentile(ph_data, 25):.2f}")
print(f"50th percentile (Q2/Median): {np.percentile(ph_data, 50):.2f}")
print(f"75th percentile (Q3): {np.percentile(ph_data, 75):.2f}")

# Multiple percentiles at once
percentiles = np.percentile(ph_data, [10, 25, 50, 75, 90])
print(f"\nPercentiles [10, 25, 50, 75, 90]: {percentiles}")

# Interquartile Range (IQR)
q1, q3 = np.percentile(ph_data, [25, 75])
iqr = q3 - q1
print(f"\nIQR (Q3 - Q1): {iqr:.2f}")

# Outlier detection using IQR
lower_bound = q1 - 1.5 * iqr
upper_bound = q3 + 1.5 * iqr
print(f"Outlier bounds: [{lower_bound:.2f}, {upper_bound:.2f}]")

# =============================================================================
# 4. CORRELATION
# =============================================================================

print("\n=== Correlation ===\n")

# Temperature vs Production
temperature = np.array([22, 24, 23, 25, 26, 24, 23, 25, 24, 22])
production = np.array([485, 520, 500, 530, 545, 515, 498, 535, 510, 480])

print(f"Temperature: {temperature}")
print(f"Production: {production}")

# Correlation coefficient
correlation = np.corrcoef(temperature, production)[0, 1]
print(f"\nCorrelation coefficient: {correlation:.4f}")

if correlation > 0.7:
    print("Strong positive correlation")
elif correlation > 0.3:
    print("Moderate positive correlation")
elif correlation > -0.3:
    print("Weak or no correlation")
elif correlation > -0.7:
    print("Moderate negative correlation")
else:
    print("Strong negative correlation")

# Covariance
covariance = np.cov(temperature, production)[0, 1]
print(f"Covariance: {covariance:.2f}")

# =============================================================================
# 5. HISTOGRAM AND DISTRIBUTION
# =============================================================================

print("\n=== Distribution Analysis ===\n")

# Generate sample data (normally distributed)
np.random.seed(42)
concentration = np.random.normal(25.0, 0.5, 100)  # mean=25, std=0.5

print(f"Concentration data: n={len(concentration)}")
print(f"Mean: {np.mean(concentration):.3f}")
print(f"Std Dev: {np.std(concentration):.3f}")

# Histogram bins
counts, bin_edges = np.histogram(concentration, bins=10)
print(f"\nHistogram:")
for i in range(len(counts)):
    bar = '*' * (counts[i] // 2)
    print(f"  {bin_edges[i]:5.2f}-{bin_edges[i+1]:5.2f}: {counts[i]:3d} {bar}")

# =============================================================================
# 6. PROCESS CAPABILITY
# =============================================================================

print("\n=== Process Capability (Cp, Cpk) ===\n")

# Process data
measurements = np.random.normal(25.0, 0.3, 100)  # Target = 25

# Specification limits
usl = 26.0  # Upper Specification Limit
lsl = 24.0  # Lower Specification Limit
target = 25.0

mean = np.mean(measurements)
std = np.std(measurements, ddof=1)

print(f"Process mean: {mean:.4f}")
print(f"Process std dev: {std:.4f}")
print(f"Specification: {lsl} - {usl}")

# Cp (Process Capability)
cp = (usl - lsl) / (6 * std)
print(f"\nCp: {cp:.3f}")

# Cpk (Process Capability Index - accounts for centering)
cpu = (usl - mean) / (3 * std)
cpl = (mean - lsl) / (3 * std)
cpk = min(cpu, cpl)
print(f"Cpk: {cpk:.3f}")

if cpk >= 1.33:
    print("Process is capable (Cpk >= 1.33)")
elif cpk >= 1.0:
    print("Process is marginally capable (1.0 <= Cpk < 1.33)")
else:
    print("Process is NOT capable (Cpk < 1.0)")

# =============================================================================
# 7. CONTROL LIMITS
# =============================================================================

print("\n=== Control Limits ===\n")

# Sample measurements
samples = np.array([
    [24.8, 25.1, 24.9, 25.2],
    [25.0, 24.9, 25.1, 25.0],
    [25.2, 25.3, 24.8, 25.0],
    [24.9, 25.0, 25.1, 24.8],
    [25.1, 24.7, 25.0, 25.2]
])

# X-bar chart (means)
sample_means = np.mean(samples, axis=1)
overall_mean = np.mean(sample_means)
sample_range = np.ptp(samples, axis=1)  # Range of each sample

# A2 constant for n=4
A2 = 0.729
R_bar = np.mean(sample_range)

ucl = overall_mean + A2 * R_bar
lcl = overall_mean - A2 * R_bar

print(f"Sample means: {sample_means}")
print(f"X-bar (center line): {overall_mean:.4f}")
print(f"UCL (Upper Control Limit): {ucl:.4f}")
print(f"LCL (Lower Control Limit): {lcl:.4f}")

# Check if in control
in_control = np.all((sample_means >= lcl) & (sample_means <= ucl))
print(f"\nProcess in control: {in_control}")

# =============================================================================
# 8. PRACTICAL EXAMPLE: BATCH QUALITY ANALYSIS
# =============================================================================

print("\n=== Batch Quality Analysis ===\n")

np.random.seed(123)

# 30 batches, 5 samples each
n_batches = 30
n_samples = 5

# Generate pH data (target: 7.0, std: 0.15)
ph_measurements = np.random.normal(7.0, 0.15, (n_batches, n_samples))

# Specifications
ph_lsl = 6.5
ph_usl = 7.5
ph_target = 7.0

# Analyze
batch_means = np.mean(ph_measurements, axis=1)
batch_stds = np.std(ph_measurements, axis=1, ddof=1)

print("Batch Analysis Summary")
print("=" * 50)
print(f"Number of batches: {n_batches}")
print(f"Samples per batch: {n_samples}")
print(f"Specification: {ph_lsl} - {ph_usl}")

print(f"\nOverall Statistics:")
print(f"  Grand mean: {np.mean(ph_measurements):.4f}")
print(f"  Overall std: {np.std(ph_measurements):.4f}")

print(f"\nBatch Means:")
print(f"  Min: {np.min(batch_means):.4f}")
print(f"  Max: {np.max(batch_means):.4f}")
print(f"  Range: {np.ptp(batch_means):.4f}")

# Find out-of-spec batches
out_of_spec = np.any((ph_measurements < ph_lsl) | (ph_measurements > ph_usl), axis=1)
print(f"\nBatches with out-of-spec samples: {np.sum(out_of_spec)}")

# Worst batch
worst_batch = np.argmax(batch_stds)
print(f"Highest variability: Batch {worst_batch + 1} (std={batch_stds[worst_batch]:.4f})")

# =============================================================================
# 9. EXERCISES
# =============================================================================

"""
Exercise 1: Quality Report
Generate 50 concentration measurements (target=25%, std=0.3%)
- Calculate all descriptive statistics
- Find percentage within 24.5-25.5%
- Identify any outliers

Exercise 2: Correlation Study
Create arrays for: temperature, humidity, production
- Calculate correlation matrix
- Identify strongest correlation
- Interpret results

Exercise 3: Process Capability
Given: 100 measurements of fill volume
LSL=498ml, USL=502ml, Target=500ml
- Calculate Cp and Cpk
- Determine if process is capable
- Suggest improvements if needed
"""

# Your code here:
# ...
