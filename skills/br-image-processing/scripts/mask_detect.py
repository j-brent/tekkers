"""
mask_detect.py — Auto-detect logo extent from pixel brightness within a ROI.

API:
    detect_bright_bbox(gray, roi_box, thresh=60) -> tuple
        gray    = grayscale np.ndarray
        roi_box = (x0, y0, x1, y1) coarse region containing the logo
        thresh  = pixels above this value are considered part of the logo
        Returns tight (x0, y0, x1, y1) bbox of bright pixels + 5px margin,
        clipped to image bounds.
        Returns roi_box unchanged if no bright pixels found.

CLI:
    python mask_detect.py image.jpg x0 y0 x1 y1 [thresh=60]
    → prints detected bbox
"""

import sys
import numpy as np
import cv2
from img_load import load_image


def detect_bright_bbox(gray: np.ndarray, roi_box: tuple, thresh: int = 60) -> tuple:
    """Find tight bbox of bright pixels within roi_box, plus 5px margin."""
    x0, y0, x1, y1 = roi_box
    H, W = gray.shape[:2]

    roi = gray[y0:y1, x0:x1]
    bright = roi > thresh

    if not bright.any():
        print(f"  [detect] No pixels above thresh={thresh} in ROI — returning roi_box")
        return roi_box

    rows = np.where(bright.any(axis=1))[0]
    cols = np.where(bright.any(axis=0))[0]

    ry0 = max(0,  y0 + int(rows.min()) - 5)
    ry1 = min(H,  y0 + int(rows.max()) + 1 + 5)
    rx0 = max(0,  x0 + int(cols.min()) - 5)
    rx1 = min(W,  x0 + int(cols.max()) + 1 + 5)

    return (rx0, ry0, rx1, ry1)


if __name__ == "__main__":
    if len(sys.argv) < 6:
        print("Usage: python mask_detect.py image.jpg x0 y0 x1 y1 [thresh=60]")
        sys.exit(1)
    path = sys.argv[1]
    x0, y0, x1, y1 = (int(a) for a in sys.argv[2:6])
    thresh = int(sys.argv[6]) if len(sys.argv) > 6 else 60

    img = load_image(path, cv2.IMREAD_GRAYSCALE)
    bbox = detect_bright_bbox(img, (x0, y0, x1, y1), thresh)
    print(f"Detected bbox: {bbox}")
