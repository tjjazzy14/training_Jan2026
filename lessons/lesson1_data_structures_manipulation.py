"""
LESSON 1: DATA STRUCTURES & MANIPULATION
Master Python fundamentals including arrays, lists, tuples, and DataFrames

TRM Cloudata - Data Engineering Training
Target Audience: Mid to Senior Data Engineers
"""

import numpy as np
import pandas as pd
from typing import List, Tuple, Dict, Any
import sys
from collections import Counter, deque
import time

print("=" * 80)
print("LESSON 1: DATA STRUCTURES & MANIPULATION")
print("=" * 80)

# =============================================================================
# SECTION 1: Python Native Data Structures
# =============================================================================
print("\n" + "=" * 80)
print("SECTION 1: Python Native Data Structures")
print("=" * 80)

# 1.1 Lists - Mutable, Ordered, Allow Duplicates
print("\n1.1 LISTS - The Workhorse of Python")
print("-" * 80)

# Creating lists
data_list = [1, 2, 3, 4, 5]
mixed_list = [1, "two", 3.0, True, None]
nested_list = [[1, 2], [3, 4], [5, 6]]

print(f"Basic list: {data_list}")
print(f"Mixed types: {mixed_list}")
print(f"Nested list: {nested_list}")

# List operations
data_list.append(6)
data_list.extend([7, 8])
data_list.insert(0, 0)
print(f"\nAfter operations: {data_list}")

# List comprehensions - Powerful and Pythonic
squares = [x**2 for x in range(10)]
evens = [x for x in range(20) if x % 2 == 0]
print(f"\nList comprehension - Squares: {squares}")
print(f"Filtered evens: {evens}")

# Best Practice: Use list comprehensions for transformations
# BAD:
result = []
for i in range(10):
    result.append(i * 2)

# GOOD:
result = [i * 2 for i in range(10)]
print(f"Optimized result: {result}")

# 1.2 Tuples - Immutable, Ordered, Allow Duplicates
print("\n\n1.2 TUPLES - Immutable Data Structures")
print("-" * 80)

# Creating tuples
data_tuple = (1, 2, 3, 4, 5)
single_tuple = (1,)  # Note the comma!
coordinates = (40.7128, -74.0060)  # NYC coordinates

print(f"Basic tuple: {data_tuple}")
print(f"Single element: {single_tuple}")
print(f"Coordinates: {coordinates}")

# Tuple unpacking - Very useful in data engineering
lat, lon = coordinates
print(f"Latitude: {lat}, Longitude: {lon}")

# Named tuples for structured data
from collections import namedtuple

DataPoint = namedtuple('DataPoint', ['timestamp', 'value', 'sensor_id'])
reading = DataPoint('2026-01-11', 23.5, 'SENSOR_001')

print(f"\nNamed tuple: {reading}")
print(f"Access by name: {reading.timestamp}, {reading.value}")

# Use case: Returning multiple values
def get_statistics(data: List[float]) -> Tuple[float, float, float]:
    """Return min, max, and average of data."""
    return min(data), max(data), sum(data) / len(data)

stats = get_statistics([10, 20, 30, 40, 50])
min_val, max_val, avg_val = stats
print(f"\nStats - Min: {min_val}, Max: {max_val}, Avg: {avg_val}")

# 1.3 Dictionaries - Key-Value Pairs, Unordered (Python 3.7+: insertion ordered)
print("\n\n1.3 DICTIONARIES - Key-Value Data Structures")
print("-" * 80)

# Creating dictionaries
user_data = {
    'user_id': 'U001',
    'name': 'Alice Johnson',
    'email': 'alice@example.com',
    'roles': ['engineer', 'admin']
}

print(f"User data: {user_data}")
print(f"Access by key: {user_data['name']}")
print(f"Safe access: {user_data.get('phone', 'N/A')}")

# Dictionary comprehensions
squared_dict = {x: x**2 for x in range(5)}
print(f"\nDict comprehension: {squared_dict}")

# Practical example: Group data by key
transactions = [
    {'date': '2026-01-01', 'amount': 100, 'category': 'food'},
    {'date': '2026-01-02', 'amount': 50, 'category': 'transport'},
    {'date': '2026-01-03', 'amount': 75, 'category': 'food'},
]

# Group by category
from collections import defaultdict
grouped = defaultdict(list)
for trans in transactions:
    grouped[trans['category']].append(trans['amount'])

print(f"\nGrouped transactions: {dict(grouped)}")

# 1.4 Sets - Unique Elements, Unordered
print("\n\n1.4 SETS - Unique Collections")
print("-" * 80)

# Creating sets
unique_ids = {1, 2, 3, 4, 5}
duplicates = [1, 2, 2, 3, 3, 3, 4, 5]
unique_set = set(duplicates)

print(f"Set: {unique_ids}")
print(f"Remove duplicates: {unique_set}")

# Set operations - Very useful in data engineering
set_a = {1, 2, 3, 4, 5}
set_b = {4, 5, 6, 7, 8}

print(f"\nUnion: {set_a | set_b}")
print(f"Intersection: {set_a & set_b}")
print(f"Difference: {set_a - set_b}")
print(f"Symmetric Difference: {set_a ^ set_b}")

# =============================================================================
# SECTION 2: NumPy Arrays - High-Performance Computing
# =============================================================================
print("\n\n" + "=" * 80)
print("SECTION 2: NumPy Arrays - High-Performance Computing")
print("=" * 80)

# 2.1 Creating NumPy Arrays
print("\n2.1 CREATING NUMPY ARRAYS")
print("-" * 80)

# From lists
arr_from_list = np.array([1, 2, 3, 4, 5])
arr_2d = np.array([[1, 2, 3], [4, 5, 6]])

print(f"1D Array: {arr_from_list}")
print(f"2D Array:\n{arr_2d}")
print(f"Shape: {arr_2d.shape}, Dtype: {arr_2d.dtype}")

# Array creation functions
zeros = np.zeros((3, 4))
ones = np.ones((2, 3))
eye = np.eye(3)
arange = np.arange(0, 10, 2)
linspace = np.linspace(0, 1, 5)

print(f"\nZeros:\n{zeros}")
print(f"Range: {arange}")
print(f"Linspace: {linspace}")

# Random arrays - Important for testing
random_array = np.random.rand(3, 3)
random_int = np.random.randint(0, 100, (3, 3))

print(f"\nRandom floats:\n{random_array}")
print(f"Random integers:\n{random_int}")

# 2.2 Array Operations - Vectorization
print("\n\n2.2 ARRAY OPERATIONS - VECTORIZATION")
print("-" * 80)

arr = np.array([1, 2, 3, 4, 5])

# Vectorized operations (much faster than loops)
print(f"Original: {arr}")
print(f"Add 10: {arr + 10}")
print(f"Multiply by 2: {arr * 2}")
print(f"Square: {arr ** 2}")
print(f"Square root: {np.sqrt(arr)}")

# Element-wise operations
arr_a = np.array([1, 2, 3])
arr_b = np.array([4, 5, 6])

print(f"\nElement-wise addition: {arr_a + arr_b}")
print(f"Element-wise multiplication: {arr_a * arr_b}")

# Broadcasting - Very powerful feature
matrix = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
row_means = matrix.mean(axis=1, keepdims=True)
centered = matrix - row_means

print(f"\nOriginal matrix:\n{matrix}")
print(f"Row means:\n{row_means}")
print(f"Centered matrix:\n{centered}")

# 2.3 Array Indexing and Slicing
print("\n\n2.3 ARRAY INDEXING AND SLICING")
print("-" * 80)

arr = np.arange(10)
print(f"Array: {arr}")
print(f"First element: {arr[0]}")
print(f"Last element: {arr[-1]}")
print(f"Slice [2:5]: {arr[2:5]}")
print(f"Every other: {arr[::2]}")
print(f"Reverse: {arr[::-1]}")

# Boolean indexing - Very useful for filtering
arr = np.array([10, 25, 30, 45, 50, 65, 70])
mask = arr > 30
filtered = arr[mask]

print(f"\nOriginal: {arr}")
print(f"Mask (>30): {mask}")
print(f"Filtered: {filtered}")

# Fancy indexing
arr = np.arange(10, 100, 10)
indices = [0, 2, 4]
selected = arr[indices]
print(f"\nArray: {arr}")
print(f"Selected indices {indices}: {selected}")

# 2.4 Array Aggregations
print("\n\n2.4 ARRAY AGGREGATIONS")
print("-" * 80)

data = np.random.randint(1, 100, (5, 4))
print(f"Data:\n{data}")

print(f"\nSum: {data.sum()}")
print(f"Mean: {data.mean():.2f}")
print(f"Std Dev: {data.std():.2f}")
print(f"Min: {data.min()}, Max: {data.max()}")

# Axis-specific operations
print(f"\nColumn means: {data.mean(axis=0)}")
print(f"Row sums: {data.sum(axis=1)}")

# =============================================================================
# SECTION 3: Pandas DataFrames - Data Engineering Powerhouse
# =============================================================================
print("\n\n" + "=" * 80)
print("SECTION 3: Pandas DataFrames - Data Engineering Powerhouse")
print("=" * 80)

# 3.1 Creating DataFrames
print("\n3.1 CREATING DATAFRAMES")
print("-" * 80)

# From dictionary
df = pd.DataFrame({
    'employee_id': ['E001', 'E002', 'E003', 'E004'],
    'name': ['Alice', 'Bob', 'Charlie', 'Diana'],
    'department': ['Engineering', 'Sales', 'Engineering', 'HR'],
    'salary': [75000, 65000, 80000, 70000],
    'years_experience': [3, 5, 7, 4]
})

print("Employee DataFrame:")
print(df)
print(f"\nShape: {df.shape}")
print(f"Columns: {list(df.columns)}")
print(f"Dtypes:\n{df.dtypes}")

# 3.2 DataFrame Selection and Filtering
print("\n\n3.2 DATAFRAME SELECTION AND FILTERING")
print("-" * 80)

# Column selection
print("Single column (Series):")
print(df['name'])

print("\nMultiple columns (DataFrame):")
print(df[['name', 'salary']])

# Row selection
print("\nRow by index (iloc):")
print(df.iloc[0])

print("\nRow by label (loc):")
print(df.loc[df['employee_id'] == 'E001'])

# Boolean filtering
high_earners = df[df['salary'] > 70000]
print("\nHigh earners (>70k):")
print(high_earners)

# Multiple conditions
experienced_engineers = df[
    (df['department'] == 'Engineering') & 
    (df['years_experience'] > 5)
]
print("\nExperienced Engineers:")
print(experienced_engineers)

# 3.3 DataFrame Transformations
print("\n\n3.3 DATAFRAME TRANSFORMATIONS")
print("-" * 80)

# Add new columns
df['salary_per_year'] = df['salary'] / df['years_experience']
df['bonus'] = df['salary'] * 0.1

print("With new columns:")
print(df[['name', 'salary', 'salary_per_year', 'bonus']])

# Apply functions
df['salary_category'] = df['salary'].apply(
    lambda x: 'High' if x > 75000 else 'Medium' if x > 65000 else 'Low'
)

print("\nWith salary category:")
print(df[['name', 'salary', 'salary_category']])

# 3.4 Grouping and Aggregation
print("\n\n3.4 GROUPING AND AGGREGATION")
print("-" * 80)

# Group by department
dept_stats = df.groupby('department').agg({
    'salary': ['mean', 'min', 'max'],
    'years_experience': 'mean'
})

print("Department statistics:")
print(dept_stats)

# =============================================================================
# SECTION 4: Performance Comparison
# =============================================================================
print("\n\n" + "=" * 80)
print("SECTION 4: Performance Comparison")
print("=" * 80)

# Compare list vs NumPy performance
size = 100000

# Using Python lists
python_list = list(range(size))
start = time.time()
result_list = [x * 2 for x in python_list]
list_time = time.time() - start

# Using NumPy
numpy_array = np.arange(size)
start = time.time()
result_numpy = numpy_array * 2
numpy_time = time.time() - start

print(f"\nOperation: Multiply {size:,} elements by 2")
print(f"Python list: {list_time:.6f} seconds")
print(f"NumPy array: {numpy_time:.6f} seconds")
print(f"NumPy is {list_time/numpy_time:.2f}x faster!")

# =============================================================================
# SECTION 5: Best Practices Summary
# =============================================================================
print("\n\n" + "=" * 80)
print("SECTION 5: Best Practices Summary")
print("=" * 80)

best_practices = """
1. CHOOSE THE RIGHT DATA STRUCTURE:
   - Lists: Mutable sequences, general-purpose
   - Tuples: Immutable sequences, safer for constants
   - Dicts: Fast key-value lookups
   - Sets: Unique elements, fast membership testing
   - NumPy Arrays: Numerical computations
   - Pandas DataFrames: Tabular data analysis

2. PERFORMANCE TIPS:
   - Use list comprehensions instead of loops
   - Use NumPy for numerical operations
   - Use Pandas for tabular data
   - Avoid growing data structures in loops
   - Use vectorized operations when possible

3. MEMORY EFFICIENCY:
   - Use generators for large datasets
   - Consider data types (int8 vs int64)
   - Delete unused large objects
   - Use chunking for very large files

4. CODE QUALITY:
   - Use type hints
   - Write docstrings
   - Follow naming conventions
   - Keep functions small and focused
   - Use meaningful variable names

5. COMMON PITFALLS TO AVOID:
   - Don't modify lists while iterating
   - Don't use mutable default arguments
   - Don't ignore data types
   - Don't assume data is clean
   - Don't optimize prematurely
"""

print(best_practices)

# =============================================================================
# EXERCISES
# =============================================================================
print("\n" + "=" * 80)
print("EXERCISES - Test Your Knowledge")
print("=" * 80)

exercises = """
EXERCISE 1: Data Structure Selection
-------------------------------------
Given the following scenarios, choose the best data structure:
a) Store unique customer IDs
b) Store configuration key-value pairs
c) Store a time series of 1M sensor readings
d) Store database query results with column names
e) Store latitude/longitude pairs

EXERCISE 2: Performance Optimization
-------------------------------------
Optimize this code using NumPy:

    data = []
    for i in range(10000):
        data.append(i * 2 + 5)
    result = sum(data) / len(data)

EXERCISE 3: DataFrame Operations
---------------------------------
Given a DataFrame with columns: ['date', 'product', 'sales', 'region']
Write code to:
a) Find the top 3 products by total sales
b) Calculate average sales per region
c) Add a column for sales_category (High/Medium/Low)

EXERCISE 4: Data Transformation
--------------------------------
Convert this nested list to a DataFrame with proper column names:
data = [['Alice', 25, 'NY'], ['Bob', 30, 'CA'], ['Charlie', 35, 'TX']]

EXERCISE 5: Real-World Scenario
--------------------------------
You have a list of 1 million transaction records.
Each record is a tuple: (timestamp, user_id, amount, category)
- Find total amount per category
- Find top 10 users by transaction count
- Calculate average transaction amount per hour
"""

print(exercises)

print("\n" + "=" * 80)
print("END OF LESSON 1")
print("=" * 80)
print("\nNext: Lesson 2 - Pandas & NumPy Advanced Techniques")
