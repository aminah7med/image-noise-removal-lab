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

A window opens. Click **Choose Clean Image** and pick a clean image
(for example `data/sample_images/cameraman.png`). The program adds
Gaussian, salt-and-pepper and speckle noise at low, medium and high
intensities, applies every filter, compares them numerically with
PSNR, shows a comparison grid, and saves the summary in
`results/summary.txt`.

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
2. Click **Choose Clean Image** and pick a clean image.
3. The program adds the three noise types at three intensities.
4. Every filter is applied to every noisy image.
5. Filters are compared numerically with PSNR (higher is better),
   the comparison grid is shown, and `results/summary.txt` lists
   the most effective filter for each noise type and intensity.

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

Measured with PSNR against the clean image (higher is better),
medium intensity:

| Noise type | Noisy PSNR | Most effective filter | Filter PSNR |
|---|---|---|---|
| Gaussian | 20.56 | Gaussian filter | 25.37 |
| Salt and Pepper | 15.04 | Median filter | 26.21 |
| Speckle | 17.83 | Gaussian filter | 23.99 |

The same winners hold at low and high intensity, except speckle
at high intensity where the Mean filter is slightly ahead
(20.43 against 20.18). Running the project writes the full
numeric comparison for all intensities to `results/summary.txt`.

No single filter is best for every noise type — the right filter
depends on the type of noise in the image.

## How to run

```bash
pip install -r requirements.txt
python main.py
```

Then click **Choose Image** and pick one of the sample images
(or any noisy image) to see all the filter results.

## Requirements checklist

| Requirement | Status | Details |
|---|---|---|
| Prepare clean images | Done | Choose a clean image from the window; `cameraman.png` is included |
| Add Gaussian noise | Done | Added in `main.py` and `src/add_noise.py` |
| Add Salt & Pepper noise | Done | Added in `main.py` and `src/add_noise.py` |
| Add Speckle noise | Done | Added in `main.py` and `src/add_noise.py` |
| Several noise intensities | Done | Low, medium and high for every noise type |
| Average Filter | Done | `cv2.blur` |
| Gaussian Filter | Done | `cv2.GaussianBlur` |
| Median Filter | Done | `cv2.medianBlur` |
| Other Filters | Done | Min, Max, Opening and Closing |
| Comparison Grid | Done | Clean, noisy and every filtered image side by side |
| Most Effective Filter | Done | Numeric PSNR comparison; summary in `results/summary.txt` and above |
| Kaggle Dataset | Partial | Dataset link is above; its images need a Kaggle account to download |

## Team

Team 13 — Image Processing, Sinai University.
