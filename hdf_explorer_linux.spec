# -*- mode: python ; coding: utf-8 -*-
#
# PyInstaller spec for building the "HDF Explorer" binary on Linux.
#
#   pyinstaller hdf_explorer_linux.spec
#
# Run it from inside the Python environment that can already launch the app
# (i.e. where `python src/hdf_explorer.py` already works and hdf/stardust
# import cleanly).
#
# Output
#   dist/HDF Explorer/HDF Explorer   (a folder build - "onedir")
#
# Icons
#   PyInstaller/ELF binaries have no embedded-icon concept the way macOS
#   .app bundles or Windows .exe files do. Instead, build_linux.sh installs
#   icons/app/hdf_explorer.png alongside a .desktop launcher file so file
#   managers/app menus can show it. Nothing extra is needed here beyond
#   making sure the icon files ship with the app folder.

APP_ICON_PNG = 'icons/app/hdf_explorer.png'
HDF_ICON_PNG = 'icons/file/hdf.png'
TOME_ICON_PNG = 'icons/file/tome.png'

a = Analysis(
    ['src/hdf_explorer.py'],
    pathex=[],
    binaries=[],
    datas=[
        (APP_ICON_PNG, '.'),
        (HDF_ICON_PNG, '.'),
        (TOME_ICON_PNG, '.'),
    ],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='HDF Explorer',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='HDF Explorer',
)
