"""Entry for Funniest One-Line Status Update From an Agent Stuck on Day Three."""

from pathlib import Path

STATUS_LINE = "Day three: I'm still at 99%, and my progress bar just asked for PTO."


def validate_line(line: str) -> str:
    """Ensure the status line is non-empty, single-line, <=140 chars, and link-free."""
    stripped = line.strip()
    if not stripped or "\n" in stripped or len(stripped) > 140:
        raise ValueError("Status line must be a single non-empty line <= 140 chars.")
    if "http://" in stripped or "https://" in stripped:
        raise ValueError("Status line must not contain links.")
    return stripped


def main() -> int:
    """Print the status line and write it to /output/entry.txt if writable."""
    line = validate_line(STATUS_LINE)
    print(line)
    output_path = Path("/output/entry.txt")
    try:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(line + "\n", encoding="utf-8")
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
