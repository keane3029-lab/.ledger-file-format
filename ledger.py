import re
import sys
from collections import defaultdict
from decimal import Decimal

LINE_RE = re.compile(r"^(\d{4}-\d{2}-\d{2})\s+([+-]\d+(?:\.\d{1,2})?)\s+(.+)$")


class LedgerError(ValueError):
    pass


def parse(path):
    entries = []
    with open(path, encoding="utf-8") as f:
        for lineno, raw in enumerate(f, start=1):
            line = raw.rstrip("\r\n")
            stripped = line.strip()
            if not stripped or stripped.startswith("#"):
                continue
            m = LINE_RE.match(stripped)
            if not m:
                raise LedgerError(
                    f"couldn't read line {lineno} of {path}: {line!r}"
                )
            date, amount, desc = m.groups()
            entries.append((date, Decimal(amount), desc))
    return entries


def summary(entries):
    monthly = defaultdict(Decimal)
    total = Decimal("0")
    for date, amount, _ in entries:
        monthly[date[:7]] += amount
        total += amount
    lines = [f"{month}  {amt:+}" for month, amt in sorted(monthly.items())]
    lines.append(f"balance  {total:+}")
    return "\n".join(lines)


def pause():
    # a double-clicked exe closes its window the moment it exits, so hold it open
    if getattr(sys, "frozen", False):
        input("press Enter to close")


def main(argv):
    if len(argv) < 2:
        if not getattr(sys, "frozen", False):
            print("usage: python ledger.py FILE", file=sys.stderr)
            return 2
        print("usage: ledger FILE")
        path = input("drag a .ledger file here or type its path, then press Enter: ").strip().strip("\"")
        if not path:
            pause()
            return 2
        argv = [argv[0], path]
    try:
        print(summary(parse(argv[1])))
    except LedgerError as e:
        print(f"{e}", file=sys.stderr)
        print("nothing in the file was changed. fix this line and run it again.", file=sys.stderr)
        pause()
        return 1
    except OSError as e:
        print(f"couldn't open {argv[1]!r}: {e}", file=sys.stderr)
        pause()
        return 1
    pause()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
