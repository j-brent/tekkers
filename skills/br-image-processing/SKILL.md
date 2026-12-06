---
name: br-image-processing
description: >
  Remove watermarks, logos, artifacts, and unwanted text from images using LaMa AI
  deep-learning inpainting. Use when the user needs to clean up a photo, remove a
  logo from an image, or eliminate text overlays from scanned documents.
compatibility: Requires Python 3.x and pip install simple-lama-inpainting. Windows or Linux.
metadata:
  author: br
  version: "1.0"
---

# Image Processing Skill

**Triggers on:** watermark removal, logo removal, inpainting, artifact cleanup from photos,
removing text from images, cleaning up scanned photos.

**Install (once, if not already done):**
```
pip install simple-lama-inpainting --no-deps
# Model (~200 MB) downloads automatically on first run to:
#   ~/.cache/torch/hub/checkpoints/big-lama.pt
```

---

## Workflow When Invoked

### 1. Ask the user for:
- Full path to the hi-res image
- Approximate logo location: which corner? center? bounding box if known?
- Output path (or default to same folder with `_clean` suffix)

### 2. Run mask_detect to find exact bbox
```bash
python scripts/mask_detect.py \
    "IMAGE_PATH" x0 y0 x1 y1
```
Use the user's rough region as the roi_box. If they said "lower-left corner", guess
`0 <H*0.8> <W*0.2> <H>` as the roi_box and adjust after seeing the image shape.

To get image shape first:
```bash
python scripts/img_load.py "IMAGE_PATH"
```

### 3. Run the full pipeline
```bash
python scripts/watermark_remove.py \
    "HI_PATH" "OUT_PATH" x0 y0 x1 y1 "WORK_DIR"
```
`WORK_DIR` defaults to `./temp_imgfix` next to OUT_PATH if omitted.

### 4. Read the output
- Metrics printed to stdout (seam_diff, var_ratio, edge_diff, composite, PASS/REVIEW)
- Comparison image at `WORK_DIR/comparison.jpg` — show path to user

### 5. If REVIEW — consult techniques/watermark-removal.md decision tree:
- seam_diff ≥ 3 → expand bbox by 10px each side, re-run
- var_ratio low but dark region → likely acceptable, call it PASS
- edge_diff ≥ 30 → expand bbox, re-run

### 6. Report to user
- Final metrics
- Output path
- Offer to delete WORK_DIR temp files if PASS

---

## Script Reference

| Script | Purpose | CLI |
|--------|---------|-----|
| `img_load.py` | Safe loader (handles apostrophes in paths) | `img_load.py image.jpg` → shape/dtype |
| `mask_rect.py` | Filled rectangle mask | `mask_rect.py H W x0 y0 x1 y1 [out.png]` |
| `mask_detect.py` | Auto-detect logo extent from brightness | `mask_detect.py image.jpg x0 y0 x1 y1 [thresh]` |
| `lama_inpaint.py` | LaMa deep learning inpainting | `lama_inpaint.py image.jpg mask.png output.jpg` |
| `tone_correct.py` | Seam brightness correction | `tone_correct.py inpainted.jpg mask.png output.jpg` |
| `quality_metrics.py` | 4-metric quality report | `quality_metrics.py result.jpg original.jpg mask.png x0 y0 x1 y1` |
| `watermark_remove.py` | **Full pipeline** | `watermark_remove.py HI OUT x0 y0 x1 y1 [WORK_DIR]` |

All scripts run from `scripts/` — no copying needed.

---

## Techniques Reference

- `techniques/watermark-removal.md` — failure modes, decision tree, technical notes
- `techniques/lores-reference.md` — polynomial regression using lo-res reference (designed, untested)
