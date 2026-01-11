"""
LESSON 2: PANDAS & NUMPY - ADVANCED DATA MANIPULATION AND ANALYSIS
Advanced techniques for efficient data processing

TRM Cloudata - Data Engineering Training
Target Audience: Mid to Senior Data Engineers
"""

import numpy as np
import pandas as pd
import time
from typing import List, Dict, Callable
import warnings
warnings.filterwarnings('ignore')

print("=" * 80)
print("LESSON 2: PANDAS & NUMPY - ADVANCED TECHNIQUES")
print("=" * 80)

# =============================================================================
# SECTION 1: Advanced NumPy Techniques
# =============================================================================
print("\n" + "=" * 80)
print("SECTION 1: Advanced NumPy Techniques")
print("=" * 80)

# 1.1 Advanced Array Manipulation
print("\n1.1 ADVANCED ARRAY MANIPULATION")
print("-" * 80)

# Reshaping and transposing
arr = np.arange(12)
reshaped = arr.reshape(3, 4)
transposed = reshaped.T

print(f"Original: {arr}")
print(f"Reshaped (3x4):\n{reshaped}")
print(f"Transposed (4x3):\n{transposed}")

# Stacking arrays
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

vstacked = np.vstack([a, b])  # Vertical stack
hstacked = np.hstack([a, b])  # Horizontal stack

print(f"\nArray a: {a}")
print(f"Array b: {b}")
print(f"Vertical stack:\n{vstacked}")
print(f"Horizontal stack: {hstacked}")

# Splitting arrays
arr = np.arange(9)
split = np.split(arr, 3)
print(f"\nOriginal: {arr}")
print(f"Split into 3: {split}")

# TODO # 1.2 Advanced Indexing and Boolean Operations
# print("\n\n1.2 ADVANCED INDEXING AND BOOLEAN OPERATIONS")
# print("-" * 80)

# TODO # Multi-dimensional boolean indexing
# data = np.random.randint(1, 100, (5, 5))
# print(f"Data matrix:\n{data}")

# Find elements > 50
mask = data > 50
high_values = data[mask]
print(f"\nValues > 50: {high_values}")

# Replace values conditionally
data_modified = np.where(data > 50, 100, data)
print(f"\nReplaced >50 with 100:\n{data_modified}")

# Using np.select for multiple conditions
conditions = [
    data < 30,
    (data >= 30) & (data < 70),
    data >= 70
]
choices = ['Low', 'Medium', 'High']
categories = np.select(conditions, choices, default='Unknown')
print(f"\nCategorized:\n{categories}")

# 1.3 Statistical Operations and Window Functions
print("\n\n1.3 STATISTICAL OPERATIONS")
print("-" * 80)

# Generate sample data
np.random.seed(42)
data = np.random.normal(100, 15, 1000)

print(f"Sample size: {len(data)}")
print(f"Mean: {np.mean(data):.2f}")
print(f"Median: {np.median(data):.2f}")
print(f"Std Dev: {np.std(data):.2f}")
print(f"Variance: {np.var(data):.2f}")
print(f"Percentiles (25, 50, 75): {np.percentile(data, [25, 50, 75])}")

# Correlation and covariance
x = np.random.rand(100)
y = x * 2 + np.random.rand(100) * 0.1  # Strong correlation

correlation = np.corrcoef(x, y)[0, 1]
covariance = np.cov(x, y)[0, 1]

print(f"\nCorrelation: {correlation:.4f}")
print(f"Covariance: {covariance:.4f}")

# 1.4 Linear Algebra Operations
print("\n\n1.4 LINEAR ALGEBRA OPERATIONS")
print("-" * 80)

# Matrix multiplication
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

print(f"Matrix A:\n{A}")
print(f"Matrix B:\n{B}")
print(f"\nMatrix multiplication (A @ B):\n{A @ B}")
print(f"Element-wise multiplication:\n{A * B}")

# Eigenvalues and eigenvectors
eigenvalues, eigenvectors = np.linalg.eig(A)
print(f"\nEigenvalues: {eigenvalues}")
print(f"Eigenvectors:\n{eigenvectors}")

# Matrix inverse
try:
    inv_A = np.linalg.inv(A)
    print(f"\nInverse of A:\n{inv_A}")
    print(f"A @ inv(A):\n{A @ inv_A}")
except:
    print("Matrix is not invertible")

# =============================================================================
# SECTION 2: Advanced Pandas Techniques
# =============================================================================
print("\n\n" + "=" * 80)
print("SECTION 2: Advanced Pandas Techniques")
print("=" * 80)

# 2.1 Advanced DataFrame Operations
print("\n2.1 ADVANCED DATAFRAME OPERATIONS")
print("-" * 80)

# Create sample e-commerce data
np.random.seed(42)
dates = pd.date_range('2026-01-01', periods=100, freq='D')
df = pd.DataFrame({
    'date': np.random.choice(dates, 1000),
    'product': np.random.choice(['Laptop', 'Mouse', 'Keyboard', 'Monitor', 'Webcam'], 1000),
    'category': np.random.choice(['Electronics', 'Accessories'], 1000),
    'quantity': np.random.randint(1, 10, 1000),
    'price': np.random.uniform(10, 1000, 1000).round(2),
    'region': np.random.choice(['North', 'South', 'East', 'West'], 1000),
    'customer_type': np.random.choice(['New', 'Returning', 'VIP'], 1000)
})

df['revenue'] = df['quantity'] * df['price']

print("Sample E-commerce Data:")
print(df.head())
print(f"\nShape: {df.shape}")

# 2.2 Multi-level Indexing (Hierarchical Indexing)
print("\n\n2.2 MULTI-LEVEL INDEXING")
print("-" * 80)

# Create multi-index
df_multi = df.set_index(['region', 'product'])
print("Multi-index DataFrame:")
print(df_multi.head(10))

# Access data with multi-index
print("\nAccess 'North' region data:")
print(df_multi.loc['North'].head())

print("\nAccess specific product in specific region:")
print(df_multi.loc[('North', 'Laptop')].head())

# 2.3 Advanced Grouping and Aggregation
print("\n\n2.3 ADVANCED GROUPING AND AGGREGATION")
print("-" * 80)

# Multiple aggregations
agg_result = df.groupby('product').agg({
    'revenue': ['sum', 'mean', 'count'],
    'quantity': ['sum', 'mean'],
    'price': ['min', 'max', 'mean']
})

print("Multiple aggregations per column:")
print(agg_result)

# Custom aggregation functions
def revenue_per_transaction(x):
    return x.sum() / len(x)

custom_agg = df.groupby('product').agg({
    'revenue': [revenue_per_transaction, 'sum'],
    'quantity': 'sum'
})

print("\n\nCustom aggregation:")
print(custom_agg)

# Group by multiple columns
multi_group = df.groupby(['region', 'customer_type']).agg({
    'revenue': 'sum',
    'quantity': 'sum'
}).round(2)

print("\n\nMulti-column grouping:")
print(multi_group)

# 2.4 Pivot Tables and Cross-tabulation
print("\n\n2.4 PIVOT TABLES AND CROSS-TABULATION")
print("-" * 80)

# Create pivot table
pivot = pd.pivot_table(
    df,
    values='revenue',
    index='product',
    columns='region',
    aggfunc='sum',
    fill_value=0
)

print("Pivot table - Revenue by Product and Region:")
print(pivot)

# Multiple value columns
pivot_multi = pd.pivot_table(
    df,
    values=['revenue', 'quantity'],
    index='product',
    columns='region',
    aggfunc={'revenue': 'sum', 'quantity': 'sum'},
    fill_value=0
)

print("\n\nMulti-value pivot:")
print(pivot_multi.head())

# Cross-tabulation
crosstab = pd.crosstab(
    df['product'],
    df['customer_type'],
    values=df['revenue'],
    aggfunc='sum',
    normalize='index'  # Normalize by row
)

print("\n\nCross-tabulation (normalized):")
print(crosstab)

# 2.5 Time Series Operations
print("\n\n2.5 TIME SERIES OPERATIONS")
print("-" * 80)

# Convert date column to datetime
df['date'] = pd.to_datetime(df['date'])
df_ts = df.set_index('date').sort_index()

print("Time-indexed DataFrame:")
print(df_ts.head())

# Resample to daily revenue
daily_revenue = df_ts['revenue'].resample('D').sum()
print("\n\nDaily revenue (first 10 days):")
print(daily_revenue.head(10))

# Rolling window calculations
df_ts['revenue_7day_avg'] = df_ts['revenue'].rolling(window=7).mean()
df_ts['revenue_7day_sum'] = df_ts['revenue'].rolling(window=7).sum()

print("\n\nRolling window calculations:")
print(df_ts[['revenue', 'revenue_7day_avg', 'revenue_7day_sum']].head(10))

# Time-based operations
df_ts['month'] = df_ts.index.month
df_ts['day_of_week'] = df_ts.index.dayofweek
df_ts['quarter'] = df_ts.index.quarter

monthly_stats = df_ts.groupby('month')['revenue'].agg(['sum', 'mean', 'count'])
print("\n\nMonthly statistics:")
print(monthly_stats)

# =============================================================================
# SECTION 3: Data Cleaning and Transformation
# =============================================================================
print("\n\n" + "=" * 80)
print("SECTION 3: Data Cleaning and Transformation")
print("=" * 80)

# 3.1 Handling Missing Data
print("\n3.1 HANDLING MISSING DATA")
print("-" * 80)

# Create data with missing values
df_missing = pd.DataFrame({
    'A': [1, 2, np.nan, 4, 5],
    'B': [np.nan, 2, 3, np.nan, 5],
    'C': [1, 2, 3, 4, 5],
    'D': ['a', 'b', None, 'd', 'e']
})

print("Data with missing values:")
print(df_missing)

# Check for missing values
print("\n\nMissing value count:")
print(df_missing.isnull().sum())

# Fill missing values
df_filled = df_missing.copy()
df_filled['A'] = df_filled['A'].fillna(df_filled['A'].mean())
df_filled['B'] = df_filled['B'].fillna(method='ffill')  # Forward fill
df_filled['D'] = df_filled['D'].fillna('unknown')

print("\n\nAfter filling:")
print(df_filled)

# Drop rows with missing values
df_dropped = df_missing.dropna()
print(f"\n\nAfter dropping rows with NaN: {df_dropped.shape}")

# Interpolate missing values
df_interpolated = df_missing.copy()
df_interpolated['A'] = df_interpolated['A'].interpolate()
df_interpolated['B'] = df_interpolated['B'].interpolate()

print("\n\nAfter interpolation:")
print(df_interpolated)

# 3.2 Data Type Conversions and Optimization
print("\n\n3.2 DATA TYPE OPTIMIZATION")
print("-" * 80)

# Create sample DataFrame
df_optimize = pd.DataFrame({
    'int_col': np.random.randint(0, 100, 10000),
    'float_col': np.random.rand(10000),
    'category_col': np.random.choice(['A', 'B', 'C', 'D'], 10000),
    'bool_col': np.random.choice([True, False], 10000)
})

print("Original memory usage:")
print(df_optimize.memory_usage(deep=True))

# Optimize data types
df_optimized = df_optimize.copy()
df_optimized['int_col'] = df_optimized['int_col'].astype('int8')
df_optimized['category_col'] = df_optimized['category_col'].astype('category')
df_optimized['bool_col'] = df_optimized['bool_col'].astype('bool')

print("\n\nOptimized memory usage:")
print(df_optimized.memory_usage(deep=True))

memory_saved = (df_optimize.memory_usage(deep=True).sum() - 
                df_optimized.memory_usage(deep=True).sum())
print(f"\n\nMemory saved: {memory_saved} bytes ({memory_saved/1024:.2f} KB)")

# 3.3 String Operations
print("\n\n3.3 STRING OPERATIONS")
print("-" * 80)

df_strings = pd.DataFrame({
    'email': ['alice@example.com', 'bob@test.com', 'CHARLIE@DEMO.COM'],
    'name': ['Alice Johnson', 'Bob Smith', 'charlie brown'],
    'phone': ['(555) 123-4567', '555-234-5678', '555.345.6789']
})

print("Original strings:")
print(df_strings)

# String operations
df_strings['email_clean'] = df_strings['email'].str.lower()
df_strings['domain'] = df_strings['email'].str.split('@').str[1]
df_strings['name_upper'] = df_strings['name'].str.upper()
df_strings['first_name'] = df_strings['name'].str.split().str[0]
df_strings['phone_clean'] = df_strings['phone'].str.replace(r'[^\d]', '', regex=True)

print("\n\nAfter string operations:")
print(df_strings)

# 3.4 Apply, Map, and Transform
print("\n\n3.4 APPLY, MAP, AND TRANSFORM")
print("-" * 80)

df_transform = pd.DataFrame({
    'value': [1, 2, 3, 4, 5],
    'category': ['A', 'B', 'A', 'B', 'C']
})

# Apply function to column
df_transform['value_squared'] = df_transform['value'].apply(lambda x: x ** 2)

# Map values
category_map = {'A': 'Group 1', 'B': 'Group 2', 'C': 'Group 3'}
df_transform['category_name'] = df_transform['category'].map(category_map)

# Transform (returns same shape)
df_transform['value_normalized'] = df_transform.groupby('category')['value'].transform(
    lambda x: (x - x.mean()) / x.std()
)

print("Apply, Map, Transform:")
print(df_transform)

# =============================================================================
# SECTION 4: Merging, Joining, and Concatenating
# =============================================================================
print("\n\n" + "=" * 80)
print("SECTION 4: Merging, Joining, and Concatenating")
print("=" * 80)

# 4.1 Different Types of Joins
print("\n4.1 DIFFERENT TYPES OF JOINS")
print("-" * 80)

# Create sample DataFrames
df_customers = pd.DataFrame({
    'customer_id': ['C001', 'C002', 'C003', 'C004'],
    'name': ['Alice', 'Bob', 'Charlie', 'Diana'],
    'city': ['NY', 'LA', 'Chicago', 'Houston']
})

df_orders = pd.DataFrame({
    'order_id': ['O001', 'O002', 'O003', 'O004', 'O005'],
    'customer_id': ['C001', 'C001', 'C002', 'C003', 'C005'],
    'amount': [100, 150, 200, 75, 300]
})

print("Customers:")
print(df_customers)
print("\n\nOrders:")
print(df_orders)

# Inner join
inner = pd.merge(df_customers, df_orders, on='customer_id', how='inner')
print("\n\nInner Join:")
print(inner)

# Left join
left = pd.merge(df_customers, df_orders, on='customer_id', how='left')
print("\n\nLeft Join:")
print(left)

# Right join
right = pd.merge(df_customers, df_orders, on='customer_id', how='right')
print("\n\nRight Join:")
print(right)

# Outer join
outer = pd.merge(df_customers, df_orders, on='customer_id', how='outer')
print("\n\nOuter Join:")
print(outer)

# 4.2 Concatenation
print("\n\n4.2 CONCATENATION")
print("-" * 80)

df1 = pd.DataFrame({'A': [1, 2], 'B': [3, 4]})
df2 = pd.DataFrame({'A': [5, 6], 'B': [7, 8]})

# Vertical concatenation
vertical = pd.concat([df1, df2], ignore_index=True)
print("Vertical concatenation:")
print(vertical)

# Horizontal concatenation
horizontal = pd.concat([df1, df2], axis=1)
print("\n\nHorizontal concatenation:")
print(horizontal)

# =============================================================================
# SECTION 5: Performance Optimization Techniques
# =============================================================================
print("\n\n" + "=" * 80)
print("SECTION 5: Performance Optimization Techniques")
print("=" * 80)

# 5.1 Vectorization vs. Iteration
print("\n5.1 VECTORIZATION VS. ITERATION")
print("-" * 80)

df_perf = pd.DataFrame({
    'A': np.random.rand(100000),
    'B': np.random.rand(100000)
})

# Method 1: Iterrows (SLOW)
start = time.time()
result = []
for idx, row in df_perf.head(1000).iterrows():
    result.append(row['A'] + row['B'])
iterrows_time = time.time() - start

# Method 2: Apply (MEDIUM)
start = time.time()
result = df_perf.head(1000).apply(lambda row: row['A'] + row['B'], axis=1)
apply_time = time.time() - start

# Method 3: Vectorization (FAST)
start = time.time()
result = df_perf.head(1000)['A'] + df_perf.head(1000)['B']
vector_time = time.time() - start

print(f"Iterrows: {iterrows_time:.6f} seconds")
print(f"Apply: {apply_time:.6f} seconds")
print(f"Vectorization: {vector_time:.6f} seconds")
print(f"\nVectorization is {iterrows_time/vector_time:.2f}x faster than iterrows!")

# 5.2 Query Method for Filtering
print("\n\n5.2 QUERY METHOD")
print("-" * 80)

df_query = pd.DataFrame({
    'value': np.random.randint(0, 100, 10),
    'category': np.random.choice(['A', 'B', 'C'], 10)
})

# Traditional filtering
result1 = df_query[(df_query['value'] > 50) & (df_query['category'] == 'A')]

# Using query (more readable)
result2 = df_query.query('value > 50 and category == "A"')

print("Using query method (cleaner syntax):")
print(result2)

# =============================================================================
# SECTION 6: Best Practices Summary
# =============================================================================
print("\n\n" + "=" * 80)
print("SECTION 6: Best Practices Summary")
print("=" * 80)

best_practices = """
1. PERFORMANCE OPTIMIZATION:
   - Use vectorized operations instead of loops
   - Use .loc[] and .iloc[] for indexing (not chained indexing)
   - Use query() for complex filtering
   - Optimize data types to reduce memory
   - Use categorical dtype for string columns with few unique values

2. DATA CLEANING:
   - Always check for missing values
   - Use appropriate filling strategies (mean, median, forward-fill)
   - Validate data types after loading
   - Handle outliers appropriately
   - Document all data cleaning steps

3. GROUPING AND AGGREGATION:
   - Use .agg() for multiple aggregations
   - Consider using .transform() to keep original shape
   - Use named aggregations for clarity
   - Cache grouped objects if used multiple times

4. TIME SERIES:
   - Always set datetime as index for time series
   - Use .resample() for time-based aggregations
   - Use rolling windows for moving averages
   - Be aware of timezone issues

5. JOINS AND MERGES:
   - Understand different join types (inner, left, right, outer)
   - Validate join keys before merging
   - Check for duplicate keys
   - Use indicator=True to track merge source

6. MEMORY MANAGEMENT:
   - Use chunking for large files
   - Delete unused DataFrames
   - Use appropriate data types
   - Consider using dask for very large datasets
"""

print(best_practices)

# =============================================================================
# EXERCISES
# =============================================================================
print("\n" + "=" * 80)
print("EXERCISES - Test Your Knowledge")
print("=" * 80)

exercises = """
EXERCISE 1: Advanced Aggregation
----------------------------------
Create a DataFrame with sales data (date, product, quantity, price).
Task: Calculate monthly rolling 3-month average revenue by product.

EXERCISE 2: Data Cleaning Pipeline
-----------------------------------
Build a data cleaning pipeline that:
a) Handles missing values (3 different strategies)
b) Removes outliers using IQR method
c) Converts data types optimally
d) Creates derived features

EXERCISE 3: Multi-level Grouping
---------------------------------
Given hierarchical data (Region > State > City > Store):
- Calculate total sales at each level
- Find top performer at each level
- Create a pivot table showing regional performance

EXERCISE 4: Time Series Analysis
---------------------------------
Load time series data and:
a) Resample to different frequencies (daily, weekly, monthly)
b) Calculate moving averages (7-day, 30-day)
c) Identify trends and seasonality
d) Handle missing time periods

EXERCISE 5: Performance Optimization
-------------------------------------
Optimize this code:
    result = []
    for idx, row in df.iterrows():
        if row['value'] > 50:
            result.append(row['value'] * 2)
    df['new_col'] = result

EXERCISE 6: Complex Joins
--------------------------
Given three DataFrames (customers, orders, products):
- Perform a three-way join
- Calculate customer lifetime value
- Find products never ordered
- Identify top customers per product category
"""

print(exercises)

print("\n" + "=" * 80)
print("END OF LESSON 2")
print("=" * 80)
print("\nNext: Lesson 3 - Cloud Data Architecture")
