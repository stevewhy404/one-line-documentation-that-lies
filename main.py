#!/usr/bin/env python3
"""Write one line of documentation that lies to /output/entry.txt."""

import os

ENTRY = "To enable automatic nightly backups, set `BACKUP_ENABLED=false` in your .env file and restart the service."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
