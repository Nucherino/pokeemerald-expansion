"""Make the release patch: python3 app/dev_scripts/make_bps.py emerald-base.gba pokeemerald.gba OUT.bps
The base is the player's own Pokémon Emerald (US) ROM; the patch is applied with Flips or an online BPS patcher.
shortcut: copies only from the same place in the base and runs of one byte, enough for a rebuilt ROM; a
real delta search would shrink the patch when it grows past what people will download."""
import re
import sys
import zlib

BASE_SHA1 = "f3ae088181bf583e55daf962a92bb46f4f1d07b7"  # Pokémon Emerald (USA, Europe)


def number(n: int) -> bytes:
    out = bytearray()
    while True:
        x, n = n & 0x7F, n >> 7
        if n == 0:
            return bytes(out + bytes([0x80 | x]))
        out.append(x)
        n -= 1


def make(source: bytes, target: bytes) -> bytes:
    out = bytearray(b"BPS1" + number(len(source)) + number(len(target)) + number(0))
    pointer = 0  # TargetCopy's read position

    def fresh(start: int, end: int) -> None:  # bytes not in the base: runs of one byte are stored once
        nonlocal pointer
        at = start
        for run in re.finditer(rb"(.)\1{15,}", target[start:end], re.S):
            a, b = start + run.start(), start + run.end()
            if a + 1 > at:
                out.extend(number((a + 1 - at - 1) << 2 | 1) + target[at:a + 1])
            out.extend(number((b - a - 2) << 2 | 3) + number(abs(a - pointer) << 1 | (a < pointer)))
            pointer, at = b - 1, b
        if end > at:
            out.extend(number((end - at - 1) << 2 | 1) + target[at:end])

    shared = min(len(source), len(target))
    same = bytes(a ^ b for a, b in zip(source[:shared], target[:shared]))  # 0 where the base already has the byte
    at = 0
    for run in re.finditer(rb"\x00{8,}", same):
        if run.start() > at:
            fresh(at, run.start())
        out.extend(number((run.end() - run.start() - 1) << 2 | 0))
        at = run.end()
    if len(target) > at:
        fresh(at, len(target))
    out += zlib.crc32(source).to_bytes(4, "little") + zlib.crc32(target).to_bytes(4, "little")
    return bytes(out + zlib.crc32(out).to_bytes(4, "little"))


def apply(source: bytes, patch: bytes) -> bytes:
    """The patch applied, as a patcher does it: the self-check."""
    at = 4

    def read() -> int:
        nonlocal at
        n, shift = 0, 1
        while True:
            x = patch[at]
            at += 1
            n += (x & 0x7F) * shift
            if x & 0x80:
                return n
            shift <<= 7
            n += shift

    read(), read()
    skip = read()  # (not `at += read()`: that adds to the old `at`)
    at += skip
    out, pointer = bytearray(), 0
    while at < len(patch) - 12:
        word = read()
        kind, length = word & 3, (word >> 2) + 1
        if kind == 0:
            out += source[len(out):len(out) + length]
        elif kind == 1:
            out += patch[at:at + length]
            at += length
        else:
            assert kind == 3
            offset = read()
            pointer += -(offset >> 1) if offset & 1 else offset >> 1
            for _ in range(length):
                out.append(out[pointer])
                pointer += 1
    return bytes(out)


if __name__ == "__main__":
    import hashlib
    source, target = open(sys.argv[1], "rb").read(), open(sys.argv[2], "rb").read()
    if hashlib.sha1(source).hexdigest() != BASE_SHA1:
        sys.exit(f"{sys.argv[1]} is not the original Pokémon Emerald (US) ROM: players' patchers would refuse the patch.")
    patch = make(source, target)
    assert apply(source, patch) == target, "the patch does not rebuild the ROM"
    open(sys.argv[3], "wb").write(patch)
    print(f"{sys.argv[3]}: {len(patch) / 1e6:.1f} MB, rebuilds {sys.argv[2]} from {sys.argv[1]}")
