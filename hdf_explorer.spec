# -*- mode: python ; coding: utf-8 -*-
#
# PyInstaller spec for building "HDF Explorer.app" on macOS.
#
#   pyinstaller hdf_explorer.spec
#
# Run it from inside the Python environment that can already launch the app
# (i.e. where `python src/hdf_explorer.py` works and hdf/stardust import cleanly).
#
# Icons
#   * App icon      : icons/app/hdf_app.icns   -> set on BUNDLE (the .app icon
#                     comes from BUNDLE, NOT from EXE, on macOS).
#   * Document icon : icons/file/document.icns  -> must end up in the bundle's
#                     Contents/Resources/ AND be named by CFBundleTypeIconFile.
#                     PyInstaller has no parameter for that, so we copy it in at
#                     the end of this spec (runs after BUNDLE writes the .app).

import os
import shutil

from PyInstaller.utils.hooks import collect_all, collect_submodules

APP_ICON = 'icons/app/hdf_app.icns'
HDF_ICON = 'icons/file/hdf.icns'
HDF_ICON_NAME = os.path.basename(HDF_ICON)        # 'document.icns'
TOME_ICON = 'icons/file/tome.icns'
TOME_ICON_NAME = os.path.basename(TOME_ICON)        # 'document.icns'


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
app = BUNDLE(
    coll,
    name='HDF Explorer.app',
    icon=APP_ICON,
    bundle_identifier=None,
    info_plist={
        'CFBundleDocumentTypes': [
            {
                'CFBundleTypeName': 'HDF5 File',
                'CFBundleTypeExtensions': ['h5', 'hdf5', 'hdf', 'he5'],
                'CFBundleTypeRole': 'Editor',
                'LSHandlerRank': 'Owner',
                'CFBundleTypeIconFile': HDF_ICON_NAME,
            },
            {
                'CFBundleTypeName': 'Tome File',
                'CFBundleTypeExtensions': ['tome'],
                'CFBundleTypeRole': 'Editor',
                'LSHandlerRank': 'Owner',
                'CFBundleTypeIconFile': TOME_ICON_NAME,
            },
        ],
        'UTImportedTypeDeclarations': [
            {
                'UTTypeIdentifier': 'org.hdfgroup.hdf5',
                'UTTypeDescription': 'HDF5 File',
                'UTTypeConformsTo': ['public.data'],
                'UTTypeIconFile': HDF_ICON_NAME,
                'UTTypeTagSpecification': {
                    'public.filename-extension': ['h5', 'hdf5', 'hdf', 'he5'],
                },
            },
            {
                'UTTypeIdentifier': 'com.grantgiesbrecht.tome',
                'UTTypeDescription': 'TOME File',
                'UTTypeConformsTo': ['public.data'],
                'UTTypeIconFile': HDF_ICON_NAME,
                'UTTypeTagSpecification': {
                    'public.filename-extension': ['tome'],
            },
        },
        ],
    },
)

# -- Post-build: place the document icon where Launch Services looks ------------
# BUNDLE() has already written dist/HDF Explorer.app at this point, so we can
# drop document.icns into Contents/Resources/. CFBundleTypeIconFile above refers
# to it by name.
_src = os.path.join(SPECPATH, HDF_ICON)
_resources = os.path.join(DISTPATH, 'HDF Explorer.app', 'Contents', 'Resources')
if os.path.isfile(_src):
    os.makedirs(_resources, exist_ok=True)
    shutil.copy(_src, os.path.join(_resources, HDF_ICON_NAME))
    print("[spec] copied {} -> {}".format(HDF_ICON_NAME, _resources))
else:
    print("[spec] WARNING: {} not found; document icon will be missing".format(_src))

_src = os.path.join(SPECPATH, TOME_ICON)
_resources = os.path.join(DISTPATH, 'HDF Explorer.app', 'Contents', 'Resources')
if os.path.isfile(_src):
    os.makedirs(_resources, exist_ok=True)
    shutil.copy(_src, os.path.join(_resources, TOME_ICON_NAME))
    print("[spec] copied {} -> {}".format(TOME_ICON_NAME, _resources))
else:
    print("[spec] WARNING: {} not found; document icon will be missing".format(_src))
