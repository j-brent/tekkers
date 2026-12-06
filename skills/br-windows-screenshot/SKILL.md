---
name: br-windows-screenshot
description: Use when you need to capture a screenshot of any window or the full screen on Windows — to inspect UI layout, debug visual output, or verify rendering without asking the user to take a screenshot manually.
compatibility: Windows only
metadata:
  author: br
  version: "1.0"
---

# Windows Screenshot

## Overview

Captures the primary display on Windows using a PowerShell script. Optionally brings a named process to the foreground first. Output is a PNG that Claude Code can read and view directly.

## Script Location

```
scripts/screenshot.ps1
```

## Usage

```bash
# Capture whatever is currently on screen
powershell -File "scripts/screenshot.ps1"

# Bring a specific process to the foreground first, then capture
powershell -File "scripts/screenshot.ps1" chrome
powershell -File "scripts/screenshot.ps1" electron
powershell -File "scripts/screenshot.ps1" notepad

# Custom output path
powershell -File "scripts/screenshot.ps1" chrome C:\tmp\out.png
```

Default output: `screenshot.png` in the same directory as the script.

## Workflow

```
Bash → powershell -File "scripts/screenshot.ps1" [process_name] [output_path]
Read → output path printed by script
```

## Notes

- Process name = executable name without `.exe` (e.g. `chrome`, `electron`, `Code`, `notepad`)
- `SetForegroundWindow` may fail if the target is on a secondary monitor — if the wrong window is captured, ask the user to bring it to the front
- Captures primary display only
