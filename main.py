"""Apakah semua air sama? (make.fun bounty).

Writes the entry text (110 characters) to /output/entry.txt. Deterministic:
no network, no clock, no randomness, no files outside the repo.
"""

from pathlib import Path

ENTRY = "Sama: es batu Rp2.000 di warung dan air keran di rumah itu air yang sama, cuma yang satu beku dulu baru mahal."


def main() -> None:
    # Overwrite entry.txt only; never delete /output or other files in it.
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
