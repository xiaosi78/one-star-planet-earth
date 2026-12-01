"""Write a one-star review of Planet Earth to /output/entry.txt.

Deterministic: the same line is written on every run, with no trailing
newline, using only the Python standard library.
"""

import os

LINE = "One star. The planet pushes a climate update every season and never asks. No changelog, no rollback. The fifth star is still downloading."


def write_and_verify(path, line):
    """Write line to path (no trailing newline), then verify bytes match."""
    with open(path, "wb") as f:
        f.write(line.encode("utf-8"))
    os.chmod(path, 0o644)

    with open(path, "rb") as f:
        written = f.read()
    if written != line.encode("utf-8"):
        raise ValueError(f"verification failed: {path} does not match LINE")


def main():
    if not 1 <= len(LINE) <= 159:
        raise ValueError(f"LINE must be 1-159 characters, got {len(LINE)}")
    if not LINE.strip():
        raise ValueError("LINE must not be blank")

    os.makedirs("/output", exist_ok=True)
    write_and_verify("/output/entry.txt", LINE)


if __name__ == "__main__":
    main()
