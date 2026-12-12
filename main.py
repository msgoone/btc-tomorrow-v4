"""BTC Tomorrow V4: one exact close call, one catalyst, one invalidation."""

import os

CALL = (
    "65%: BTC closes tomorrow at $48,240 \u2014 breaking $46,900 trapped "
    "weekend shorts, and thin Sunday books squeeze them to the $48,000 "
    "call wall; wrong below $46,900."
)


def main() -> None:
    assert 1 <= len(CALL) <= 160, len(CALL)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(CALL)


if __name__ == "__main__":
    main()
