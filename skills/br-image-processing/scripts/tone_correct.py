"""
tone_correct.py — Ring-based multiplicative seam correction for grayscale images.

Computes outer_ring_mean / interior_mean ratio, then applies a distance-weighted
multiplicative correction: full correction at the mask edge, fading to zero at center.

API:
    tone_correct(inpainted, mask, kernel_size=4) -> np.ndarray
        inpainted   = grayscale uint8 np.ndarray
        mask        = uint8 np.ndarray (0/255), same H×W
        kernel_size = dilation kernel size for ring detection (default 4)
        Returns corrected grayscale uint8 np.ndarray.
        No-op if |ratio - 1| < 0.01 or interior_mean < 0.001.

CLI:
    python tone_correct.py inpainted.jpg mask.png output.jpg [kernel_size=4]
"""

import sys
import numpy as np
import cv2

from img_load import load_image


def tone_correct(inpainted: np.ndarray, mask: np.ndarray, kernel_size: int = 4) -> np.ndarray:
    """Multiplicative tone correction to reduce seam brightness mismatch."""
    kernel = np.ones((kernel_size, kernel_size), np.uint8)

    outer_ring = cv2.dilate(mask, kernel, iterations=1).astype(bool) & ~mask.astype(bool)
    mask_bool  = mask.astype(bool)

    outer_mean   = float(inpainted[outer_ring].mean()) if outer_ring.any() else 0.0
    interior_mean = float(inpainted[mask_bool].mean())  if mask_bool.any()  else 0.0

    print(f"  [tone] outer_ring_mean={outer_mean:.1f}  interior_mean={interior_mean:.1f}")

    if interior_mean < 1e-3:
        print("  [tone] interior mean near zero — skipping")
        return inpainted

    ratio = outer_mean / interior_mean
    print(f"  [tone] ratio={ratio:.4f}")

    if abs(ratio - 1.0) < 0.01:
        print("  [tone] ratio near 1 — skipping")
        return inpainted

    dist = cv2.distanceTransform(mask, cv2.DIST_L2, 5)
    max_dist = dist.max()
    dist_norm = dist / max_dist if max_dist > 0 else dist

    # weight=1 at edge (full correction), 0 at center (no correction)
    weight = 1.0 - dist_norm

    result = inpainted.astype(np.float32)
    result[mask_bool] = result[mask_bool] * (1.0 + (ratio - 1.0) * weight[mask_bool])
    result = np.clip(result, 0, 255).astype(np.uint8)
    return result


if __name__ == "__main__":
    if len(sys.argv) < 4:
        print("Usage: python tone_correct.py inpainted.jpg mask.png output.jpg [kernel_size=4]")
        sys.exit(1)
    inpainted = load_image(sys.argv[1], cv2.IMREAD_GRAYSCALE)
    mask      = load_image(sys.argv[2], cv2.IMREAD_GRAYSCALE)
    out_path  = sys.argv[3]
    ks = int(sys.argv[4]) if len(sys.argv) > 4 else 4

    result = tone_correct(inpainted, mask, ks)
    cv2.imwrite(out_path, result)
    print(f"Saved -> {out_path}")
