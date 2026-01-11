import pandas as pd
import numpy as np

print("=" * 60)
print("PANDAS DATAFRAME CREATION TUTORIAL")
print("=" * 60)

# ============================================================================
# METHOD 1: Create DataFrame from a Dictionary
# ============================================================================
print("\n1. Creating DataFrame from Dictionary:")
print("-" * 60)

# Dictionary with column names as keys and lists as values
data_dict = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David'],
    'Age': [25, 30, 35, 40],
    'City': ['New York', 'London', 'Paris', 'Tokyo'],
    'Salary': [50000, 60000, 70000, 80000]
}

df1 = pd.DataFrame(data_dict)
print("DataFrame from dictionary:")
print(df1)
print(f"\nDataFrame Type: {type(df1)}")
print(f"Shape: {df1.shape} (rows, columns)")

# ============================================================================
# METHOD 2: Create DataFrame from List of Lists
# ============================================================================
print("\n\n2. Creating DataFrame from List of Lists:")
print("-" * 60)

# List of lists with explicit column names
data_list = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

df2 = pd.DataFrame(data_list, columns=['Column1', 'Column2', 'Column3'])
print("DataFrame from list of lists:")
print(df2)

# ============================================================================
# METHOD 3: Create DataFrame from NumPy Array
# ============================================================================
print("\n\n3. Creating DataFrame from NumPy Array:")
print("-" * 60)

# NumPy array with column names
np_array = np.array([[10, 20, 30],
                     [40, 50, 60],
                     [70, 80, 90]])

df3 = pd.DataFrame(np_array, columns=['A', 'B', 'C'])
print("DataFrame from NumPy array:")
print(df3)

# ============================================================================
# METHOD 4: Create DataFrame from List of Dictionaries
# ============================================================================
print("\n\n4. Creating DataFrame from List of Dictionaries:")
print("-" * 60)

# Each dictionary represents a row
data_list_dict = [
    {'Product': 'Laptop', 'Price': 1200, 'Quantity': 5},
    {'Product': 'Mouse', 'Price': 25, 'Quantity': 50},
    {'Product': 'Keyboard', 'Price': 75, 'Quantity': 30}
]

df4 = pd.DataFrame(data_list_dict)
print("DataFrame from list of dictionaries:")
print(df4)

# ============================================================================
# METHOD 5: Create DataFrame with Index
# ============================================================================
print("\n\n5. Creating DataFrame with Custom Index:")
print("-" * 60)

data = {
    'Temperature': [72, 75, 68, 80],
    'Humidity': [65, 70, 60, 75]
}

df5 = pd.DataFrame(data, index=['Monday', 'Tuesday', 'Wednesday', 'Thursday'])
print("DataFrame with custom index:")
print(df5)

# ============================================================================
# METHOD 6: Create Empty DataFrame and Add Columns
# ============================================================================
print("\n\n6. Creating Empty DataFrame and Adding Columns:")
print("-" * 60)

# Create empty DataFrame
df6 = pd.DataFrame()

# Add columns one by one
df6['ID'] = [101, 102, 103]
df6['Name'] = ['John', 'Jane', 'Joe']
df6['Score'] = [85, 92, 78]

print("DataFrame created by adding columns:")
print(df6)

# ============================================================================
# METHOD 7: Create DataFrame from Series
# ============================================================================
print("\n\n7. Creating DataFrame from Series:")
print("-" * 60)

# Create Series
series1 = pd.Series([10, 20, 30, 40], name='Values1')
series2 = pd.Series([50, 60, 70, 80], name='Values2')

# Combine Series into DataFrame
df7 = pd.DataFrame({'Series1': series1, 'Series2': series2})
print("DataFrame from Series:")
print(df7)

# ============================================================================
# CONVERTING DATAFRAME TO OTHER FORMATS
# ============================================================================
print("\n\n8. Converting DataFrame to Other Formats:")
print("-" * 60)

# Using df1 from earlier
print("Original DataFrame:")
print(df1.head())

# Convert to NumPy array
df_to_numpy = df1.to_numpy()
print(f"\nDataFrame to NumPy array type: {type(df_to_numpy)}")
print("First row:", df_to_numpy[0])

# Convert to dictionary
df_to_dict = df1.to_dict()
print(f"\nDataFrame to Dictionary type: {type(df_to_dict)}")
print("Dictionary keys:", df_to_dict.keys())

# Convert to list
df_to_list = df1.values.tolist()
print(f"\nDataFrame to List type: {type(df_to_list)}")
print("First row:", df_to_list[0])

# ============================================================================
# COMMON DATAFRAME OPERATIONS
# ============================================================================
print("\n\n9. Common DataFrame Operations:")
print("-" * 60)

# Create sample DataFrame
df_ops = pd.DataFrame({
    'Column1': [10, 20, 30, 40, 50],
    'Column2': [15, 25, 35, 45, 55],
    'Column3': [5, 10, 15, 20, 25]
})

print("Sample DataFrame:")
print(df_ops)

# Basic statistics
print("\nDataFrame Info:")
print(f"Shape: {df_ops.shape}")
print(f"Columns: {list(df_ops.columns)}")
print(f"Data types:\n{df_ops.dtypes}")

print("\nBasic Statistics:")
print(df_ops.describe())

# Column operations
print("\nMean of each column:")
print(df_ops.mean())

print("\nSum of each column:")
print(df_ops.sum())

# ============================================================================
# FIXING THE ORIGINAL CODE
# ============================================================================
print("\n\n10. Corrected Version of Original Code:")
print("-" * 60)

import time

# CORRECT WAY: Use pd.DataFrame() instead of dataframe()
df_correct = pd.DataFrame({
    'Column1': [10, 20, 30],
    'Column2': [40, 50, 60],
    'Column3': [70, 80, 90]
})

print("Correctly created DataFrame:")
print(df_correct)

# Convert DataFrame to NumPy array
df_np = df_correct.to_numpy()
print(f"\nDataFrame to NumPy Array Type: {type(df_np)}")
print(df_np)

# Get shape
n_rows, n_cols = df_np.shape
print(f"\nNumber of Rows: {n_rows}")
print(f"Number of Columns: {n_cols}")

# Iterate through columns and calculate statistics
start = time.time()
for i in range(n_cols):
    col_data = df_np[:, i]
    col_mean = np.mean(col_data)
    col_std = np.std(col_data)
    print(f"Column {i} - Mean: {col_mean:.2f}, Std Dev: {col_std:.2f}")

end = time.time()
print(f"\nExecution time: {end - start:.6f} seconds")

print("\n" + "=" * 60)
print("END OF TUTORIAL")
print("=" * 60)
