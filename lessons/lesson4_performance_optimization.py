"""
LESSON 4: PERFORMANCE OPTIMIZATION
Efficient data processing and transformation strategies

TRM Cloudata - Data Engineering Training
Target Audience: Mid to Senior Data Engineers
"""

import numpy as np
import pandas as pd
import time
from typing import List, Dict, Callable
import sys
from functools import wraps
import tracemalloc

print("=" * 80)
print("LESSON 4: PERFORMANCE OPTIMIZATION")
print("=" * 80)

# =============================================================================
# SECTION 1: Performance Measurement and Profiling
# =============================================================================
print("\n" + "=" * 80)
print("SECTION 1: Performance Measurement and Profiling")
print("=" * 80)

# 1.1 Time Measurement Decorator
print("\n1.1 TIME MEASUREMENT")
print("-" * 80)

def timer_decorator(func: Callable) -> Callable:
    """Decorator to measure function execution time."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"\n⏱️  {func.__name__} took {end-start:.6f} seconds")
        return result
    return wrapper

# Example usage
@timer_decorator
def process_data_slow(n: int) -> List[int]:
    """Slow implementation using list append."""
    result = []
    for i in range(n):
        result.append(i ** 2)
    return result

@timer_decorator
def process_data_fast(n: int) -> np.ndarray:
    """Fast implementation using NumPy."""
    return np.arange(n) ** 2

print("Comparing slow vs fast implementation:")
_ = process_data_slow(100000)
_ = process_data_fast(100000)

# 1.2 Memory Profiling
print("\n\n1.2 MEMORY PROFILING")
print("-" * 80)

def memory_profiler(func: Callable) -> Callable:
    """Decorator to measure memory usage."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        tracemalloc.start()
        result = func(*args, **kwargs)
        current, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        print(f"\n💾 {func.__name__} - Current: {current/1024/1024:.2f} MB, Peak: {peak/1024/1024:.2f} MB")
        return result
    return wrapper

@memory_profiler
def create_large_list(n: int) -> List[int]:
    """Create a large list."""
    return [i for i in range(n)]

@memory_profiler
def create_large_array(n: int) -> np.ndarray:
    """Create a large NumPy array."""
    return np.arange(n)

print("Comparing memory usage:")
_ = create_large_list(1000000)
_ = create_large_array(1000000)

# =============================================================================
# SECTION 2: Data Structure Optimization
# =============================================================================
print("\n\n" + "=" * 80)
print("SECTION 2: Data Structure Optimization")
print("=" * 80)

# 2.1 Choosing the Right Data Structure
print("\n2.1 CHOOSING THE RIGHT DATA STRUCTURE")
print("-" * 80)

# List vs Set for membership testing
data_list = list(range(10000))
data_set = set(range(10000))
search_values = [9999, 5000, 100]

# List lookup (O(n))
start = time.time()
for val in search_values * 100:
    _ = val in data_list
list_time = time.time() - start

# Set lookup (O(1))
start = time.time()
for val in search_values * 100:
    _ = val in data_set
set_time = time.time() - start

print(f"List lookup: {list_time:.6f} seconds")
print(f"Set lookup: {set_time:.6f} seconds")
print(f"Set is {list_time/set_time:.2f}x faster for membership testing!")

# 2.2 Dictionary vs List for Lookups
print("\n\n2.2 DICTIONARY VS LIST FOR LOOKUPS")
print("-" * 80)

# Create test data
users_list = [{'id': i, 'name': f'User{i}'} for i in range(10000)]
users_dict = {user['id']: user for user in users_list}

# List lookup (must iterate)
start = time.time()
for i in [9999, 5000, 1000]:
    _ = next((u for u in users_list if u['id'] == i), None)
list_lookup_time = time.time() - start

# Dictionary lookup (direct)
start = time.time()
for i in [9999, 5000, 1000]:
    _ = users_dict.get(i)
dict_lookup_time = time.time() - start

print(f"List lookup: {list_lookup_time:.6f} seconds")
print(f"Dict lookup: {dict_lookup_time:.6f} seconds")
print(f"Dictionary is {list_lookup_time/dict_lookup_time:.2f}x faster!")

# =============================================================================
# SECTION 3: Pandas Performance Optimization
# =============================================================================
print("\n\n" + "=" * 80)
print("SECTION 3: Pandas Performance Optimization")
print("=" * 80)

# 3.1 Vectorization vs Iteration
print("\n3.1 VECTORIZATION VS ITERATION")
print("-" * 80)

# Create sample DataFrame
np.random.seed(42)
df = pd.DataFrame({
    'A': np.random.rand(50000),
    'B': np.random.rand(50000),
    'C': np.random.rand(50000)
})

# Method 1: Iterrows (SLOWEST)
start = time.time()
result = []
for idx, row in df.head(5000).iterrows():
    result.append(row['A'] + row['B'] + row['C'])
iterrows_time = time.time() - start

# Method 2: Apply (MEDIUM)
start = time.time()
result = df.head(5000).apply(lambda row: row['A'] + row['B'] + row['C'], axis=1)
apply_time = time.time() - start

# Method 3: Vectorization (FASTEST)
start = time.time()
result = df.head(5000)['A'] + df.head(5000)['B'] + df.head(5000)['C']
vector_time = time.time() - start

# Method 4: NumPy (ALSO FAST)
start = time.time()
result = df.head(5000)[['A', 'B', 'C']].values.sum(axis=1)
numpy_time = time.time() - start

print(f"Iterrows: {iterrows_time:.6f} seconds (AVOID THIS!)")
print(f"Apply: {apply_time:.6f} seconds")
print(f"Vectorization: {vector_time:.6f} seconds")
print(f"NumPy: {numpy_time:.6f} seconds")
print(f"\nVectorization is {iterrows_time/vector_time:.0f}x faster than iterrows!")

# 3.2 Data Type Optimization
print("\n\n3.2 DATA TYPE OPTIMIZATION")
print("-" * 80)

# Create DataFrame with suboptimal types
df_unoptimized = pd.DataFrame({
    'int_col': np.random.randint(0, 100, 100000),
    'float_col': np.random.rand(100000),
    'category_col': np.random.choice(['A', 'B', 'C'], 100000),
    'bool_col': np.random.choice([True, False], 100000),
    'date_col': pd.date_range('2026-01-01', periods=100000, freq='min')
})

print("Original dtypes and memory:")
print(df_unoptimized.dtypes)
print(f"\nMemory usage: {df_unoptimized.memory_usage(deep=True).sum() / 1024 / 1024:.2f} MB")

# Optimize data types
df_optimized = df_unoptimized.copy()
df_optimized['int_col'] = df_optimized['int_col'].astype('int8')
df_optimized['float_col'] = df_optimized['float_col'].astype('float32')
df_optimized['category_col'] = df_optimized['category_col'].astype('category')
df_optimized['bool_col'] = df_optimized['bool_col'].astype('bool')

print("\n\nOptimized dtypes and memory:")
print(df_optimized.dtypes)
print(f"\nMemory usage: {df_optimized.memory_usage(deep=True).sum() / 1024 / 1024:.2f} MB")

memory_reduction = (1 - df_optimized.memory_usage(deep=True).sum() / 
                    df_unoptimized.memory_usage(deep=True).sum()) * 100
print(f"\nMemory reduced by {memory_reduction:.1f}%!")

# 3.3 Query Optimization
print("\n\n3.3 QUERY OPTIMIZATION")
print("-" * 80)

df_query = pd.DataFrame({
    'value': np.random.randint(0, 1000, 100000),
    'category': np.random.choice(['A', 'B', 'C', 'D'], 100000),
    'region': np.random.choice(['North', 'South', 'East', 'West'], 100000)
})

# Traditional boolean indexing
start = time.time()
result = df_query[(df_query['value'] > 500) & 
                  (df_query['category'] == 'A') & 
                  (df_query['region'] == 'North')]
traditional_time = time.time() - start

# Using query method (more readable and often faster)
start = time.time()
result = df_query.query('value > 500 and category == "A" and region == "North"')
query_time = time.time() - start

print(f"Traditional indexing: {traditional_time:.6f} seconds")
print(f"Query method: {query_time:.6f} seconds")

# 3.4 Efficient Groupby Operations
print("\n\n3.4 EFFICIENT GROUPBY OPERATIONS")
print("-" * 80)

df_group = pd.DataFrame({
    'category': np.random.choice(['A', 'B', 'C'], 100000),
    'value1': np.random.rand(100000),
    'value2': np.random.rand(100000)
})

# Single aggregation
start = time.time()
result = df_group.groupby('category')['value1'].sum()
single_time = time.time() - start

# Multiple aggregations (more efficient)
start = time.time()
result = df_group.groupby('category').agg({
    'value1': ['sum', 'mean', 'std'],
    'value2': ['sum', 'mean', 'std']
})
multi_time = time.time() - start

print(f"Single aggregation: {single_time:.6f} seconds")
print(f"Multiple aggregations: {multi_time:.6f} seconds")
print(f"Multiple agg is only {multi_time/single_time:.2f}x the time for 6x the results!")

# =============================================================================
# SECTION 4: I/O Optimization
# =============================================================================
print("\n\n" + "=" * 80)
print("SECTION 4: I/O Optimization")
print("=" * 80)

# 4.1 File Format Comparison
print("\n4.1 FILE FORMAT COMPARISON")
print("-" * 80)

# Create sample data
df_io = pd.DataFrame({
    'id': range(100000),
    'value1': np.random.rand(100000),
    'value2': np.random.rand(100000),
    'category': np.random.choice(['A', 'B', 'C', 'D'], 100000)
})

import tempfile
import os

with tempfile.TemporaryDirectory() as tmpdir:
    csv_file = os.path.join(tmpdir, 'data.csv')
    parquet_file = os.path.join(tmpdir, 'data.parquet')
    
    # CSV write
    start = time.time()
    df_io.to_csv(csv_file, index=False)
    csv_write_time = time.time() - start
    csv_size = os.path.getsize(csv_file) / 1024 / 1024
    
    # Parquet write
    start = time.time()
    df_io.to_parquet(parquet_file, index=False)
    parquet_write_time = time.time() - start
    parquet_size = os.path.getsize(parquet_file) / 1024 / 1024
    
    # CSV read
    start = time.time()
    _ = pd.read_csv(csv_file)
    csv_read_time = time.time() - start
    
    # Parquet read
    start = time.time()
    _ = pd.read_parquet(parquet_file)
    parquet_read_time = time.time() - start
    
    print("\nCSV Format:")
    print(f"  Write: {csv_write_time:.4f}s, Read: {csv_read_time:.4f}s, Size: {csv_size:.2f} MB")
    
    print("\nParquet Format:")
    print(f"  Write: {parquet_write_time:.4f}s, Read: {parquet_read_time:.4f}s, Size: {parquet_size:.2f} MB")
    
    print(f"\nParquet is {csv_size/parquet_size:.1f}x smaller!")
    print(f"Parquet read is {csv_read_time/parquet_read_time:.1f}x faster!")

# 4.2 Chunking for Large Files
print("\n\n4.2 CHUNKING FOR LARGE FILES")
print("-" * 80)

chunking_example = """
# Reading large CSV in chunks (memory efficient)
chunk_size = 10000
chunks = []

for chunk in pd.read_csv('large_file.csv', chunksize=chunk_size):
    # Process each chunk
    processed = chunk[chunk['value'] > 100]
    chunks.append(processed)

# Combine results
result = pd.concat(chunks, ignore_index=True)

Benefits:
- Constant memory usage
- Can process files larger than RAM
- Early termination possible
- Parallel processing potential
"""

print(chunking_example)

# =============================================================================
# SECTION 5: Algorithm Optimization
# =============================================================================
print("\n\n" + "=" * 80)
print("SECTION 5: Algorithm Optimization")
print("=" * 80)

# 5.1 Avoiding Nested Loops
print("\n5.1 AVOIDING NESTED LOOPS")
print("-" * 80)

# Example: Finding matching records between two lists

list1 = [{'id': i, 'value': i * 10} for i in range(1000)]
list2 = [{'id': i, 'score': i * 5} for i in range(500, 1500)]

# BAD: Nested loops O(n*m)
start = time.time()
matches_slow = []
for item1 in list1:
    for item2 in list2:
        if item1['id'] == item2['id']:
            matches_slow.append({**item1, **item2})
nested_time = time.time() - start

# GOOD: Using dictionary O(n+m)
start = time.time()
dict2 = {item['id']: item for item in list2}
matches_fast = []
for item1 in list1:
    if item1['id'] in dict2:
        matches_fast.append({**item1, **dict2[item1['id']]})
dict_time = time.time() - start

print(f"Nested loops (O(n*m)): {nested_time:.6f} seconds")
print(f"Using dictionary (O(n+m)): {dict_time:.6f} seconds")
print(f"Dictionary approach is {nested_time/dict_time:.0f}x faster!")

# 5.2 List Comprehensions vs Loops
print("\n\n5.2 LIST COMPREHENSIONS VS LOOPS")
print("-" * 80)

data = range(100000)

# Using append in loop
start = time.time()
result_loop = []
for i in data:
    if i % 2 == 0:
        result_loop.append(i * 2)
loop_time = time.time() - start

# Using list comprehension
start = time.time()
result_comp = [i * 2 for i in data if i % 2 == 0]
comp_time = time.time() - start

print(f"Loop with append: {loop_time:.6f} seconds")
print(f"List comprehension: {comp_time:.6f} seconds")
print(f"List comprehension is {loop_time/comp_time:.1f}x faster!")

# 5.3 Generator Expressions for Memory Efficiency
print("\n\n5.3 GENERATOR EXPRESSIONS")
print("-" * 80)

generator_example = """
# List comprehension (loads all in memory)
squares_list = [x**2 for x in range(1000000)]

# Generator expression (lazy evaluation)
squares_gen = (x**2 for x in range(1000000))

# Use generator when:
- Processing items one at a time
- Working with large datasets
- Don't need random access
- Want to pipeline operations

Example:
sum(x**2 for x in range(1000000) if x % 2 == 0)
# Only one value in memory at a time!
"""

print(generator_example)

# =============================================================================
# SECTION 6: Caching and Memoization
# =============================================================================
print("\n\n" + "=" * 80)
print("SECTION 6: Caching and Memoization")
print("=" * 80)

from functools import lru_cache

print("\n6.1 MEMOIZATION WITH LRU_CACHE")
print("-" * 80)

# Without cache
def fibonacci_slow(n):
    if n < 2:
        return n
    return fibonacci_slow(n-1) + fibonacci_slow(n-2)

# With cache
@lru_cache(maxsize=None)
def fibonacci_fast(n):
    if n < 2:
        return n
    return fibonacci_fast(n-1) + fibonacci_fast(n-2)

# Compare performance
n = 30

start = time.time()
result_slow = fibonacci_slow(n)
slow_time = time.time() - start

start = time.time()
result_fast = fibonacci_fast(n)
fast_time = time.time() - start

print(f"Without cache: {slow_time:.6f} seconds")
print(f"With cache: {fast_time:.6f} seconds")
print(f"Caching is {slow_time/fast_time:.0f}x faster!")

# =============================================================================
# SECTION 7: Parallel Processing
# =============================================================================
print("\n\n" + "=" * 80)
print("SECTION 7: Parallel Processing")
print("=" * 80)

parallel_example = """
# Using multiprocessing for CPU-bound tasks
from multiprocessing import Pool

def process_item(item):
    # CPU-intensive operation
    return item ** 2

# Sequential processing
results = [process_item(i) for i in range(1000)]

# Parallel processing
with Pool(processes=4) as pool:
    results = pool.map(process_item, range(1000))

# When to use:
- CPU-bound operations
- Independent tasks
- Large datasets
- Computationally expensive functions

# When NOT to use:
- I/O-bound operations (use async instead)
- Small datasets (overhead > benefit)
- Shared state requirements
"""

print(parallel_example)

# =============================================================================
# SECTION 8: Best Practices Summary
# =============================================================================
print("\n\n" + "=" * 80)
print("SECTION 8: Best Practices Summary")
print("=" * 80)

best_practices = """
1. MEASUREMENT FIRST
--------------------
✓ Profile before optimizing
✓ Measure both time and memory
✓ Focus on bottlenecks
✓ Set performance benchmarks
✓ Monitor in production

2. DATA STRUCTURES
------------------
✓ Use sets for membership testing
✓ Use dictionaries for lookups
✓ Choose appropriate dtypes in Pandas
✓ Use NumPy for numerical operations
✓ Consider memory vs speed tradeoffs

3. PANDAS OPTIMIZATION
----------------------
✓ ALWAYS use vectorization over iteration
✓ Optimize dtypes (int8, int16, category)
✓ Use query() for complex filters
✓ Avoid chained indexing
✓ Use inplace=False (contrary to intuition, often faster)

4. I/O OPTIMIZATION
-------------------
✓ Use Parquet over CSV for large datasets
✓ Use chunking for files larger than RAM
✓ Read only columns you need
✓ Use compression appropriately
✓ Consider database connections pooling

5. ALGORITHM SELECTION
----------------------
✓ Avoid nested loops - use dictionaries
✓ Use list comprehensions
✓ Consider algorithmic complexity (O(n) vs O(n²))
✓ Use appropriate data structures
✓ Cache expensive computations

6. MEMORY MANAGEMENT
--------------------
✓ Use generators for large sequences
✓ Delete large objects when done
✓ Use del to free memory explicitly
✓ Monitor memory usage
✓ Use memory-efficient dtypes

7. PARALLEL PROCESSING
----------------------
✓ Use multiprocessing for CPU-bound tasks
✓ Use threading for I/O-bound tasks
✓ Consider overhead of parallelization
✓ Pool connections and resources
✓ Handle exceptions in parallel code

8. GENERAL PRINCIPLES
---------------------
✓ "Premature optimization is the root of all evil" - Donald Knuth
✓ Write clear code first, optimize later
✓ Profile to find real bottlenecks
✓ Document performance assumptions
✓ Test performance after changes
"""

print(best_practices)

# =============================================================================
# EXERCISES
# =============================================================================
print("\n" + "=" * 80)
print("EXERCISES - Test Your Knowledge")
print("=" * 80)

exercises = """
EXERCISE 1: Profile and Optimize
---------------------------------
Given this slow function, profile it and optimize:

def process_data(data):
    result = []
    for item in data:
        if item['value'] > 100:
            squared = item['value'] ** 2
            result.append({'id': item['id'], 'result': squared})
    return result

Tasks:
a) Time the function with 100,000 records
b) Identify bottlenecks
c) Rewrite using Pandas/NumPy
d) Measure improvement

EXERCISE 2: Memory Optimization
--------------------------------
You have a DataFrame with 10M rows:
- id: int64
- category: object (10 unique values)
- status: object ('active'/'inactive')
- value: float64 (range 0-100)

Tasks:
a) Measure current memory usage
b) Optimize data types
c) Calculate memory reduction
d) Verify data integrity

EXERCISE 3: I/O Optimization
-----------------------------
You need to process a 10GB CSV file:
Tasks:
a) Implement chunked reading
b) Convert to Parquet format
c) Compare read speeds
d) Implement column selection

EXERCISE 4: Algorithm Optimization
-----------------------------------
Optimize this matching logic:

users = [{'id': i, 'name': f'User{i}'} for i in range(10000)]
orders = [{'user_id': i, 'amount': i*10} for i in range(5000)]

# Find all users with orders
result = []
for user in users:
    user_orders = [o for o in orders if o['user_id'] == user['id']]
    if user_orders:
        result.append({
            'user': user,
            'total': sum(o['amount'] for o in user_orders)
        })

EXERCISE 5: Comprehensive Optimization
---------------------------------------
Create a complete optimization strategy for:
- Daily processing of 1TB of log data
- Extracting specific patterns
- Aggregating by multiple dimensions
- Writing results to database

Include:
a) Data format selection
b) Processing strategy (batch/stream)
c) Parallelization approach
d) Memory management
e) Error handling
f) Monitoring plan
"""

print(exercises)

print("\n" + "=" * 80)
print("END OF LESSON 4")
print("=" * 80)
print("\nNext: Lesson 5 - Production-Ready Code")
