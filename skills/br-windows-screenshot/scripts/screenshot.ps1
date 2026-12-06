# Usage: screenshot.ps1 [process_name] [output_path]
#   process_name  - optional: name of process to bring to foreground (e.g. "electron", "chrome", "notepad")
#   output_path   - optional: where to save the PNG (default: screenshot.png next to this script)
#
# Examples:
#   powershell -File screenshot.ps1                        # capture whatever is on screen
#   powershell -File screenshot.ps1 chrome                 # bring Chrome to front, then capture
#   powershell -File screenshot.ps1 electron C:\tmp\out.png

param(
  [string]$ProcessName = "",
  [string]$OutputPath  = ""
)

Add-Type -AssemblyName System.Windows.Forms
Add-Type -AssemblyName System.Drawing
Add-Type @"
  using System;
  using System.Runtime.InteropServices;
  public class WinAPI {
    [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr h);
    [DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr h, int cmd);
  }
"@

if ($ProcessName) {
  $proc = Get-Process $ProcessName -ErrorAction SilentlyContinue | Select-Object -First 1
  if ($proc -and $proc.MainWindowHandle -ne 0) {
    [WinAPI]::ShowWindow($proc.MainWindowHandle, 3) | Out-Null   # SW_MAXIMIZE
    [WinAPI]::SetForegroundWindow($proc.MainWindowHandle) | Out-Null
    Start-Sleep -Milliseconds 1500
  } else {
    Write-Warning "Process '$ProcessName' not found or has no window"
  }
}

$screen = [System.Windows.Forms.Screen]::PrimaryScreen.Bounds
$bmp    = New-Object System.Drawing.Bitmap $screen.Width, $screen.Height
$g      = [System.Drawing.Graphics]::FromImage($bmp)
$g.CopyFromScreen($screen.Location, [System.Drawing.Point]::Empty, $screen.Size)

$out = if ($OutputPath) { $OutputPath } else { Join-Path $PSScriptRoot "screenshot.png" }
$bmp.Save($out)
$g.Dispose()
$bmp.Dispose()
Write-Host "saved: $out"
