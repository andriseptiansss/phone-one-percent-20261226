#!/usr/bin/env python3
"""Writes a dying phone's last line at 1 percent battery to /output/entry.txt."""
import os

TEXT = (
    "1% left. Tell my charger I waited up. Also, those 14 alarms for "
    "6:30 tomorrow? None of them are going off."
)


def main():
    assert 1 <= len(TEXT) <= 159, len(TEXT)
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    print("wrote %s (%d chars)" % (path, len(TEXT)))


if __name__ == "__main__":
    main()
