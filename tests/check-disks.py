"""Check the two JSON outputs against tests/mounts in an isolated SDK root."""
import json
from pathlib import Path
import sys


def check(filename, expected):
    disks = json.loads(Path(filename).read_text())[0]["result"]
    actual = sorted(disk["mountpoint"] for disk in disks)
    if actual != sorted(expected):
        raise SystemExit(f"{filename}: unexpected disk list {actual}")
    print(f"{filename}: OK ({len(actual)} mounts)")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("Usage: check-disks.py automatic.json explicit.json")
    check(sys.argv[1], ["/", "/home", "/data", "/run/media/defaultuser/ABCD",
                        "/apex-backup", "/home/defaultuser/apex"])
    check(sys.argv[2], ["/", "/home", "/apex/com.android.runtime"])
