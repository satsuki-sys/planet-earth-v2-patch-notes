"""Planet Earth v2.0 Patch Notes — make.fun entry.

Writes one patch-note line to /output/entry.txt. Deterministic, stdlib only,
no network, no secrets. The line is chosen in the source below.
"""

import os

ENTRY = "Fixed: hotel showers now ship with a middle temperature setting; scalding and freezing remain available for enthusiasts."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
