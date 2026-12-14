# Import the libraries we need
import tkinter as tk
from tkinter import filedialog
import cv2
import numpy as np
import matplotlib.pyplot as plt


# This function runs when we click the "Choose Image" button
def choose_image():
    # Open a window to choose the image
    path = filedialog.askopenfilename(title="Choose an image")
    if not path:
        return

    # Read the image as grayscale
    image = cv2.imread(path, 0)
    if image is None:
        label.config(text="Could not read this image")
        return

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


# Make the main window
window = tk.Tk()
window.title("Image Noise Removal Laboratory - Team 13")
window.geometry("420x180")

# Add the title text
tk.Label(window, text="Image Noise Removal Laboratory", font=("Arial", 14, "bold")).pack(pady=15)

# Add the button to choose the image
tk.Button(window, text="Choose Image", font=("Arial", 12), command=choose_image).pack(pady=10)

# Add a small text under the button
label = tk.Label(window, text="No image chosen yet")
label.pack(pady=10)

# Keep the window open
window.mainloop()
