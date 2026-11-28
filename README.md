# Week 2: High-Performance Vectorized Computing with NumPy

## Completed Challenges

1. Benchmark Euclidean distance using a pure Python loop and NumPy.
2. Calculate a pairwise Euclidean distance matrix using broadcasting.
3. Implement a 3×3 Sobel edge-detection filter using 2D slicing.
4. Calculate Ordinary Least Squares (OLS) weights using `np.linalg.pinv()` and `np.dot()`.

## Benchmark Results

- Number of elements: 10,000,000
- Python loop time: 1.54 seconds
- NumPy time: 64.3 milliseconds
- NumPy speedup: approximately 23.95×

Both implementations produced matching Euclidean distance results.

## Technologies Used

- Python 3.14.3
- NumPy 2.4.2
- Pillow 12.3.0
- Jupyter Notebook

## Output Images

- `images/grayscale.png` — generated grayscale input image
- `images/sobel_edges.png` — Sobel edge-detection result