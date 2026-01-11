import numpy as np
import pandas as pd
import time

# Create a NumPy array, convert to list and tuple, and print types and contents
df_array = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
df_list = df_array.tolist()
df_tuple = tuple(map(tuple, df_array))
print("Array Type:", type(df_array)) 
print(df_array)
print("List Type:", type(df_list))    
print(df_list)
print("Tuple Type:", type(df_tuple))
print(df_tuple)
# Output:
# Array Type: <class 'numpy.ndarray'>       
# [[1 2 3]
# [4 5 6]
# [7 8 9]]
# List Type: <class 'list'> 
# [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
# Tuple Type: <class 'tuple'>
# ((1, 2, 3), (4, 5, 6), (7, 8, 9))
# End of code
# The code above demonstrates how to convert a NumPy array into a list and a tuple, and prints the types and contents of each data structure.
# This is useful for understanding data structure conversions in Python.
# # Note: Ensure that NumPy is installed in your Python environment to run this code.
# # You can install it using pip if you haven't already:
# # pip install numpy

#Define a DataFrame and convert it to a NumPy array
df = pd.DataFrame({'Column1': [10, 20, 30],
'Column2': [40, 50, 60],
'Column3': [70, 80, 90]}, index=['Row1', 'Row2', 'Row3'])

df_np = df.to_numpy()
print("DataFrame to NumPy Array Type:", type(df_np))
print(df_np)
# DataFrame to NumPy Array Type: <class 'numpy.ndarray'>
n_rows, n_cols = df_np.shape
print("Number of Rows:", n_rows)    
print("Number of Columns:", n_cols)
# Number of Rows: 3
# Number of Columns: 3
start = time.time()
for i in range(n_cols):
    for item in df_np[:, i] :
        pass
end = time.time()
print(f"Time taken to iterate through columns: {end - start} seconds")
for i in range(n_cols):
    col_data = df_np[:, i]
    col_mean = np.mean(col_data)
    col_std = np.std(col_data)
    print(f"Column {i} - Mean: {col_mean}, Std Dev: {col_std}")

