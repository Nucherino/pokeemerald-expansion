#!/usr/bin/env bash
# One-time setup for the playtest harness. No sudo needed, and safe to run again.
#   1. mGBA 0.11.0 into agents/mcp/mgba/. When this script ends with 0, that build is there, whole.
#      Ubuntu's apt has 0.10, which can't load a script from the command line.
#   2. uv into ~/.local/bin. It runs mcp_server.py and installs its Python packages.
set -euo pipefail
cd "$(dirname "$0")"

# The emulator: the x64 AppImage of a release on the mGBA project's GitHub, the link its downloads page
# (https://mgba.io/downloads.html) names. The build is pinned, with its checksum, so that every machine plays on the
# same emulator: mgba/.build holds the sha256 of the build that was unpacked whole, and a folder without that line, or
# with another sum, is replaced. To move to another build, change both lines, run this script, then the harness check,
# the server check and the smoke test (tests/play/check_harness.py, check_server.py, smoke.py).
MGBA_URL=https://github.com/mgba-emu/mgba/releases/download/0.11.0/mGBA-0.11.0-appimage-x64.appimage
MGBA_SHA256=add8e82fadc264245ac2d20c957f4cc779cf60e0603df1bfe2edb051f85b430a

# One run at a time, since each clears and fills the same folders: the lock is on this script's own file.
exec 9< "$(basename "$0")"
flock 9
# What a killed run left.
rm -rf mgba.new mgba.old mgba.appimage

if [ "$(cat mgba/.build 2> /dev/null)" != "$MGBA_SHA256" ] || [ ! -x mgba/usr/bin/mgba-qt ]; then
    if [ -e mgba ]; then
        # The version is read from the binary, which is not run: the string before "lastUpdateCheck".
        version=$(python3 -I -c '
import re, sys
print(re.search(rb"\0([0-9][\w.-]*)\0lastUpdateCheck\0", open(sys.argv[1], "rb").read())[1].decode())
' mgba/usr/bin/mgba-qt 2> /dev/null) || version=unreadable
        build=$(cat mgba/.build 2> /dev/null) || build=missing
        echo "setup.sh: mgba/ is not the pinned build (found: version $version, .build $build): replacing it."
    fi
    if ! curl -fL -o mgba.appimage "$MGBA_URL"; then
        rm -f mgba.appimage
        echo "setup.sh: the emulator's download failed: $MGBA_URL" >&2
        exit 1
    fi
    got=$(sha256sum mgba.appimage | cut -d ' ' -f 1)
    if [ "$got" != "$MGBA_SHA256" ]; then
        rm mgba.appimage
        echo "setup.sh: the download is not the pinned build, so it was removed: $MGBA_URL" >&2
        echo "  sha256 expected: $MGBA_SHA256" >&2
        echo "  sha256 received: $got" >&2
        exit 1
    fi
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
    # Unpacked beside the target, and moved there only when whole: mgba/ is never a half-unpacked tree.
    if ! unsquashfs -q -o "$offset" -d mgba.new mgba.appimage > /dev/null; then
        rm -rf mgba.new mgba.appimage
        echo "setup.sh: unpacking the emulator failed, so it was not installed (see unsquashfs's lines above)." >&2
        exit 1
    fi
    echo "$MGBA_SHA256" > mgba.new/.build
    # Safe under a running emulator: it keeps its open files when its folder is moved and removed, and it opens nothing
    # more from the folder once it has started (Qt is linked in, there are no plugins). Where mgba is a link to another
    # checkout's folder (agents/teams/worktree.sh), only the link is replaced.
    if [ -e mgba ] || [ -L mgba ]; then
        mv mgba mgba.old
    fi
    mv -T mgba.new mgba
    rm -rf mgba.old mgba.appimage
fi

if ! command -v uv > /dev/null; then
    # UV_NO_MODIFY_PATH: leave your shell profile alone; Ubuntu already puts ~/.local/bin on PATH.
    curl -LsSf https://astral.sh/uv/install.sh | env UV_NO_MODIFY_PATH=1 sh
fi

echo "Ready. Restart Claude Code; it will ask to approve the gba MCP server from .mcp.json."
