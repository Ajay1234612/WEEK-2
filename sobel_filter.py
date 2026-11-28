
import numpy as np
from PIL import Image
from pathlib import Path

# Create the images folder if it doesn't exist
Path("images").mkdir(exist_ok=True)

# Create a sample grayscale image
gray = np.zeros((256, 256), dtype=np.uint8)

# Add bright shapes using 2D slicing
gray[60:190, 70:180] = 220
gray[110:140, 20:230] = 120

# Save the input grayscale image
Image.fromarray(gray).save("images/grayscale.png")

# Load grayscale image as a NumPy array
image = np.array(
    Image.open("images/grayscale.png").convert("L"),
    dtype=np.float32
)

# Sobel filter in the x direction
gx = (
    -image[:-2, :-2] + image[:-2, 2:]
    - 2 * image[1:-1, :-2] + 2 * image[1:-1, 2:]
    - image[2:, :-2] + image[2:, 2:]
)

# Sobel filter in the y direction
gy = (
    -image[:-2, :-2] - 2 * image[:-2, 1:-1] - image[:-2, 2:]
    + image[2:, :-2] + 2 * image[2:, 1:-1] + image[2:, 2:]
)

# Calculate edge magnitude
magnitude = np.sqrt(gx ** 2 + gy ** 2)

# Normalize values to 0-255
if magnitude.max() > 0:
    edges = magnitude / magnitude.max() * 255
else:
    edges = magnitude

edges = edges.astype(np.uint8)

# Save edge-detected image
Image.fromarray(edges).save("images/sobel_edges.png")

print("Sobel edge detection completed!")
print("Input image: images/grayscale.png")
print("Output image: images/sobel_edges.png")
