"""
img_load.py — Safe image loader that handles paths with apostrophes/special chars.

cv2.imread() silently returns None on paths with apostrophes (Windows UNC, network
drives with accented folder names, etc.). This module uses imdecode instead.

API:
    load_image(path, flags=cv2.IMREAD_COLOR) -> np.ndarray

CLI:
    python img_load.py image.jpg
    → prints shape and dtype
"""

import sys
import numpy as np
import cv2


def load_image(path: str, flags: int = cv2.IMREAD_COLOR) -> np.ndarray:
    """Load image safely, handling paths with apostrophes or special characters."""
    with open(path, "rb") as f:
        data = f.read()
    img = cv2.imdecode(np.frombuffer(data, np.uint8), flags)
    if img is None:
        raise ValueError(f"Failed to decode image: {path}")
    return img


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python img_load.py <image_path>")
        sys.exit(1)
    img = load_image(sys.argv[1])
    print(f"shape={img.shape}  dtype={img.dtype}")
