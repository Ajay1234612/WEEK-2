
import numpy as np

# Input data: study hours
X = np.array([
    [1, 1],
    [1, 2],
    [1, 3],
    [1, 4],
    [1, 5]
], dtype=float)

# Output data: marks
y = np.array([35, 40, 50, 60, 65], dtype=float)

# Calculate pseudoinverse of X transpose dot X
X_transpose = X.T

XTX = np.dot(X_transpose, X)

XTX_pinv = np.linalg.pinv(XTX)

# Calculate X transpose dot y
XTy = np.dot(X_transpose, y)

# Calculate OLS weights
theta = np.dot(XTX_pinv, XTy)

print("OLS weights:")
print(theta)

# Predict marks
predictions = np.dot(X, theta)

print("Predicted marks:")
print(predictions)
