# Import the libraries we need
import cv2
import numpy as np

# Read the clean image as grayscale
image = cv2.imread("data/sample_images/cameraman.png", 0)
if image is None:
    raise FileNotFoundError("check path")

# Fix the random seed so the results are the same every time
np.random.seed(0)

# The three noise intensities: low, medium and high
intensities = {"low": 10, "medium": 25, "high": 50}

for name, value in intensities.items():
    # Gaussian noise: add random values to every pixel
    gaussian = np.clip(image.astype(int) + np.random.normal(0, value, image.shape), 0, 255).astype(np.uint8)
    cv2.imwrite(f"data/sample_images/gaussian_{name}.png", gaussian)

    # Salt and pepper noise: random white and black dots
    salt_pepper = image.copy()
    noise = np.random.random(image.shape)
    salt_pepper[noise < value / 500] = 0
    salt_pepper[noise > 1 - value / 500] = 255
    cv2.imwrite(f"data/sample_images/salt_and_pepper_{name}.png", salt_pepper)

    # Speckle noise: multiply every pixel by random values
    speckle = np.clip(image + image * np.random.normal(0, value / 100, image.shape), 0, 255).astype(np.uint8)
    cv2.imwrite(f"data/sample_images/speckle_{name}.png", speckle)

# Print a message when we finish
print("Noisy images saved in data/sample_images/")
