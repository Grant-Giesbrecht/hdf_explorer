mkdir hdf_app.iconset
sips -z 16 16     hdf_explorer.png --out hdf_app.iconset/icon_16x16.png
sips -z 32 32     hdf_explorer.png --out hdf_app.iconset/icon_16x16@2x.png
sips -z 32 32     hdf_explorer.png --out hdf_app.iconset/icon_32x32.png
sips -z 64 64     hdf_explorer.png --out hdf_app.iconset/icon_32x32@2x.png
sips -z 128 128   hdf_explorer.png --out hdf_app.iconset/icon_128x128.png
sips -z 256 256   hdf_explorer.png --out hdf_app.iconset/icon_128x128@2x.png
sips -z 256 256   hdf_explorer.png --out hdf_app.iconset/icon_256x256.png
sips -z 512 512   hdf_explorer.png --out hdf_app.iconset/icon_256x256@2x.png
sips -z 512 512   hdf_explorer.png --out hdf_app.iconset/icon_512x512.png
sips -z 1024 1024 hdf_explorer.png --out hdf_app.iconset/icon_512x512@2x.png
iconutil -c icns hdf_app.iconset
rm -rf hdf_app.iconset
