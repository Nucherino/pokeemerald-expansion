#!/usr/bin/env python3
"""Every generated screen is what its script draws (CLAUDE.md, rule 3): python3 tests/gfx_check.py [-v]

Each picture generator of app/dev_scripts/ is run on a scratch copy of the pictures, and each file it wrote is compared
with the file in the game. Nothing under app/ is written. A PNG is compared by its mode, size, pixel numbers and palette,
not by its bytes (another Pillow may pack the same picture otherwise); a palette or header written as text, without
regard to the line ends. A file that a generator no longer writes is compared with nothing. -v names every file compared.

The generators: each monotype_*_gfx.py, and those of ALSO. monotype_rich_palettes.py has its own `--check`, and
monotype_sprite_looks.py writes only a look that a person picks.

Exit codes: 0 all the same; 1 a file differs, or a generator failed or wrote nothing; 3 not run: a generator failed in a
shallow clone, which lacks the old commits the generators draw from. Needs git and Pillow."""
import io
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
ALSO = ("monotype_font.py", "monotype_type_chips.py")  # picture generators that the _gfx name does not find
COPIED = ("app/dev_scripts", "app/graphics", "app/src/monotype/data")  # what the generators run from, read and write
TEXT = (".pal", ".h")


def git(env: dict, *command: str) -> str:
    return subprocess.run(["git", "-C", str(REPO), *command], env=env, check=True, capture_output=True, text=True).stdout


def put(path: str, scratch: Path) -> None:
    """The repository's file into the scratch folder, with the time 0: a file with another time was written."""
    target = scratch / path
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(REPO / path, target)
    os.utime(target, ns=(0, 0))


def written(scratch: Path) -> list[str]:
    found = []
    for folder, folders, files in os.walk(scratch):
        folders[:] = [name for name in folders if name != "__pycache__"]
        for name in files:
            path = Path(folder, name)
            if path.stat().st_mtime_ns:
                found.append(path.relative_to(scratch).as_posix())
    return sorted(found)


def picture(data: bytes) -> tuple | None:
    """What a PNG draws; None where it cannot be read."""
    try:
        from PIL import Image
        with Image.open(io.BytesIO(data)) as image:
            return image.mode, image.size, image.getpalette(), image.info.get("transparency"), image.tobytes()
    except (ImportError, OSError, SyntaxError, ValueError):
        return None


def same(path: str, committed: bytes, drawn: bytes) -> bool:
    if committed == drawn:
        return True
    if path.endswith(".png"):
        pictured = picture(committed)
        return pictured is not None and pictured == picture(drawn)
    if path.endswith(TEXT):
        return committed.replace(b"\r\n", b"\n") == drawn.replace(b"\r\n", b"\n")
    return False


def main() -> int:
    verbose = sys.argv[1:] == ["-v"]
    if sys.argv[1:] and not verbose:
        print("usage: python3 tests/gfx_check.py [-v]")
        return 2
    scripts = REPO / "app/dev_scripts"
    generators = sorted({path.name for path in scripts.glob("monotype_*_gfx.py")} | {name for name in ALSO if (scripts / name).is_file()})
    if not generators:
        print("no picture generator in app/dev_scripts/")
        return 1
    env = {name: value for name, value in os.environ.items() if name not in ("GIT_DIR", "GIT_WORK_TREE")}
    git_dir = git(env, "rev-parse", "--absolute-git-dir").strip()
    shallow = git(env, "rev-parse", "--is-shallow-repository").strip() == "true"
    differ = failed = compared = 0
    with tempfile.TemporaryDirectory(prefix="gfx-check-") as folder:
        scratch = Path(folder)
        for path in git(env, "ls-files", "-z", "--cached", "--others", "--exclude-standard", "--", *COPIED).split("\0"):
            if path and (REPO / path).is_file():
                put(path, scratch)
        # the generators read the original art with `git show`, from the repository and not from the scratch folder
        env.update(GIT_DIR=git_dir, PYTHONDONTWRITEBYTECODE="1")
        for name in generators:
            done = subprocess.run([sys.executable, scratch / "app/dev_scripts" / name], cwd=scratch, env=env,
                                  capture_output=True, text=True, errors="replace", timeout=600)
            files = written(scratch)
            if done.returncode:
                failed += 1
                last = (done.stderr.strip() or done.stdout.strip() or "no output").splitlines()[-1]
                print(f"app/dev_scripts/{name}: ended with exit code {done.returncode}: {last}")
            elif not files:
                failed += 1
                print(f"app/dev_scripts/{name}: wrote no file")
            for path in files:
                original = REPO / path
                if not done.returncode:  # what a failed generator left may be half a file
                    compared += 1
                    if not original.is_file():
                        differ += 1
                        print(f"{path}: {name} draws it and it is not in the game")
                    elif not same(path, original.read_bytes(), (scratch / path).read_bytes()):
                        differ += 1
                        print(f"{path}: not what {name} draws")
                    elif verbose:
                        print(f"{path}: same ({name})")
                # the next generator starts from the game's files again
                if original.is_file():
                    put(path, scratch)
                else:
                    (scratch / path).unlink()
    print(f"{len(generators)} picture generators, {compared} files compared, {differ} differ, {failed} generators failed")
    if differ:
        return 1
    if failed and shallow:
        print("not run: this clone is shallow, and the generators draw from old commits (git fetch --unshallow)")
        return 3
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
