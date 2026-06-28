mkdir tome.iconset
sips -z 16 16     tome.png --out tome.iconset/icon_16x16.png
sips -z 32 32     tome.png --out tome.iconset/icon_16x16@2x.png
sips -z 32 32     tome.png --out tome.iconset/icon_32x32.png
sips -z 64 64     tome.png --out tome.iconset/icon_32x32@2x.png
sips -z 128 128   tome.png --out tome.iconset/icon_128x128.png
sips -z 256 256   tome.png --out tome.iconset/icon_128x128@2x.png
sips -z 256 256   tome.png --out tome.iconset/icon_256x256.png
sips -z 512 512   tome.png --out tome.iconset/icon_256x256@2x.png
sips -z 512 512   tome.png --out tome.iconset/icon_512x512.png
sips -z 1024 1024 tome.png --out tome.iconset/icon_512x512@2x.png
iconutil -c icns tome.iconset
rm -rf tome.iconset

mkdir hdf.iconset
sips -z 16 16     hdf.png --out hdf.iconset/icon_16x16.png
sips -z 32 32     hdf.png --out hdf.iconset/icon_16x16@2x.png
sips -z 32 32     hdf.png --out hdf.iconset/icon_32x32.png
sips -z 64 64     hdf.png --out hdf.iconset/icon_32x32@2x.png
sips -z 128 128   hdf.png --out hdf.iconset/icon_128x128.png
sips -z 256 256   hdf.png --out hdf.iconset/icon_128x128@2x.png
sips -z 256 256   hdf.png --out hdf.iconset/icon_256x256.png
sips -z 512 512   hdf.png --out hdf.iconset/icon_256x256@2x.png
sips -z 512 512   hdf.png --out hdf.iconset/icon_512x512.png
sips -z 1024 1024 hdf.png --out hdf.iconset/icon_512x512@2x.png
iconutil -c icns hdf.iconset
rm -rf hdf.iconset
