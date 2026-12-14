# Image Noise Removal Laboratory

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

## Noise types

- Salt and Pepper noise: random white (255) and black (0) dots
- Gaussian noise: small random changes on every pixel, the image looks grainy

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
│   └── noise_removal.py      # same filters, without the window
├── notebooks/                # experiments (Jupyter notebooks)
├── data/
│   └── sample_images/        # sample images to test with
├── results/                  # output images after filtering
└── docs/                     # report and presentation
```

## Sample images

In `data/sample_images/`:

- `cameraman.png` — the clean original image
- `salt_and_pepper.png` — same image with Salt and Pepper noise
- `gaussian_noise.png` — same image with Gaussian noise

## How to run

```bash
pip install -r requirements.txt
python main.py
```

Then click **Choose Image** and pick one of the sample images
(or any noisy image) to see all the filter results.

## Team

Team 13 — Image Processing, Sinai University.
