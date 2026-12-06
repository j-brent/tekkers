# Lo-Res Reference Regression Correction

**Status: Designed, untested.**

Use when LaMa inpainting is insufficient and you have a lo-res version of the same
image without the watermark (e.g. a phone photo of a print, where the hi-res scan
is the watermarked version).

## Concept

The hi-res and lo-res images share the same underlying scene but differ in:
- Resolution (obviously)
- Global tone/contrast (scanner vs phone camera)
- Local vignette (lens characteristics differ)

Goal: fit a polynomial mapping `hi ≈ f(lo, x, y)` on pixels outside the logo region,
then use that mapping to predict what hi-res values should be inside the logo region.

## Regression Model

```
hi = a0 + a1*lo + a2*x + a3*y + a4*x*y + a5*x² + a6*y² + a7*lo*x + a8*lo²
```

- Fit via `np.linalg.lstsq` on all non-logo pixels
- `lo` values must be aligned/scaled to hi-res pixel coordinates first
  (resize lo to hi dimensions, or sample at corresponding coordinates)

## Implementation Sketch

```python
import numpy as np
import cv2

def build_regression_features(lo_aligned, H, W):
    """Build feature matrix for all pixels."""
    ys, xs = np.meshgrid(np.arange(H), np.arange(W), indexing='ij')
    xs_n = xs / W  # normalize to [0,1]
    ys_n = ys / H
    lo_f = lo_aligned.astype(np.float32) / 255.0
    ones = np.ones((H, W), np.float32)
    feats = np.stack([ones, lo_f, xs_n, ys_n,
                      xs_n*ys_n, xs_n**2, ys_n**2,
                      lo_f*xs_n, lo_f**2], axis=-1)
    return feats.reshape(-1, 9)

def fit_regression(hi_gray, lo_aligned, mask):
    """Fit on non-logo pixels."""
    H, W = hi_gray.shape
    feats = build_regression_features(lo_aligned, H, W)
    hi_flat = hi_gray.reshape(-1).astype(np.float32) / 255.0
    non_logo = ~mask.reshape(-1).astype(bool)
    coeffs, _, _, _ = np.linalg.lstsq(feats[non_logo], hi_flat[non_logo], rcond=None)
    return coeffs

def predict_logo(lo_aligned, mask, coeffs):
    """Predict hi-res values in logo region."""
    H, W = lo_aligned.shape
    feats = build_regression_features(lo_aligned, H, W)
    predicted_flat = feats @ coeffs
    predicted = (predicted_flat.reshape(H, W) * 255).clip(0, 255).astype(np.uint8)
    return predicted  # use only where mask==255
```

## Blending

After predicting logo pixels from regression:

```python
# Laplacian pyramid blend between LaMa result and regression prediction
# at the mask boundary for smooth transition
```

Or simpler: use regression prediction directly and skip LaMa entirely if the
lo-res reference is high quality.

## Why It's Not the Default

- Requires a matching lo-res reference (often unavailable)
- Alignment is tricky if images were captured at different angles/crops
- LaMa alone is sufficient for most watermark removal jobs
- Regression adds ~50 lines of setup vs just running watermark_remove.py

## When to Use

- LaMa produces visible ghosting or repeating texture patterns
- The watermark covers a large region (>10% of image area)
- You have a clean lo-res reference from a different capture session
