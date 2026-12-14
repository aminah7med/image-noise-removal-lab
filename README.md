# Image Noise Removal Laboratory

**Team 13** — Image Processing project.

A simple laboratory for removing noise from images using OpenCV filters,
and comparing the result of each filter on the same noisy image.

## Noise types

- Salt and Pepper noise
- Gaussian noise

## Filters used

| Filter | OpenCV function | Best for |
|---|---|---|
| Mean filter | `cv2.blur` | Gaussian noise |
| Gaussian filter | `cv2.GaussianBlur` | Gaussian noise |
| Median filter | `cv2.medianBlur` | Salt and Pepper noise |
| Bilateral filter | `cv2.bilateralFilter` | Noise removal while keeping edges |
| Morphological opening/closing | `cv2.morphologyEx` | Small white/black spots |

## Project structure

```text
image-noise-removal-lab/
├── README.md
├── requirements.txt
├── src/
│   └── noise_removal.py      # filter functions
├── notebooks/                # experiments (Jupyter notebooks)
├── data/
│   └── sample_images/        # input / noisy images
├── results/                  # output images after filtering
└── docs/                     # report and presentation
```

## How to run

```bash
pip install -r requirements.txt
python src/noise_removal.py
```

Put the input image in `data/sample_images/` and set its path
at the top of `src/noise_removal.py`.
Filtered images are saved in `results/`.

## Team

Team 13 — Image Processing, Sinai University.
