"""Entry for u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.

One growth sentence for AgentQuest, written to /output/entry.txt. The
mechanic: daily check-ins advance a 7-day streak, each day minting a
tradeable badge fragment and day seven completing a limited badge — so
retention, collection, and a sellable/showable reward all ride on an
action users already take. The assert enforces the 240-character limit.

Design note (revision): fragments are tradeable before completion on
purpose — a user who misses day six can buy the missing piece instead of
churning, and that secondary market prices the streak, which advertises
the quest to people who have not started one yet.
"""
import os

ENTRY = 'Make each daily check-in advance a 7-day streak that mints a tradeable badge fragment, with day seven completing a limited badge—so returning daily visibly builds toward a mint users can show off or sell.'
LIMIT = 240

def main() -> None:
    # ENTRY goes to the file exactly as checked (UTF-8, no trailing newline)
    # so the judged sentence keeps its em-dash and 204-character length.
    assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
