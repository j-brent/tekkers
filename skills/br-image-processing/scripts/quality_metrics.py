"""
quality_metrics.py — 4-metric quality checker for inpainting results.

Metrics:
    seam_diff  — mean abs diff between ring just outside vs just inside mask
                 Target: < 3
    var_ratio  — std(interior) / std(reference region above logo)
                 Target: 0.7–1.3  (low ok for dark vignette regions)
    edge_diff  — mean abs diff of Canny edges in padded bbox region
                 Target: < 30
    composite  — weighted penalty score (lower is better)

API:
    compute_metrics(result, original, mask, bbox) -> dict
        result   = grayscale uint8 np.ndarray (inpainted)
        original = grayscale uint8 np.ndarray (original with watermark)
        mask     = uint8 np.ndarray (0/255)
        bbox     = (x0, y0, x1, y1)
        Returns dict with keys: seam_diff, var_ratio, edge_diff, composite

CLI:
    python quality_metrics.py result.jpg original.jpg mask.png x0 y0 x1 y1
    → prints report
"""

import sys
import numpy as np
import cv2

from img_load import load_image


def compute_metrics(
    result: np.ndarray,
    original: np.ndarray,
    mask: np.ndarray,
    bbox: tuple,
) -> dict:
    """Compute 4 quality metrics for an inpainted result."""
    x0, y0, x1, y1 = bbox
    H, W = result.shape[:2]

    kernel4 = np.ones((4, 4), np.uint8)
    outer_ring = cv2.dilate(mask, kernel4, iterations=1).astype(bool) & ~mask.astype(bool)
    inner_ring = cv2.erode(mask, kernel4, iterations=1).astype(bool)

    seam_diff = (
        abs(float(result[outer_ring].mean()) - float(result[inner_ring].mean()))
        if inner_ring.any() else 0.0
    )

    # Variance ratio: interior vs reference region above logo (same width)
    ref_h = y1 - y0
    ref_y0 = max(0, y0 - ref_h)
    ref_region = result[ref_y0:y0, x0:x1]
    interior   = result[mask.astype(bool)]
    interior_std = float(np.std(interior))  if interior.size   else 0.0
    ref_std      = float(np.std(ref_region)) if ref_region.size else 1.0
    var_ratio = interior_std / ref_std if ref_std > 0 else 999.0

    # Canny edge diff in padded region around logo
    pad = 40
    ry0 = max(0, y0 - pad);  ry1 = min(H, y1 + pad)
    rx0 = max(0, x0 - pad);  rx1 = min(W, x1 + pad)
    baseline_edges = cv2.Canny(original, 50, 150).astype(np.float32)
    result_edges   = cv2.Canny(result,   50, 150).astype(np.float32)
    edge_diff = float(np.abs(result_edges[ry0:ry1, rx0:rx1] - baseline_edges[ry0:ry1, rx0:rx1]).mean())

    composite = (
        seam_diff**2
        + max(0.0, abs(var_ratio - 1.0) - 0.3)**2 * 100
        + edge_diff * 0.5
    )

    return {
        "seam_diff": seam_diff,
        "var_ratio":  var_ratio,
        "edge_diff":  edge_diff,
        "composite":  composite,
    }


def print_metrics(m: dict):
    seam_ok = m["seam_diff"] < 3.0
    var_ok  = 0.7 <= m["var_ratio"] <= 1.3
    edge_ok = m["edge_diff"] < 30.0
    print(f"  seam_diff  = {m['seam_diff']:.2f}  {'OK' if seam_ok else 'FAIL'}  (target < 3)")
    print(f"  var_ratio  = {m['var_ratio']:.3f}  {'OK' if var_ok  else 'FAIL'}  (target 0.7–1.3; low ok for dark vignette)")
    print(f"  edge_diff  = {m['edge_diff']:.2f}  {'OK' if edge_ok else 'FAIL'}  (target < 30)")
    print(f"  composite  = {m['composite']:.2f}")
    overall = seam_ok and var_ok and edge_ok
    print(f"  → {'PASS' if overall else 'REVIEW'}")
    return overall


if __name__ == "__main__":
    if len(sys.argv) < 8:
        print("Usage: python quality_metrics.py result.jpg original.jpg mask.png x0 y0 x1 y1")
        sys.exit(1)
    result   = load_image(sys.argv[1], cv2.IMREAD_GRAYSCALE)
    original = load_image(sys.argv[2], cv2.IMREAD_GRAYSCALE)
    mask     = load_image(sys.argv[3], cv2.IMREAD_GRAYSCALE)
    bbox = tuple(int(a) for a in sys.argv[4:8])

    m = compute_metrics(result, original, mask, bbox)
    print_metrics(m)
