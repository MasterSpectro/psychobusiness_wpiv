"""Prevent known individual-level CES microdata from being tracked in this public repository."""
from pathlib import Path
import subprocess
import sys


FORBIDDEN = (
    "data/raw/ecb.CES_data_",
)


def tracked_paths(root=None):
    root = Path(root or Path(__file__).resolve().parents[1])
    result = subprocess.run(
        ["git", "ls-files", "-z"],
        cwd=root,
        check=True,
        stdout=subprocess.PIPE,
    )
    return [p.decode("utf-8") for p in result.stdout.split(b"\0") if p]


def violations(paths):
    return sorted(path for path in paths if any(path.startswith(prefix) for prefix in FORBIDDEN))


def main():
    bad = violations(tracked_paths())
    if bad:
        print("Forbidden tracked CES microdata paths:")
        for path in bad:
            print(f" - {path}")
        return 1
    print("Public repository data-path policy passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
