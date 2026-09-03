#!/usr/bin/env bash
# ============================================================
#  Build "HDF Explorer" for Linux with PyInstaller.
#
#  Run from the folder containing hdf_explorer_linux.spec,
#  inside the Python environment where
#  `python src/hdf_explorer.py` already works.
# ============================================================
set -e

# Make sure PyInstaller is available
pip install pyinstaller

# Clean previous builds
rm -rf build dist

# Build using the spec (handles data files)
pyinstaller hdf_explorer_linux.spec

APP_DIR="dist/HDF Explorer"
ICON_SRC="icons/app/hdf_explorer.png"
DESKTOP_FILE="$APP_DIR/hdf-explorer.desktop"

# Drop a .desktop launcher next to the built binary so it can be installed
# into a menu (e.g. ~/.local/share/applications) alongside the app folder.
cat > "$DESKTOP_FILE" <<EOF
[Desktop Entry]
Type=Application
Name=HDF Explorer
Comment=Browse and inspect HDF5/Tome files
Exec=$(pwd)/$APP_DIR/HDF Explorer
Icon=$(pwd)/$APP_DIR/hdf_explorer.png
Terminal=false
Categories=Utility;Science;
MimeType=application/x-hdf;application/x-hdf5;
EOF
cp "$ICON_SRC" "$APP_DIR/hdf_explorer.png"
chmod +x "$APP_DIR/HDF Explorer"

echo
echo "============================================================"
echo "  Done. Your app is at:  dist/HDF Explorer/HDF Explorer"
echo
echo "  Try it:        \"dist/HDF Explorer/HDF Explorer\""
echo "  Install it:    copy the 'dist/HDF Explorer' folder wherever"
echo "                 you like (e.g. /opt/hdf-explorer), then"
echo "                 symlink the binary onto your \$PATH, e.g.:"
echo "                   sudo ln -s \"/opt/hdf-explorer/HDF Explorer\" /usr/local/bin/hdf-explorer"
echo
echo "  Add to app menu:"
echo "    mkdir -p ~/.local/share/applications"
echo "    cp \"$DESKTOP_FILE\" ~/.local/share/applications/"
echo "    update-desktop-database ~/.local/share/applications  # optional"
echo
echo "  To make .hdf/.h5/.hdf5/.he5/.tome files open with this app,"
echo "  associate the MIME type with the .desktop file, e.g.:"
echo "    xdg-mime default hdf-explorer.desktop application/x-hdf"
echo "============================================================"
