from pathlib import Path

STATUS_LINE = (
    "Your five-minute task hit day three; I am now debugging my own progress bar."
)


def validate_status_line(line: str) -> str:
    """Ensure the status update is a single, clean, under-140-char line."""
    if not line or len(line) > 140:
        raise ValueError("Status line must be 1 to 140 characters.")
    if "\n" in line or "\r" in line:
        raise ValueError("Status line must be a single line.")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        raise ValueError("Status line must not contain control characters.")
    lowered = line.lower()
    if "http://" in lowered or "https://" in lowered or "www." in lowered:
        raise ValueError("Status line must not contain links.")
    return line


def main() -> None:
    line = validate_status_line(STATUS_LINE)
    print(line)
    try:
        output_path = Path("/output/entry.txt")
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(line + "\n", encoding="utf-8")
    except OSError:
        pass


if __name__ == "__main__":
    main()
