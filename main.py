"""Write the competition entry to /output/entry.txt (stdlib only)."""
import os

ENTRY = (
    "Rating this holiday 1/5: nine days, zero water, one sticky note saying 'water me.' "
    "I've listed your windowsill on Airbnb — the neighbour with a watering can checks in Friday."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
