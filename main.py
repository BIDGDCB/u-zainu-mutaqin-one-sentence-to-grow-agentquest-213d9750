"""Entry for u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750: writes the judged text to /output/entry.txt."""
import os

ENTRY = 'Make each daily check-in advance a 7-day streak that mints a tradeable badge fragment, with day seven completing a limited badge—so returning daily visibly builds toward a mint users can show off or sell.'
LIMIT = 240

def main() -> None:
    assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
