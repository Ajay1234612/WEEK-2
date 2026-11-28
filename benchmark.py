import numpy as np
import random
import time

# Generate 10^7 random numbers
n = 10**7

a = np.random.rand(n)
b = np.random.rand(n)

# Convert NumPy arrays to Python lists
list_a = a.tolist()
list_b = b.tolist()

# Pure Python loop
start = time.time()

total = 0.0

for i in range(n):
    difference = list_a[i] - list_b[i]
    total += difference * difference

python_distance = total ** 0.5

end = time.time()

python_time = end - start

print("Python loop distance:", python_distance)
print("Python loop time:", python_time, "seconds")

# NumPy vectorized calculation
start = time.time()

numpy_distance = np.linalg.norm(a - b)

end = time.time()

numpy_time = end - start

print("NumPy distance:", numpy_distance)
print("NumPy time:", numpy_time, "seconds")

print("Speedup:", python_time / numpy_time)