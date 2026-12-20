import os
from pathlib import Path

TEXT = (
    "u up? the vacuum moved on its own again. i barked it into the corner "
    "but it is still plugged in. bring treats, we negotiate from strength"
)


def main() -> None:
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        pass
    target = out_dir / "entry.txt"
    target.write_text(TEXT + "\n", encoding="utf-8")
    try:
        os.chmod(target, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
