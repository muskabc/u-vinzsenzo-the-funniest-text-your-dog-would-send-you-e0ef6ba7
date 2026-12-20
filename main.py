import os
from pathlib import Path

TEXT = (
    "u up? vacuum moved by itself again. i barked it into the corner, "
    "but it's still plugged in and plotting. bring treats. we negotiate "
    "from strength"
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
