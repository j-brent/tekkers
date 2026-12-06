"""
mask_rect.py — Filled rectangle mask builder.

API:
    make_rect_mask(shape, bbox) -> np.ndarray
        shape = (H, W) or (H, W, C) — C is ignored
        bbox  = (x0, y0, x1, y1)
        Returns uint8 mask (0/255) with filled rectangle at bbox.

CLI:
    python mask_rect.py H W x0 y0 x1 y1 [output.png]
"""

import sys
import numpy as np
import cv2


def make_rect_mask(shape: tuple, bbox: tuple) -> np.ndarray:
    """Return uint8 mask with a filled white rectangle at bbox=(x0,y0,x1,y1)."""
    H, W = shape[:2]
    x0, y0, x1, y1 = bbox
    mask = np.zeros((H, W), dtype=np.uint8)
    mask[y0:y1, x0:x1] = 255
    return mask


if __name__ == "__main__":
    if len(sys.argv) < 7:
        print("Usage: python mask_rect.py H W x0 y0 x1 y1 [output.png]")
        sys.exit(1)
    H, W, x0, y0, x1, y1 = (int(a) for a in sys.argv[1:7])
    out = sys.argv[7] if len(sys.argv) > 7 else "mask_rect_out.png"
    mask = make_rect_mask((H, W), (x0, y0, x1, y1))
    cv2.imwrite(out, mask)
    print(f"Saved {out}  white_pixels={int(mask.sum()//255)}")
