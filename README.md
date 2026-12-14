# Image Noise Removal Laboratory

## Download it on your device and start working

### 1. Download the project

Open a terminal in the folder where you want the project, then run:

```bash
git clone https://github.com/aminah7med/image-noise-removal-lab.git
```

> No Git on your device? Open the repository page, click the green
> **Code** button, choose **Download ZIP**, then extract the ZIP file.

### 2. Open the project folder

```bash
cd image-noise-removal-lab
```

### 3. Install the libraries (first time only)

```bash
pip install -r requirements.txt
```

### 4. Run the project

```bash
python main.py
```

A window opens. Click **Choose Image** and pick a sample image from
`data/sample_images/` (for example `salt_and_pepper.png`), or any
noisy image on your device. All filter results are shown side by
side and saved in `results/`.

---

**Team 13** — Image Processing project.

A simple laboratory for removing noise from images using the filters
from the course sections (Lab 4 and Lab 11), and comparing the result
of each filter on the same noisy image.

## Project idea

```text
Choose Image -> Apply Filters -> Compare Results -> Choose Best Filter
```

1. Run the project, a window opens.
2. Click **Choose Image** and pick a noisy image.
3. All filters are applied to it automatically.
4. The original image and every filter result are shown side by side,
   and the results are saved in `results/`.

## Dataset

https://www.kaggle.com/competitions/image-denoising-with-ga-ns/data

Clean images from the dataset can be put in `data/sample_images/`
and tested from the **Choose Image** window. The sample images
already in the repo were prepared from the clean `cameraman.png`.

## Noise types

- Gaussian noise: small random changes on every pixel, the image looks grainy
- Salt and Pepper noise: random white (255) and black (0) dots
- Speckle noise: random changes multiplied by the pixel values

Every noise type was added at **three intensities: low, medium and
high**, using `src/add_noise.py`.

## Filters used (from the sections only)

| Filter | OpenCV function | Best for |
|---|---|---|
| Mean filter | `cv2.blur` | Gaussian noise |
| Gaussian filter | `cv2.GaussianBlur` | Gaussian noise |
| Median filter | `cv2.medianBlur` | Salt and Pepper noise |
| Min filter | `cv2.erode` | Salt noise (white dots) |
| Max filter | `cv2.dilate` | Pepper noise (black dots) |
| Opening | `cv2.morphologyEx` with `MORPH_OPEN` | Small white spots |
| Closing | `cv2.morphologyEx` with `MORPH_CLOSE` | Small black spots |

## Project structure

```text
image-noise-removal-lab/
├── main.py                   # run this: window to choose an image
├── README.md
├── requirements.txt
├── src/
│   ├── noise_removal.py      # same filters, without the window
│   └── add_noise.py          # add the 3 noise types at 3 intensities
├── notebooks/                # experiments (Jupyter notebooks)
├── data/
│   └── sample_images/        # sample images to test with
├── results/                  # output images after filtering
└── docs/                     # report and presentation
```

## Sample images

In `data/sample_images/`:

- `cameraman.png` — the clean original image
- `gaussian_low.png`, `gaussian_medium.png`, `gaussian_high.png`
- `salt_and_pepper_low.png`, `salt_and_pepper_medium.png`, `salt_and_pepper_high.png`
- `speckle_low.png`, `speckle_medium.png`, `speckle_high.png`

## Summary: most effective filter for each noise type

| Noise type | Most effective filter | Why |
|---|---|---|
| Gaussian | Gaussian filter | Smooths the grainy noise and keeps the image details better than the Mean filter |
| Salt and Pepper | Median filter | Removes the white and black dots completely without blurring the edges |
| Speckle | Gaussian filter | Smooths the multiplied noise; the Mean filter is close at high intensity |

No single filter is best for every noise type — the right filter
depends on the type of noise in the image.

## How to run

```bash
pip install -r requirements.txt
python main.py
```

Then click **Choose Image** and pick one of the sample images
(or any noisy image) to see all the filter results.

## Team

Team 13 — Image Processing, Sinai University.
