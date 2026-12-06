"""
lama_inpaint.py — LaMa deep-learning inpainting wrapper.

First run downloads ~200 MB model to ~/.cache/torch/hub/checkpoints/big-lama.pt

API:
    run_lama(image_bgr, mask) -> np.ndarray
        image_bgr = BGR uint8 np.ndarray
        mask      = uint8 np.ndarray (0=keep, 255=inpaint), same H×W as image
        Returns inpainted BGR uint8 np.ndarray

CLI:
    python lama_inpaint.py image.jpg mask.png output.jpg

Install:
    pip install simple-lama-inpainting --no-deps
    (use --no-deps if numpy version conflicts on Python 3.14+;
     torch + huggingface_hub must already be present)
"""

import sys
import numpy as np
import cv2
from PIL import Image
from simple_lama_inpainting import SimpleLama

from img_load import load_image

_lama_instance = None


def _get_lama():
    global _lama_instance
    if _lama_instance is None:
        print("  [lama] Loading model (first run downloads ~200 MB)…")
        _lama_instance = SimpleLama()
    return _lama_instance


def run_lama(image_bgr: np.ndarray, mask: np.ndarray) -> np.ndarray:
    """Inpaint masked region using LaMa. Returns BGR uint8."""
    lama = _get_lama()

    # LaMa expects RGB PIL images
    img_rgb = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2RGB)
    img_pil  = Image.fromarray(img_rgb)
    mask_pil = Image.fromarray(mask)

    result_pil = lama(img_pil, mask_pil)
    result_bgr = cv2.cvtColor(np.array(result_pil), cv2.COLOR_RGB2BGR)
    return result_bgr


if __name__ == "__main__":
    if len(sys.argv) < 4:
        print("Usage: python lama_inpaint.py image.jpg mask.png output.jpg")
        sys.exit(1)
    img  = load_image(sys.argv[1])
    mask = load_image(sys.argv[2], cv2.IMREAD_GRAYSCALE)
    out_path = sys.argv[3]

    result = run_lama(img, mask)
    cv2.imwrite(out_path, result, [cv2.IMWRITE_JPEG_QUALITY, 95])
    print(f"Saved -> {out_path}")
