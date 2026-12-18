#!/usr/bin/env bash
set -euo pipefail

version=9.1
archive=ffmpeg-$version.tar.xz
sha256=1a4d394ae63d190a526cd052eb4415c156b5c5e2df37efab41a7de0b8fde2433
out=$PWD
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cd "$work"
curl -fsSL --retry 3 "https://ffmpeg.org/releases/$archive" -o "$archive"
echo "$sha256  $archive" | sha256sum -c -
tar xf "$archive"
cd "ffmpeg-$version"

ldflags="-Wl,--gc-sections -Wl,--as-needed -Wl,--build-id=none"
case "$(uname -s)" in
  MINGW64*)
    platform=(--target-os=mingw32 --arch=x86_64 --cc=gcc --enable-w32threads --disable-pthreads)
    ldflags="-static -static-libgcc -static-libstdc++ $ldflags"
    binary=ffmpeg.exe
    output=ffmpeg_min.exe
    ;;
  Linux*)
    platform=(--enable-pthreads)
    binary=ffmpeg
    output=ffmpeg
    ;;
  *) echo "Unsupported build host" >&2; exit 1 ;;
esac

PKG_CONFIG_PATH="" ./configure "${platform[@]}" \
  --enable-static --disable-shared --disable-debug --disable-doc \
  --disable-ffplay --disable-ffprobe --disable-avdevice --disable-network \
  --disable-autodetect --disable-iconv --disable-zlib --disable-bzlib \
  --disable-lzma --disable-sdl2 --disable-everything --enable-ffmpeg \
  --enable-small --enable-protocol=file --enable-demuxer=mov,mpegts,concat \
  --enable-muxer=mp4 --enable-parser=h264,aac --enable-decoder=h264,aac \
  --enable-bsf=h264_mp4toannexb,aac_adtstoasc --pkg-config-flags=--static \
  --extra-cflags="-Os -ffunction-sections -fdata-sections -fno-asynchronous-unwind-tables -fno-unwind-tables" \
  --extra-ldflags="$ldflags"
make -j"$(nproc)" "$binary"
strip "$binary"
"./$binary" -version
cp "$binary" "$out/$output"