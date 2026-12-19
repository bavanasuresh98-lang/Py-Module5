# NumPy Program - Column-wise Sorting of a 2D Array
import numpy as np

rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))

print("Enter the 2D array elements row by row (space-separated):")
data = []
for i in range(rows):
    row = list(map(int, input(f"Row {i + 1}: ").split()))
    data.append(row)

arr = np.array(data)
sorted_arr = np.sort(arr, axis=0)

print("\nOriginal Array:")
print(arr)
print("\nColumn-wise Sorted Array:")
print(sorted_arr)
