#!/usr/bin/env python3
"""Check the native Mupen64Plus plugin ABI without a ROM or display server."""
import ctypes
from pathlib import Path
import sys

plugin = ctypes.CDLL(str(Path(sys.argv[1]).resolve()))
for name in ("PluginStartup", "PluginShutdown", "InitiateGFX", "RomOpen",
             "RomClosed", "ProcessDList", "ProcessRDPList", "UpdateScreen",
             "ResizeVideoOutput", "ReadScreen2", "SetRenderingCallback"):
    getattr(plugin, name)

get_version = plugin.PluginGetVersion
get_version.argtypes = [ctypes.POINTER(ctypes.c_int)] * 3 + [
    ctypes.POINTER(ctypes.c_char_p), ctypes.POINTER(ctypes.c_int)]
get_version.restype = ctypes.c_int
kind, version, api, capabilities = (ctypes.c_int() for _ in range(4))
name = ctypes.c_char_p()
assert get_version(ctypes.byref(kind), ctypes.byref(version), ctypes.byref(api),
                   ctypes.byref(name), ctypes.byref(capabilities)) == 0
assert kind.value == 2, f"Expected a video plugin, got {kind.value}"
assert api.value >> 16 == 2, f"Unsupported video API: {api.value:#x}"
assert name.value == b"GLideN64", name.value
print(f"PASS: {name.value.decode()}, video API {api.value:#x}, all entry points load")
