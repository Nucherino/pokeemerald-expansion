"""Make the release patch: python3 app/dev_scripts/make_bps.py emerald-base.gba pokeemerald.gba OUT.bps
The base is the player's own Pokémon Emerald (US) ROM; the patch is applied with Flips or an online BPS patcher.
What the base already holds is copied from the base wherever it now sits (the rebuilt ROM moves nearly everything),
so the patch carries only what the hack adds; runs of one byte are stored once. Takes a minute or two and about
1 GB of memory."""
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


BLOCK = 32  # a stretch of the base is looked for by its first 32 bytes, at every fourth place of the base


def same_ahead(a: memoryview, i: int, b: memoryview, j: int) -> int:
    """How many bytes a[i:] and b[j:] share from their starts."""
    limit, n, step = min(len(a) - i, len(b) - j), 0, 4096
    while n < limit and a[i + n:i + n + step] == b[j + n:j + n + step]:
        n += step
    if n >= limit:
        return limit
    low, high = n, min(n + step, limit)  # the first difference is in here
    while low < high:
        middle = (low + high + 1) // 2
        if a[i + n:i + middle] == b[j + n:j + middle]:
            low = middle
        else:
            high = middle - 1
    return low


def make(source: bytes, target: bytes) -> bytes:
    out = bytearray(b"BPS1" + number(len(source)) + number(len(target)) + number(0))
    pointer = 0  # TargetCopy's read position
    source_pointer = 0  # SourceCopy's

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

    where = {}  # the first 32 bytes of a stretch of the base -> where it starts
    for i in range(len(source) - BLOCK, -1, -4):  # backwards, so the earliest place wins
        key = source[i:i + BLOCK]
        if key.count(key[:1]) != BLOCK:  # runs of one byte are not worth a copy from the base
            where[key] = i
    src, tgt = memoryview(source), memoryview(target)
    at = start = 0  # target[start:at] is waiting to be written as fresh bytes
    end = len(target)
    while at < end:
        key = target[at:at + BLOCK]
        found = at if source[at:at + BLOCK] == key and len(key) == BLOCK else where.get(key)
        if found is None:
            at += 1
            continue
        while found and at > start and source[found - 1] == target[at - 1]:  # the stretch may begin a little earlier
            found, at = found - 1, at - 1
        length = same_ahead(src, found, tgt, at)
        if start < at:
            fresh(start, at)
        if found == at:
            out.extend(number((length - 1) << 2 | 0))
        else:
            out.extend(number((length - 1) << 2 | 2) + number(abs(found - source_pointer) << 1 | (found < source_pointer)))
            source_pointer = found + length
        at = start = at + length
    if start < end:
        fresh(start, end)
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
    out, pointer, source_pointer = bytearray(), 0, 0
    while at < len(patch) - 12:
        word = read()
        kind, length = word & 3, (word >> 2) + 1
        if kind == 0:
            out += source[len(out):len(out) + length]
        elif kind == 1:
            out += patch[at:at + length]
            at += length
        elif kind == 2:
            offset = read()
            source_pointer += -(offset >> 1) if offset & 1 else offset >> 1
            out += source[source_pointer:source_pointer + length]
            source_pointer += length
        else:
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
