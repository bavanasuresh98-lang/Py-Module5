# NumPy Program - Find Indices Where x >= y
import numpy as np

x = np.array([3, 5, 2, 8, 6])
y = np.array([2, 5, 4, 7, 9])

print("Array x:", x)
print("Array y:", y)
print("x > y :", x > y)
print("x == y:", x == y)

indices = np.where((x > y) | (x == y))
print("Indices where x >= y:", indices[0])
