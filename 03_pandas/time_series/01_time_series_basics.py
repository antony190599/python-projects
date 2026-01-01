"""
Pandas Time Series: Basics
==========================
Working with date/time data for production tracking and forecasting.
"""

import pandas as pd
import numpy as np

# =============================================================================
# 1. CREATING DATETIME OBJECTS
# =============================================================================

print("=== Creating Datetime Objects ===\n")

# Single datetime
date = pd.Timestamp('2024-01-15')
print(f"Timestamp: {date}")

# From string
date_str = pd.to_datetime('2024-01-15')
print(f"From string: {date_str}")

# Multiple formats
dates = pd.to_datetime(['2024-01-15', '01/16/2024', 'Jan 17, 2024'], format='mixed')
print(f"Multiple formats: {dates}")

# Date range
date_range = pd.date_range('2024-01-01', periods=7, freq='D')
print(f"\nDate range (7 days):\n{date_range}")

# Business days only
business_days = pd.date_range('2024-01-01', periods=5, freq='B')
print(f"\nBusiness days:\n{business_days}")

# =============================================================================
# 2. DATETIME INDEX
# =============================================================================

print("\n=== DateTime Index ===\n")

# Create time series data
dates = pd.date_range('2024-01-01', periods=10, freq='D')
production = pd.Series(
    np.random.randint(400, 600, 10),
    index=dates,
    name='production'
)

print("Time series data:")
print(production)

# Access components
print(f"\nFirst date: {production.index[0]}")
print(f"Year: {production.index.year[0]}")
print(f"Month: {production.index.month[0]}")
print(f"Day: {production.index.day[0]}")
print(f"Day of week: {production.index.dayofweek[0]}")  # 0=Monday

# =============================================================================
# 3. SELECTING BY DATE
# =============================================================================

print("\n=== Selecting by Date ===\n")

# Create longer time series
dates = pd.date_range('2024-01-01', periods=90, freq='D')
np.random.seed(42)
df = pd.DataFrame({
    'production': np.random.randint(400, 600, 90),
    'defects': np.random.randint(0, 20, 90)
}, index=dates)

print("Data sample:")
print(df.head())

# Select specific date
print(f"\nJan 15 production: {df.loc['2024-01-15', 'production']}")

# Select date range
print(f"\nJan 10-15:\n{df.loc['2024-01-10':'2024-01-15']}")

# Select entire month
print(f"\nFebruary data:\n{df.loc['2024-02'].head()}")

# Select by year (if multi-year data)
jan_data = df[df.index.month == 1]
print(f"\nJanuary data shape: {jan_data.shape}")

# =============================================================================
# 4. RESAMPLING
# =============================================================================

print("\n=== Resampling ===\n")

# Daily to weekly
weekly = df.resample('W').sum()
print("Weekly totals:")
print(weekly.head())

# Daily to monthly
monthly = df.resample('ME').agg({
    'production': 'sum',
    'defects': 'sum'
})
print("\nMonthly totals:")
print(monthly)

# Calculate monthly defect rate
monthly['defect_rate'] = (monthly['defects'] / monthly['production'] * 100).round(2)
print("\nMonthly with defect rate:")
print(monthly)

# =============================================================================
# 5. SHIFTING AND LAGGING
# =============================================================================

print("\n=== Shifting and Lagging ===\n")

# Sample data
data = pd.DataFrame({
    'production': [500, 520, 480, 510, 495]
}, index=pd.date_range('2024-01-01', periods=5))

print("Original data:")
print(data)

# Shift forward (lag)
data['previous_day'] = data['production'].shift(1)
print("\nWith previous day:")
print(data)

# Calculate daily change
data['change'] = data['production'] - data['previous_day']
data['pct_change'] = data['production'].pct_change() * 100
print("\nWith changes:")
print(data.round(2))

# =============================================================================
# 6. ROLLING WINDOWS
# =============================================================================

print("\n=== Rolling Windows ===\n")

# Create data
np.random.seed(42)
dates = pd.date_range('2024-01-01', periods=30, freq='D')
df = pd.DataFrame({
    'production': np.random.randint(450, 550, 30)
}, index=dates)

# Rolling statistics
df['rolling_mean_7'] = df['production'].rolling(window=7).mean()
df['rolling_std_7'] = df['production'].rolling(window=7).std()

print("Rolling statistics (7-day window):")
print(df.tail(10).round(2))

# Expanding window (cumulative)
df['cumulative_mean'] = df['production'].expanding().mean()
print("\nWith cumulative mean:")
print(df[['production', 'rolling_mean_7', 'cumulative_mean']].tail(10).round(2))

# =============================================================================
# 7. DATE COMPONENTS
# =============================================================================

print("\n=== Date Components ===\n")

df = pd.DataFrame({
    'datetime': pd.date_range('2024-01-01 08:00', periods=10, freq='3H'),
    'value': np.random.randint(100, 200, 10)
})

# Extract components
df['date'] = df['datetime'].dt.date
df['year'] = df['datetime'].dt.year
df['month'] = df['datetime'].dt.month
df['day'] = df['datetime'].dt.day
df['hour'] = df['datetime'].dt.hour
df['dayofweek'] = df['datetime'].dt.dayofweek
df['day_name'] = df['datetime'].dt.day_name()

print("Date components:")
print(df)

# =============================================================================
# 8. PRACTICAL EXAMPLE: PRODUCTION ANALYSIS
# =============================================================================

print("\n=== Production Time Series Analysis ===\n")

# Generate realistic production data
np.random.seed(42)
dates = pd.date_range('2024-01-01', periods=90, freq='D')

# Base production with weekly pattern (lower on weekends)
base = 500
weekly_pattern = [1.0, 1.02, 1.01, 1.03, 1.02, 0.6, 0.0]  # Mon-Sun

production_data = []
for date in dates:
    dow = date.dayofweek
    daily_prod = base * weekly_pattern[dow] + np.random.normal(0, 20)
    production_data.append(max(0, daily_prod))

df = pd.DataFrame({
    'production': production_data,
    'defects': np.random.poisson(10, 90)
}, index=dates)

df['defect_rate'] = (df['defects'] / df['production'] * 100).round(2)

print("Production Data Summary:")
print(df.describe().round(2))

# Weekly analysis
weekly = df.resample('W').agg({
    'production': 'sum',
    'defects': 'sum'
})
weekly['defect_rate'] = (weekly['defects'] / weekly['production'] * 100).round(2)

print("\n\nWeekly Totals:")
print(weekly)

# Day of week analysis
df['dayofweek'] = df.index.dayofweek
dow_avg = df.groupby('dayofweek')['production'].mean()
dow_avg.index = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
print("\n\nAverage Production by Day:")
print(dow_avg.round(0))

# Trend analysis
df['rolling_7d'] = df['production'].rolling(7).mean()
df['trend'] = df['rolling_7d'].diff()
print("\n\nRecent Trend:")
print(df[['production', 'rolling_7d', 'trend']].tail(14).round(2))

# =============================================================================
# 9. EXERCISES
# =============================================================================

"""
Exercise 1: Shift Analysis
Create hourly production data for 3 shifts (8 hours each)
- Calculate production by shift
- Compare shift performance
- Identify best/worst hours

Exercise 2: Seasonal Patterns
Analyze monthly sales data for 2 years
- Calculate year-over-year growth
- Identify seasonal patterns
- Create moving average trend

Exercise 3: Quality Tracking
Daily QC data with pass/fail counts
- Calculate rolling 7-day pass rate
- Identify periods below threshold
- Flag trend changes
"""

# Your code here:
# ...
