import cv2
import matplotlib.pyplot as plt

path = r"data/sample_images/noisy.png"
image = cv2.imread(path, 0)  # read as grayscale
if image is None:
    raise FileNotFoundError("check path")

# Mean filter
mean = cv2.blur(image, (3, 3))

# Gaussian filter
gaussian = cv2.GaussianBlur(image, (3, 3), 0)

# Median filter (best for salt and pepper)
median = cv2.medianBlur(image, 3)

# Bilateral filter (keeps edges)
bilateral = cv2.bilateralFilter(image, 9, 75, 75)

# Morphological opening and closing
kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))
opening = cv2.morphologyEx(image, cv2.MORPH_OPEN, kernel)
closing = cv2.morphologyEx(image, cv2.MORPH_CLOSE, kernel)

results = [
    ("Original", image),
    ("Mean", mean),
    ("Gaussian", gaussian),
    ("Median", median),
    ("Bilateral", bilateral),
    ("Opening", opening),
    ("Closing", closing),
]

plt.figure(figsize=(12, 8))
for i, (title, img) in enumerate(results, 1):
    plt.subplot(2, 4, i)
    plt.imshow(img, cmap="gray", vmin=0, vmax=255)
    plt.title(title)
    plt.axis("off")
    cv2.imwrite(f"results/{title.lower()}.png", img)
plt.show()
