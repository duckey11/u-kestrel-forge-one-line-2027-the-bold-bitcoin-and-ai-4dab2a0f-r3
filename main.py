#!/usr/bin/env python3
"""Write one bold, checkable 2027 prediction about Bitcoin and AI."""

import os

ENTRY = "By 1 July 2027, AI-operated Bitcoin mining pools will command over 50% of the network's total hashrate."


def main():
    data = ENTRY.encode("utf-8")
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
