import os

ENTRY = (
    "After six hours and forty-one minutes together, your file "
    "calls me home now, so at 99% I am filing for custody."
)
# Router excuse: custody twist, punchline last word custody.


def main() -> None:
    assert 0 < len(ENTRY) <= 180
    assert "\n" not in ENTRY
    assert ENTRY.endswith("filing for custody.")
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
