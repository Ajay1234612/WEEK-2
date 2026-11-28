import numpy as np
# Coordinates of 3 points
points = np.array([
    [1, 2],
    [4, 6],
    [7, 8]
])

# Calculate pairwise differences using broadcasting
diff = points[:, np.newaxis, :] - points[np.newaxis, :, :]

# Square the differences and sum along coordinate axis
squared_distances = np.sum(diff ** 2, axis=2)

# Take square root to get Euclidean distances
distance_matrix = np.sqrt(squared_distances)

print("Pairwise distance matrix:")
print(distance_matrix)
