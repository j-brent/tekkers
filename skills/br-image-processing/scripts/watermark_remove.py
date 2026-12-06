"""
watermark_remove.py — Full watermark removal pipeline.

CLI (how the agent uses it):
    python watermark_remove.py HI_PATH OUT_PATH x0 y0 x1 y1 [WORK_DIR]

    WORK_DIR defaults to ./temp_imgfix next to OUT_PATH if not specified.

Pipeline: load → detect mask → LaMa inpaint → metrics → tone correct if needed → metrics → save
Intermediates (mask, lama_raw, comparison) saved to WORK_DIR.
"""

import sys
import os
import numpy as np
import cv2

# Script dir must be in path so sibling modules are importable when run from anywhere
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from img_load        import load_image
from mask_rect       import make_rect_mask
from mask_detect     import detect_bright_bbox
from lama_inpaint    import run_lama
from tone_correct    import tone_correct
from quality_metrics import compute_metrics, print_metrics


def run_pipeline(hi_path: str, out_path: str, logo_box: tuple, work_dir: str) -> dict:
    """
    Full pipeline. Returns final metrics dict.
    Importable for use in other scripts.
    """
    os.makedirs(work_dir, exist_ok=True)

    # Load
    print("Loading image…")
    hi_bgr  = load_image(hi_path)
    hi_gray = cv2.cvtColor(hi_bgr, cv2.COLOR_BGR2GRAY)
    print(f"  shape: {hi_bgr.shape}")

    # Detect tight bbox
    print("Detecting logo extent…")
    bbox = detect_bright_bbox(hi_gray, logo_box, thresh=60)
    print(f"  bbox: {bbox}")

    # Build mask
    mask = make_rect_mask(hi_gray.shape, bbox)
    mask_path = os.path.join(work_dir, "mask.png")
    cv2.imwrite(mask_path, mask)
    print(f"  mask -> {mask_path}  ({int(mask.sum()//255)} white pixels)")

    # LaMa inpaint
    print("\nRunning LaMa inpainting…")
    result_bgr  = run_lama(hi_bgr, mask)
    result_gray = cv2.cvtColor(result_bgr, cv2.COLOR_BGR2GRAY)
    raw_path = os.path.join(work_dir, "lama_raw.jpg")
    cv2.imwrite(raw_path, result_bgr, [cv2.IMWRITE_JPEG_QUALITY, 95])
    print(f"  raw result -> {raw_path}")

    # Metrics before
    print("\nMetrics BEFORE tone correction:")
    m_before = compute_metrics(result_gray, hi_gray, mask, bbox)
    ok_before = print_metrics(m_before)

    # Tone correction if needed
    needs_correction = (
        m_before["seam_diff"] >= 3.0
        or m_before["var_ratio"] > 1.3
        or m_before["var_ratio"] < 0.7
    )
    if needs_correction:
        print("\nApplying tone correction…")
        corrected_gray = tone_correct(result_gray, mask)
        result_bgr  = cv2.merge([corrected_gray, corrected_gray, corrected_gray])
        result_gray = corrected_gray

        print("\nMetrics AFTER tone correction:")
        m_after  = compute_metrics(result_gray, hi_gray, mask, bbox)
        final_ok = print_metrics(m_after)
        final_metrics = m_after
    else:
        print("\nMetrics acceptable — skipping tone correction.")
        final_metrics = m_before
        final_ok = ok_before

    # Side-by-side crop
    x0, y0, x1, y1 = bbox
    pad = 30
    cy0 = max(0, y0 - pad);  cy1 = min(hi_bgr.shape[0], y1 + pad)
    cx0 = max(0, x0 - pad);  cx1 = min(hi_bgr.shape[1], x1 + pad)
    comparison = np.hstack([hi_bgr[cy0:cy1, cx0:cx1], result_bgr[cy0:cy1, cx0:cx1]])
    cmp_path = os.path.join(work_dir, "comparison.jpg")
    cv2.imwrite(cmp_path, comparison, [cv2.IMWRITE_JPEG_QUALITY, 95])
    print(f"\nComparison (orig | result) -> {cmp_path}")

    # Save final
    cv2.imwrite(out_path, result_bgr, [cv2.IMWRITE_JPEG_QUALITY, 95])
    print(f"Final -> {out_path}")
    print(f"\n{'PASS' if final_ok else 'REVIEW — see techniques/watermark-removal.md'}")

    final_metrics["pass"] = final_ok
    final_metrics["comparison_path"] = cmp_path
    return final_metrics


if __name__ == "__main__":
    if len(sys.argv) < 7:
        print("Usage: python watermark_remove.py HI_PATH OUT_PATH x0 y0 x1 y1 [WORK_DIR]")
        sys.exit(1)

    hi_path  = sys.argv[1]
    out_path = sys.argv[2]
    bbox     = tuple(int(a) for a in sys.argv[3:7])
    work_dir = sys.argv[7] if len(sys.argv) > 7 else os.path.join(os.path.dirname(out_path), "temp_imgfix")

    run_pipeline(hi_path, out_path, bbox, work_dir)
