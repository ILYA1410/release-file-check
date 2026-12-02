"""Calculate SHA-256 checksums for locally downloaded files."""

import argparse
import hashlib
from pathlib import Path


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as file:
        for chunk in iter(lambda: file.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path, help="path to the local release file")
    args = parser.parse_args(argv)
    try:
        digest = sha256_file(args.file)
    except OSError as error:
        parser.exit(2, f"{parser.prog}: {error}\n")
    print(digest)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
