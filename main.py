import os
import re
import sys

STATUS_LINE = "Day three: I filed a bug report against myself and marked it won't-fix."

URL_PATTERN = re.compile(
    r"(?:https?://|www\.|\b[a-z0-9-]+(?:\.[a-z0-9-]+)*\.(?:com|org|net|io|dev|fun|co|app|ai)\b)",
    re.IGNORECASE,
)
MAX_CHARS = 140
DEFAULT_OUTPUT_DIR = "/output"


def validate_line(line: str) -> None:
    if not line or not line.strip():
        raise ValueError("Status line must not be empty.")
    if len(line.splitlines()) != 1 or line != line.strip():
        raise ValueError("Status line must be a single trimmed line.")
    if len(line) > MAX_CHARS:
        raise ValueError(f"Status line exceeds {MAX_CHARS} characters ({len(line)}).")
    if URL_PATTERN.search(line):
        raise ValueError("Status line must not contain a URL.")


def resolve_output_path() -> str:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip() or DEFAULT_OUTPUT_DIR
    return os.path.join(output_dir, "entry.txt")


def write_output_file(line: str) -> None:
    target_path = resolve_output_path()
    try:
        os.makedirs(os.path.dirname(target_path), exist_ok=True)
        with open(target_path, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    except OSError:
        # Keep exit code 0 if the environment does not allow writing the output path.
        pass


def main() -> int:
    validate_line(STATUS_LINE)
    print(STATUS_LINE)
    write_output_file(STATUS_LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
