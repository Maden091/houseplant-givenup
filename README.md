# houseplant-givenup

A single-line entry written in the voice of a houseplant that has quietly given up.

## Output contract

Running `main.py` emits the exact same single line to two places:

- `stdout`
- `$MAKEFUN_OUTPUT_DIR/entry.txt` (defaults to `/output/entry.txt`, creating the directory if needed)

## Usage

```bash
MAKEFUN_OUTPUT_DIR=/tmp/houseplant-out python3 main.py
```

## Requirements

- Python 3.8+ (standard library only, no third-party dependencies)

## License

MIT — see [LICENSE](LICENSE).
