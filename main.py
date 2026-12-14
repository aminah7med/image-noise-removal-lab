# Import the libraries we need
import os
import tkinter as tk
from tkinter import filedialog

import cv2
import numpy as np
import matplotlib.pyplot as plt


# Add the three noise types at low, medium and high intensities
def add_noise(image):
    np.random.seed(0)
    noisy_images = {}
    for name, value in [("low", 10), ("medium", 25), ("high", 50)]:
        # Gaussian noise
        noisy_images[("Gaussian", name)] = np.clip(
            image.astype(int) + np.random.normal(0, value, image.shape), 0, 255).astype(np.uint8)

        # Salt and pepper noise
        salt_pepper = image.copy()
        noise = np.random.random(image.shape)
        salt_pepper[noise < value / 500] = 0
        salt_pepper[noise > 1 - value / 500] = 255
        noisy_images[("Salt and Pepper", name)] = salt_pepper

        # Speckle noise
        noisy_images[("Speckle", name)] = np.clip(
            image + image * np.random.normal(0, value / 100, image.shape), 0, 255).astype(np.uint8)
    return noisy_images


# Apply the filters from the sections (Lab 4 and Lab 11)
def apply_filters(image):
    kernel = np.ones((3, 3), np.uint8)
    return [
        ("Mean", cv2.blur(image, (3, 3))),
        ("Gaussian", cv2.GaussianBlur(image, (3, 3), 0)),
        ("Median", cv2.medianBlur(image, 3)),
        ("Min", cv2.erode(image, kernel)),
        ("Max", cv2.dilate(image, kernel)),
        ("Opening", cv2.morphologyEx(image, cv2.MORPH_OPEN, kernel)),
        ("Closing", cv2.morphologyEx(image, cv2.MORPH_CLOSE, kernel)),
    ]


# PSNR measures how close an image is to the clean image (higher is better)
def psnr(clean, image):
    mse = np.mean((clean.astype(float) - image.astype(float)) ** 2)
    if mse == 0:
        return 100
    return 10 * np.log10(255 ** 2 / mse)


# This function runs when we click the "Choose Image" button
def choose_image():
    # Open a window to choose the clean image
    path = filedialog.askopenfilename(title="Choose a clean image")
    if not path:
        return

    # Read the image as grayscale
    clean = cv2.imread(path, 0)
    if clean is None:
        label.config(text="Could not read this image")
        return
    label.config(text=os.path.basename(path))

    # Add every noise type at every intensity
    noisy_images = add_noise(clean)

    # Compare every filter with PSNR and find the best filter for each noise type
    os.makedirs("results", exist_ok=True)
    lines = []
    best = {}
    for (noise_name, intensity), noisy in noisy_images.items():
        scores = [(psnr(clean, filtered), filter_name)
                  for filter_name, filtered in apply_filters(noisy)]
        scores.sort(reverse=True)
        lines.append(f"{noise_name} ({intensity}): noisy PSNR = {psnr(clean, noisy):.2f}, "
                     f"best filter = {scores[0][1]} (PSNR = {scores[0][0]:.2f})")
        best.setdefault(noise_name, []).append(scores[0][1])

    # Write the summary in a text file and show it in the window
    summary = "\n".join(lines)
    with open("results/summary.txt", "w") as file:
        file.write(summary)
    print(summary)
    label.config(text="  |  ".join(
        f"{noise}: best is {max(set(names), key=names.count)}"
        for noise, names in best.items()))

    # Show a comparison grid: clean, noisy and filtered images (medium intensity)
    plt.figure(figsize=(16, 7))
    row = 0
    for noise_name in ["Gaussian", "Salt and Pepper", "Speckle"]:
        noisy = noisy_images[(noise_name, "medium")]
        images = [("Clean", clean), ("Noisy", noisy)] + apply_filters(noisy)
        for column, (title, img) in enumerate(images, 1):
            plt.subplot(3, 9, row * 9 + column)
            plt.imshow(img, cmap="gray", vmin=0, vmax=255)
            plt.title(f"{noise_name}\n{title}" if column == 2 else title, fontsize=8)
            plt.axis("off")
        row += 1
    plt.tight_layout()
    plt.show()


# Make the main window
window = tk.Tk()
window.title("Image Noise Removal Laboratory - Team 13")
window.geometry("700x180")

# Add the title text
tk.Label(window, text="Image Noise Removal Laboratory", font=("Arial", 14, "bold")).pack(pady=15)

# Add the button to choose the image
tk.Button(window, text="Choose Clean Image", font=("Arial", 12), command=choose_image).pack(pady=10)

# Add a small text under the button
label = tk.Label(window, text="No image chosen yet")
label.pack(pady=10)

# Keep the window open
window.mainloop()
