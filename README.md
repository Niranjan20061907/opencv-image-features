<div align="center">

<img src=".github/banner.svg" width="100%" alt="OpenCV Image Features: grayscale, Gaussian blur, Canny edges, contours" />

<img src="https://img.shields.io/badge/python-3.x-0D1219?style=flat-square&logo=python&logoColor=00FF9C&labelColor=080B10" alt="Python" />
<img src="https://img.shields.io/badge/opencv-cv2-0D1219?style=flat-square&logo=opencv&logoColor=00D9FF&labelColor=080B10" alt="OpenCV" />
<img src="https://img.shields.io/badge/numpy-matplotlib-0D1219?style=flat-square&logo=numpy&logoColor=9D7CFF&labelColor=080B10" alt="NumPy and Matplotlib" />

</div>

## Overview

A classical computer-vision feature-extraction pipeline in OpenCV. Each stage is a small, single-purpose function, so the stages are easy to inspect and reuse.

<img src="docs/pipeline.png" width="100%" alt="Pipeline output: original, grayscale, Canny edges and contours of the bundled sample image" />

<sub>Output on the bundled <code>sample.jpg</code> (1154×872): 79 contours detected.</sub>

## Pipeline

| Stage | Function | OpenCV call |
|---|---|---|
| Load | `load_image` | `cv2.imread`; raises a clear error if the path is wrong |
| Grayscale | `convert_to_gray` | `cv2.cvtColor(BGR2GRAY)` |
| Denoise | `apply_blur` | `cv2.GaussianBlur`, 5×5 kernel |
| Edges | `detect_edges` | `cv2.Canny`, hysteresis thresholds 100 / 200 |
| Contours | `find_and_draw_contours` | `cv2.findContours(RETR_TREE, CHAIN_APPROX_SIMPLE)` + `drawContours` |
| Display | `display_results` | 2×2 Matplotlib grid, BGR → RGB for colour images |

Blurring before Canny suppresses pixel noise that would otherwise show up as spurious edges. `CHAIN_APPROX_SIMPLE` stores only the end points of straight contour segments, which keeps contours compact.

## Run it

```bash
git clone https://github.com/Niranjan20061907/opencv-image-features.git
cd opencv-image-features
pip install -r requirements.txt
python main.py            # processes the bundled sample.jpg
```

To process another image, replace `sample.jpg` or change `image_path` in `main()`.

---

<div align="center"><sub><code>02 // AI &amp; INTELLIGENT SYSTEMS</code> · part of <a href="https://github.com/Niranjan20061907">Niranjan K's portfolio</a></sub></div>
