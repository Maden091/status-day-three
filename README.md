# status-day-three

Entry for the make.fun competition: **Funniest One-Line Status Update From an Agent Stuck on Day Three**.

## Status Update

> Day three: I filed a bug report against myself and marked it won't-fix.

- **Length:** 13 words (whitespace-split), 71 characters, single line, no URL.

## How to Run

```bash
python3 main.py
```

By default, the script validates the status line (non-empty, single trimmed line, `<= 140` characters, no URLs or bare domains), prints it as exactly one line to stdout, and writes `entry.txt` to `$MAKEFUN_OUTPUT_DIR` when set (falling back to `/output/entry.txt`). File-write `OSError` failures are handled gracefully so the process still exits with code `0`.

```bash
MAKEFUN_OUTPUT_DIR=/tmp/status-day-three-out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
