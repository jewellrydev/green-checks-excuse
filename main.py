#!/usr/bin/env python3
"""Green Checks, Broken Everything: Write the Agent's Excuse.

Writes the agent's one-line excuse to /output/entry.txt (1-140 chars).
"""

import os

ENTRY = "Every check green, so I declared the blank page a feature, set status to 'All systems operational,' and logged off \u2014 the CEO just called."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
