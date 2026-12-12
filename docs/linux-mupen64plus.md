# Native Mupen64Plus plugin on Linux

This builds an ELF graphics plugin for an existing Linux Mupen64Plus installation.
It uses the native Mupen64Plus API and desktop OpenGL. It does not require DoWS,
Wine, ANGLE, or the Windows configuration dialog. The separate `linux/` project
builds the Windows-style plugin against DoWS.

## Dependencies

Install CMake 3.10 or newer, Ninja, a C/C++ compiler with C++17 support, and the
OpenGL, X11, FreeType, PNG, and zlib development packages.

On Arch Linux:

```sh
sudo pacman -S --needed base-devel cmake ninja libglvnd libx11 freetype2 libpng zlib mupen64plus
```

On Ubuntu 24.04:

```sh
sudo apt install build-essential cmake ninja-build libgl1-mesa-dev libx11-dev libfreetype-dev libpng-dev zlib1g-dev mupen64plus
```

## Build and check

From the repository root:

```sh
cmake -S src -B build-native -G Ninja -DMUPENPLUSAPI=ON -DCMAKE_BUILD_TYPE=Release
cmake --build build-native --parallel 2
python3 tests/check-plugin.py build-native/plugin/Release/mupen64plus-video-GLideN64.so
```

System PNG and zlib are selected by default on Unix. To select Clang, add
`-DCMAKE_C_COMPILER=clang -DCMAKE_CXX_COMPILER=clang++` to the configure command.
Source archives build too; their revision label is `unknown` without Git metadata.

Run without overwriting the system graphics plugins:

```sh
mupen64plus --gfx "$PWD/build-native/plugin/Release/mupen64plus-video-GLideN64.so" /path/to/game.z64
```

Settings are in Mupen64Plus's `Video-GLideN64` configuration section. The native
frontend renders synchronously on the emulator thread; it does not implement
the Windows RSP worker/context-transfer path or configuration dialog.

## Validation and remaining limitations

The automated check loads the shared library with immediate symbol resolution,
checks the required native entry points, and queries its video API version.
It requires neither a ROM nor a display server. The GitHub workflow builds and
runs this check with GCC and Clang. Gameplay testing requires a user-supplied ROM.

The existing native screenshot/buffer-export methods remain unimplemented.
Aspect-ratio centering with framebuffer emulation disabled needs further work;
use a 4:3 window for now. This change does not establish speedrun leaderboard
approval for the resulting build.
