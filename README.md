# Release File Check

A small command-line tool for calculating SHA-256 checksums of release files and verifying downloads against a checksum published by the maintainer. It uses the Python 3.10 standard library and reads files in chunks.

## Usage

```sh
python release_check.py "release file.zip"
python release_check.py "release file.zip" --expect PUBLISHED_SHA256
```

Replace `PUBLISHED_SHA256` with the published 64-digit hexadecimal checksum. Checksums prefixed with `sha256:`, such as those returned by the GitHub Releases API, are accepted too.

The command returns `0` when it calculates a checksum successfully or a check matches, `1` on a mismatch, and `2` if the checksum argument is invalid or the file cannot be read.
