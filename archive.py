"""Offline integrity check and lossless restoration of the three packed public ledgers."""
import argparse
import gzip
import hashlib
import json
import os
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parent
INDEX = ROOT / "compressed.json"
CHECKSUMS = ROOT / "SHA256SUMS"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def path_for(root, name):
    rel = PurePosixPath(name)
    require(not rel.is_absolute() and ".." not in rel.parts and "\\" not in name,
            f"Unexpected relative name {name!r}")
    f = root.joinpath(*rel.parts)
    require(f.resolve().is_relative_to(root.resolve()), f"Outside archive: {name}")
    return f


def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as source:
        while block := source.read(1 << 20):
            h.update(block)
    return h.hexdigest()


def verify_files():
    checked = set()
    for line in CHECKSUMS.read_text(encoding="utf-8").splitlines():
        expected, name = line.split("  ", 1)
        f = path_for(ROOT, name)
        require(f.is_file() and not f.is_symlink(), f"Expected regular file {name}")
        require(name not in checked, f"Repeated entry {name}")
        require(digest(f) == expected, f"Digest mismatch for {name}")
        checked.add(name)
    require("compressed.json" in checked, "Missing compression index")
    print(f"Verified {len(checked):,} public files")


def rows(name):
    """Read one public ledger in original order. Exhaust the iterator to check its digest."""
    manifest = json.loads(INDEX.read_text(encoding="utf-8"))
    if name not in manifest:
        with path_for(ROOT, name).open("rb") as stream:
            yield from stream
        return
    meta = manifest[name]
    sha = hashlib.sha256()
    size = count = 0
    for part in meta["parts"]:
        f = path_for(ROOT, part["path"])
        require(digest(f) == part["sha256"], f"Part mismatch: {f.name}")
        n = 0
        with gzip.open(f, "rb") as stream:
            for row in stream:
                require(row.endswith(b"\n"), f"Unfinished line in {f.name}")
                sha.update(row)
                n += 1
                size += len(row)
                yield row
        require(n == part["lines"], f"Line count mismatch: {f.name}")
        count += n
    require((size, count, sha.hexdigest()) == (meta["bytes"], meta["lines"], meta["sha256"]),
            f"Reconstruction mismatch: {name}")


def restore(directory):
    # New destination only. Never change a source file or an existing extraction.
    if directory is not None:
        directory = directory.resolve()
        require(not directory.is_relative_to(ROOT), "Use a new directory outside the archive")
        directory.mkdir(parents=True, exist_ok=False)
    for name in json.loads(INDEX.read_text(encoding="utf-8")):
        n = 0
        if directory is None:
            for _ in rows(name):
                n += 1
        else:
            target = path_for(directory, name)
            target.parent.mkdir(parents=True, exist_ok=True)
            partial = target.with_suffix(".incomplete")
            with partial.open("xb") as writer:
                for line in rows(name):
                    writer.write(line)
                    n += 1
            os.replace(partial, target)
        print(f"{name}   {n:,} records")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--restore", type=Path, metavar="NEW_DIRECTORY",
                        help="also write expanded public ledgers into this new directory")
    args = parser.parse_args()
    verify_files()
    restore(args.restore)

