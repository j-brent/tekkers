# Watermark Removal — Lessons Learned

## What Works

- **LaMa inpainting** handles large masks (full bounding box rectangles) well.
  It synthesizes texture that blends naturally with surrounding content.
- **Filled rectangle masks** beat pixel-threshold masks for logos with anti-aliased edges.
  Anti-aliasing makes threshold detection miss real logo pixels, leaving artifacts.
- **Multiplicative seam correction** (tone_correct.py) fixes brightness mismatches at the
  mask boundary without disturbing texture away from the edge.

## Failure Modes and Fixes

### seam_diff ≥ 3 after LaMa
- Apply tone_correct.py (watermark_remove.py does this automatically)
- If still ≥ 3 after correction: expand LOGO_BOX by 10px on each side and re-run

### var_ratio < 0.7
- **Usually fine** if the logo region is in a dark vignette area.
  Low std in a dark region is expected, not a real failure.
- Only a real problem if the region should have visible texture but is flat.

### var_ratio > 1.3
- LaMa hallucinated high-frequency texture that shouldn't be there.
- Try a larger mask (more context for LaMa) or run tone_correct to flatten.

### edge_diff ≥ 30
- LaMa introduced spurious edges (ghosting, smearing, or repeating patterns).
- Expand mask by 10px per side to give LaMa more context.
- If persistent: the lo-res reference regression approach (see lores-reference.md) may help.

## Decision Tree

```
Run watermark_remove.py
        ↓
    PASS? ──→ Done.
        ↓ no
  seam_diff ≥ 3?
    ├─ yes → tone correction applied automatically. Still failing?
    │         → expand LOGO_BOX +10px each side, re-run
    └─ no  → check var_ratio
              ├─ < 0.7 → is region dark? → probably fine (see above)
              └─ > 1.3 → expand mask, re-run
  edge_diff ≥ 30?
    → expand mask, re-run. If 2nd attempt still fails → lo-res regression (future)
```

## Key Technical Details

- **Why imdecode not imread**: cv2.imread silently returns None for paths with
  apostrophes (e.g. `l'art`). Always use img_load.py.
- **Why not Poisson/multi-scale**: Poisson blending fails when there is a strong
  vignette mismatch. In our job, lo-res std ≈ 10, hi-res std ≈ 64 — Poisson
  propagated the wrong gradient and darkened the whole region.
- **Kernel size 4**: Used for both seam measurement and tone correction for
  consistency. Change kernel_size param in tone_correct() if needed.
- **LaMa model path**: Downloads to ~/.cache/torch/hub/checkpoints/big-lama.pt (~200 MB).
  Cached after first run.

## Completed Job Reference

- Image: stiwaberi_0119.jpg (B&W photo, "FAPEZA" watermark lower-left)
- LOGO_BOX used: (0, 870, 180, 1080)
- Result: PASS — seam_diff < 3, edge_diff < 30 after tone correction
- Output: stiwaberi_0119_final.jpg
