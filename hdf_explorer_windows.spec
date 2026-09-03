# -*- mode: python ; coding: utf-8 -*-
#
# PyInstaller spec for building "HDF Explorer.exe" on Windows.
#
#   pyinstaller hdf_explorer_windows.spec
#
# Run it from inside the Python environment that can already launch the app
# (i.e. where `python src/hdf_explorer.py` already works and hdf/stardust
# import cleanly).
#
# Output
#   dist/HDF Explorer/HDF Explorer.exe   (a folder build - "onedir")
#
# Icons
#   * App icon : icons/app/hdf_app.ico -> embedded in the .exe.
#   Windows has no equivalent to macOS document-icon bundling; associating
#   .hdf/.h5/.tome files with this app is a registry operation, done for the
#   user post-install (see build_windows.bat for the manual steps, or wire
#   this up in an installer such as Inno Setup / NSIS).

APP_ICON = 'icons/app/hdf_app.ico'
HDF_ICON = 'icons/file/hdf.ico'
TOME_ICON = 'icons/file/tome.ico'

a = Analysis(
    ['src/hdf_explorer.py'],
    pathex=[],
    binaries=[],
    datas=[
        (APP_ICON, '.'),
        (HDF_ICON, '.'),
        (TOME_ICON, '.'),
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
    icon=[APP_ICON],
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
