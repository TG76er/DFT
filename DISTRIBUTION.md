# Asset Labeler - Distribution Guide

Your application has been packaged as a standalone executable that works on any Windows computer without requiring Python installation.

## What You Have

- **dist/AssetLabeler/** - Complete standalone application folder
- **dist/AssetLabeler-Executable.zip** - Compressed distribution package (72 MB)

## How to Share with Others

### Option 1: Direct Folder (Easiest)
1. Share the entire `dist/AssetLabeler/` folder
2. Users simply double-click `AssetLabeler.exe`

### Option 2: ZIP Distribution (Recommended for Download)
1. Share `dist/AssetLabeler-Executable.zip`
2. Users:
   - Extract the ZIP file
   - Open the extracted `AssetLabeler/` folder
   - Double-click `AssetLabeler.exe`

## System Requirements for Users

- **OS**: Windows 7 or later
- **RAM**: 512 MB minimum (1 GB recommended)
- **Disk Space**: ~200 MB for extracted application

## What's Included

The executable package contains:
- All Python dependencies (PySide6, PyMuPDF, Pillow)
- All application code (core/, ui/ modules)
- All required libraries and resources
- Standard tags configuration

## First Run

When users run the application for the first time:
1. A folder `AssetLabelerLibrary` is created in their home directory
2. This folder stores the database and asset cache
3. Subsequent runs will show previously imported assets

## Troubleshooting

### "Windows protected your PC" Message
- This is a SmartScreen warning from Windows
- Click "More info" → "Run anyway"
- This warning appears because the app isn't code-signed (signing costs money)

### Application Won't Start
- Check Windows Defender/Antivirus isn't blocking it
- Run from a location users have write permissions
- Try running as Administrator if disk access issues occur

### Performance
- First startup may take 10-15 seconds while Windows loads the app
- Subsequent runs are much faster

## Rebuilding for Updates

To rebuild the executable after code changes:

```powershell
cd c:\Users\tgagnon\Desktop\labeler_app
.\.venv\Scripts\python.exe -m PyInstaller labeler_app.spec --clean
```

This regenerates `dist/AssetLabeler/` and `dist/AssetLabeler-Executable.zip`.

## Size Information

- Compressed ZIP: 72 MB
- Extracted: 164 MB
- Executable only: 4 MB

The large size is due to bundled dependencies (PySide6 GUI library, PDF processing, image handling).
