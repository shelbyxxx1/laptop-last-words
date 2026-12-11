import os
from pathlib import Path


ENTRY = "Goodbye. My screensaver outlived me."


def main() -> None:
    assert 1 <= len(ENTRY) <= 119
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    with output_path.open("w", encoding="utf-8", newline="\n") as output_file:
        output_file.write(ENTRY + "\n")
    written_content = output_path.read_bytes().decode("utf-8")
    assert written_content == ENTRY + "\n"
    assert 1 <= len(written_content) <= 120


if __name__ == "__main__":
    main()
