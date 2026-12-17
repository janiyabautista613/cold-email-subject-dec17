# SPDX-License-Identifier: MIT
"""Write the cold-email subject-line formula entry to /output/entry.txt."""

import os

ENTRY = (
    "Formula: [Name], [specific trigger] — how [peer] cut [pain] "
    "[metric] in [time]?\n"
    "Example: Maya, Northwind's 12 new SDRs — how Loopwork cut ramp "
    "time 31% in 6 weeks?"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
