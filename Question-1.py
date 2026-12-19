# NumPy Program - Replace the Second Column in a 2D Array
import numpy as np

rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns (at least 2): "))

print("Enter the 2D array elements row by row (space-separated):")
data = []
for i in range(rows):
    row = list(map(int, input(f"Row {i + 1}: ").split()))
    data.append(row)

arr = np.array(data)
new_col = np.array(list(map(int, input(f"Enter {rows} elements for the new second column (space-separated): ").split())))

deleted = np.delete(arr, 1, axis=1)
updated = np.insert(deleted, 1, new_col, axis=1)

print("\nOriginal Array:")
print(arr)
print("\nUpdated Array (second column replaced):")
print(updated)
