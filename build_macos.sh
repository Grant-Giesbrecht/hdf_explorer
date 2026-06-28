#!/usr/bin/env bash
# ============================================================
#  Build "HDF Explorer.app" for macOS with PyInstaller.
#
#  Run from the folder containing hdf_explorer.py and
#  hdf_explorer.spec, inside the Python environment where
#  `python hdf_explorer.py` already works.
# ============================================================
set -e

# Make sure PyInstaller is available
pip install pyinstaller

# Clean previous builds
rm -rf build dist

# Build using the spec (handles data files + Info.plist document type)
pyinstaller hdf_explorer.spec

echo
echo "============================================================"
echo "  Done. Your app bundle is at:  dist/HDF Explorer.app"
echo
echo "  Try it:        open \"dist/HDF Explorer.app\""
echo "  Install it:    drag it into /Applications"
echo
echo "  To make .hdf double-click to this app, after copying to"
echo "  /Applications, right-click a .hdf file > Get Info >"
echo "  'Open with' > HDF Explorer > 'Change All...'"
echo "  (or run the lsregister line below to refresh Launch Services)"
echo "============================================================"

# Optional: force Launch Services to notice the new document type
/System/Library/Frameworks/CoreServices.framework/Frameworks/LaunchServices.framework/Support/lsregister \
  -f "dist/HDF Explorer.app" 2>/dev/null || true
