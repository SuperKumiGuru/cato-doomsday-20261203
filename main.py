# Doomsday entry: the world ends at the Y2038 overflow because God's clock was a 32-bit int too.
import os

ENTRY = (
    "January 19, 2038, 03:14:08 UTC: God's clock was a 32-bit int too. Creation rolls "
    "back to 1901, and nobody has the strength to do the 20th century twice."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
