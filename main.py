# Import the libraries we need
import os
import tkinter as tk
from tkinter import filedialog

import cv2
import numpy as np
import matplotlib.pyplot as plt

# Store the selected clean image and generated noisy images
selected_image = None
noisy_images = {}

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
# Choose Image Function
def choose_image():

    global selected_image, noisy_images

    path = filedialog.askopenfilename(
        title="Choose a clean image",
        filetypes=[("Images", "*.png *.jpg *.jpeg *.bmp")]
    )

    if not path:
        return

    # Read image as grayscale
    selected_image = cv2.imread(path, 0)

    if selected_image is None:
        label.config(text="Could not read this image")
        return

    # Generate all noise types and intensities
    noisy_images = add_noise(selected_image)

    label.config(text=os.path.basename(path))

    # Compare every filter with PSNR and write the summary
    os.makedirs("results", exist_ok=True)
    lines = []
    for (noise_name, intensity), noisy in noisy_images.items():
        scores = [(psnr(selected_image, filtered), filter_name)
                  for filter_name, filtered in apply_filters(noisy)]
        scores.sort(reverse=True)
        lines.append(f"{noise_name} ({intensity}): noisy PSNR = {psnr(selected_image, noisy):.2f}, "
                     f"best filter = {scores[0][1]} (PSNR = {scores[0][0]:.2f})")
    with open("results/summary.txt", "w") as file:
        file.write("\n".join(lines))
    print("\n".join(lines))

    # Show dashboard buttons after selecting image
    for widget in dashboard_frame.winfo_children():
        widget.destroy()

    tk.Label(
        dashboard_frame,
        text="Choose Noise Type",
        font=("Arial", 13, "bold")
    ).pack(pady=10)

    for noise_type in ["Gaussian", "Salt and Pepper", "Speckle"]:

        tk.Button(
            dashboard_frame,
            text=noise_type,
            width=25,
            font=("Arial", 11),
            command=lambda n=noise_type: show_noise_category(n)
        ).pack(pady=5)

# Display selected noise category
def show_noise_category(noise_type):

    result_window = tk.Toplevel(window)
    result_window.title(noise_type + " Results")
    result_window.geometry("1100x750")

    tk.Label(
        result_window,
        text=noise_type + " Noise",
        font=("Arial", 16, "bold")
    ).pack(pady=10)

    # Show Low, Medium and High intensities
    fig = plt.figure(figsize=(14, 8))

    levels = ["low", "medium", "high"]

    for row, intensity in enumerate(levels):

        noisy = noisy_images[(noise_type, intensity)]

        # Apply filters
        images = [
            ("Clean", selected_image),
            ("Noisy", noisy)
        ] + apply_filters(noisy)

        # Display comparison grid
        for col, (title, img) in enumerate(images):

            ax = fig.add_subplot(3, 9, row * 9 + col + 1)

            ax.imshow(img, cmap="gray", vmin=0, vmax=255)

            ax.set_title(
                f"{intensity}\n{title}" if col == 0
                else title,
                fontsize=8
            )

            ax.axis("off")

    fig.tight_layout()

    from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

    canvas = FigureCanvasTkAgg(fig, master=result_window)
    canvas.draw()
    canvas.get_tk_widget().pack(fill="both", expand=True)

    tk.Button(
        result_window,
        text="Back to Dashboard",
        command=result_window.destroy
    ).pack(pady=10)



# Main Dashboard
window = tk.Tk()

window.title("Image Noise Removal Laboratory ")
window.geometry("700x450")

tk.Label(
    window,
    text="Image Noise Removal Laboratory",
    font=("Arial", 16, "bold")
).pack(pady=20)

# Choose image button
tk.Button(
    window,
    text="Choose Clean Image",
    font=("Arial", 12),
    command=choose_image
).pack(pady=10)

# Selected image status
label = tk.Label(
    window,
    text="No image chosen yet",
    font=("Arial", 10)
)
label.pack(pady=10)

# Dashboard buttons container
dashboard_frame = tk.Frame(window)
dashboard_frame.pack(pady=10)

window.mainloop()