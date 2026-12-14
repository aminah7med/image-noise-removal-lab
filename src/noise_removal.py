# Import the libraries we need
import cv2
import numpy as np
import matplotlib.pyplot as plt

# Path of the noisy image
path = r"data/sample_images/salt_and_pepper.png"

# Read the image as grayscale
image = cv2.imread(path, 0)
if image is None:
    raise FileNotFoundError("check path")

# Make the kernel for erode and dilate
kernel = np.ones((3, 3), np.uint8)

# Mean filter
mean = cv2.blur(image, (3, 3))

# Gaussian filter
gaussian = cv2.GaussianBlur(image, (3, 3), 0)

# Median filter
median = cv2.medianBlur(image, 3)

# Min filter
min_filter = cv2.erode(image, kernel)

# Max filter
max_filter = cv2.dilate(image, kernel)

# Opening
opening = cv2.morphologyEx(image, cv2.MORPH_OPEN, kernel)

# Closing
closing = cv2.morphologyEx(image, cv2.MORPH_CLOSE, kernel)

# Put all the images in one list
results = [("Original", image), ("Mean", mean), ("Gaussian", gaussian),
           ("Median", median), ("Min", min_filter), ("Max", max_filter),
           ("Opening", opening), ("Closing", closing)]

# Show all the images side by side and save them in results folder
plt.figure(figsize=(12, 8))
for i, (title, img) in enumerate(results, 1):
    plt.subplot(2, 4, i)
    plt.imshow(img, cmap="gray", vmin=0, vmax=255)
    plt.title(title)
    plt.axis("off")
    cv2.imwrite("results/" + title.lower() + ".png", img)
plt.show()
