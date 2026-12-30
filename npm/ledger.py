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


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("usage: python ledger.py FILE", file=sys.stderr)
        sys.exit(2)
    try:
        print(summary(parse(sys.argv[1])))
    except LedgerError as e:
        print(f"{e}", file=sys.stderr)
        print("nothing in the file was changed. fix this line and run it again.", file=sys.stderr)
        sys.exit(1)
