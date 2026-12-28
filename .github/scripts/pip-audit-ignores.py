#!/usr/bin/env python3
"""Print pip-audit arguments for temporary, expiring vulnerability exceptions."""

import sys
from datetime import UTC, date, datetime

# Pillow: ImageMath integer division and modulo can crash (medium severity).
# No patched Pillow release was available on 2026-12-27.
# Cmdarr does not use Pillow's ImageMath.
TEMPORARY_EXCEPTIONS = [
    ("CVE-2026-137940", date(2027, 1, 26)),
]


def main() -> None:
    today = datetime.now(UTC).date()
    for vulnerability, expires in TEMPORARY_EXCEPTIONS:
        if today < expires:
            print(f"--ignore-vuln={vulnerability}")
        else:
            print(
                f"Temporary pip-audit exception for {vulnerability} expired on {expires} UTC.",
                file=sys.stderr,
            )


if __name__ == "__main__":
    main()
