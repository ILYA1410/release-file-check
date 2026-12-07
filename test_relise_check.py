import hashlib
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().with_name("release_check.py")


class ReleaseCheckTests(unittest.TestCase):
    def test_large_file_with_spaces_in_path(self):
        payload = bytes(range(256)) * 4096 + b"past the 1 MiB boundary"
        expected = hashlib.sha256(payload).hexdigest()

        with tempfile.TemporaryDirectory() as directory:
            artifact = Path(directory) / "release file.zip"
            artifact.write_bytes(payload)
            command = [sys.executable, str(SCRIPT), str(artifact), "--expect"]

            match = subprocess.run(
                command + [expected], capture_output=True, text=True, timeout=30
            )
            self.assertEqual(match.returncode, 0, match.stdout + match.stderr)

            wrong = ("1" if expected[0] == "0" else "0") + expected[1:]
            mismatch = subprocess.run(
                command + [wrong], capture_output=True, text=True, timeout=30
            )
            self.assertEqual(
                mismatch.returncode, 1, mismatch.stdout + mismatch.stderr
            )


if __name__ == "__main__":
    unittest.main()
