"""Calculate SHA-256 checksums for locally downloaded files."""

import argparse
import hashlib
from pathlib import Path
import re
import sys


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as file:
        for chunk in iter(lambda: file.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path, help="path to the local release file")
    parser.add_argument("--expect", type=parse_digest, help="published SHA-256 to verify")
    args = parser.parse_args(argv)
    try:
        digest = sha256_file(args.file)
    except OSError as error:
        parser.exit(2, f"{parser.prog}: {error}\n")
    if args.expect is not None:
        if digest != args.expect:
            print(f"SHA-256 mismatch\nExpected: {args.expect}\nActual:   {digest}", file=sys.stderr)
            return 1
        print(f"SHA-256 verified: {digest}")
    else:
        print(digest)
    return 0


def parse_digest(value: str) -> str:
    value = value.lower().removeprefix("sha256:")
    if re.fullmatch(r"[0-9a-f]{64}", value) is None:
        raise argparse.ArgumentTypeError("expected 64 hexadecimal digits")
    return value


if __name__ == "__main__":
    raise SystemExit(main())
