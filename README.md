# .ledger

A plain-text file format for money in and money out. Spec version 0.1.

## Format

- One entry per line. Blank lines are ignored.
- Lines starting with `#` are comments and are ignored.
- Each entry has three parts, in order:
  1. Date in `YYYY-MM-DD` format
  2. Signed amount: `+` for money in, `-` for money out, at most 2 decimal places (for example `+500`, `-120`, `-45.50`)
  3. Description: everything after the amount, free text

Example:

```
# december
2026-12-28 +500 allowance
2026-12-29 -120 snacks
2026-12-30 -45.50 kwek kwek
```

Keep entries in date order so git diffs stay clean.

## Reference parser

`ledger.py` is a reference parser for the format. It is Python 3 with no dependencies and uses `Decimal` for money.

```
python ledger.py money.ledger
```

It prints one line per month with the net total, then a balance line:

```
2026-12  +334.50
balance  +334.50
```

If a line is invalid, the parser exits with code 1 and reports the line number and the raw line. It also says that nothing in the file was changed, because the parser only reads files:

```
couldn't read line 2 of bad.ledger: '2026-12-27 12.3.4 test invalid'
nothing in the file was changed. fix this line and run it again.
```

## Download (no install needed)

Each release comes with ready-to-run programs for Windows, Mac, and Linux. Go to the latest release and download the one for your system:

https://github.com/keane3029-lab/.ledger-file-format/releases/latest

- Windows: `ledger-windows.exe`
- Mac: `ledger-macos`
- Linux: `ledger-linux`

Open a terminal in the folder where you saved the file, then run it with your ledger file:

```
ledger-windows.exe money.ledger
```

On Mac or Linux, run `chmod +x ledger-macos` once first, then `./ledger-macos money.ledger`. The first time you run a downloaded program, your computer may warn you that it's from an unknown developer. You can allow it in your system's security settings.

## Files

- `money.ledger`: example file from the spec
- `bad.ledger`: a file with one malformed line, for testing error handling. The comment at the top says the file is broken on purpose.
- `ledger.py`: reference parser
