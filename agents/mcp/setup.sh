#!/usr/bin/env bash
# One-time setup for the playtest harness. No sudo needed, and safe to run again.
#   1. mGBA 0.11 (development build) into agents/mcp/mgba/.
#      Ubuntu's apt has 0.10, which can't load a script from the command line.
#   2. uv into ~/.local/bin. It runs mcp_server.py and installs its Python packages.
set -euo pipefail
cd "$(dirname "$0")"

if [ ! -x mgba/usr/bin/mgba-qt ]; then
    # shortcut: "latest" is whatever mGBA built last; pin a build if a new one breaks the harness.
    curl -fL -o mgba.appimage https://s3.amazonaws.com/mgba/mGBA-build-latest-appimage-x64.appimage
    # An AppImage is a small launcher program with a compressed filesystem
    # (SquashFS) glued to its end. Find where the launcher ends (the end of its
    # ELF section table) and unpack the filesystem from there. This needs
    # squashfs-tools but not FUSE, and runs nothing from the download.
    offset=$(python3 -I -c '
import struct, sys
header = open(sys.argv[1], "rb").read(64)
(table,) = struct.unpack_from("<Q", header, 0x28)
entry_size, entries = struct.unpack_from("<HH", header, 0x3A)
print(table + entry_size * entries)' mgba.appimage)
    rm -rf mgba
    unsquashfs -q -o "$offset" -d mgba mgba.appimage > /dev/null
    rm mgba.appimage
fi

if ! command -v uv > /dev/null; then
    # UV_NO_MODIFY_PATH: leave your shell profile alone; Ubuntu already puts ~/.local/bin on PATH.
    curl -LsSf https://astral.sh/uv/install.sh | env UV_NO_MODIFY_PATH=1 sh
fi

echo "Ready. Restart Claude Code; it will ask to approve the gba MCP server from .mcp.json."
