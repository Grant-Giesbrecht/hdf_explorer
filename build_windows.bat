@echo off
REM ============================================================
REM  Build "HDF Explorer.exe" for Windows with PyInstaller.
REM
REM  Run from the folder containing hdf_explorer_windows.spec,
REM  inside the Python environment where
REM  `python src\hdf_explorer.py` already works.
REM ============================================================
setlocal enabledelayedexpansion

REM Make sure PyInstaller is available
pip install pyinstaller
if errorlevel 1 goto :error

REM Clean previous builds
if exist build rmdir /s /q build
if exist dist rmdir /s /q dist

REM Build using the spec (handles data files + .exe icon)
pyinstaller hdf_explorer_windows.spec
if errorlevel 1 goto :error

echo.
echo ============================================================
echo   Done. Your app is at:  dist\HDF Explorer\HDF Explorer.exe
echo.
echo   Try it:      "dist\HDF Explorer\HDF Explorer.exe"
echo   Install it:  copy the "dist\HDF Explorer" folder wherever
echo                you like (e.g. %%ProgramFiles%%\HDF Explorer)
echo.
echo   To make .hdf/.h5/.hdf5/.he5/.tome files open with this app,
echo   right-click one in File Explorer ^> Open with ^> Choose
echo   another app ^> More apps ^> Look for another app on this PC,
echo   then browse to HDF Explorer.exe and check "Always use this
echo   app". (File-type associations are a per-user registry
echo   setting on Windows; PyInstaller cannot set them for you -
echo   wrap this build in an installer such as Inno Setup or NSIS
echo   if you want that done automatically at install time.)
echo ============================================================

goto :eof

:error
echo.
echo Build failed.
exit /b 1
