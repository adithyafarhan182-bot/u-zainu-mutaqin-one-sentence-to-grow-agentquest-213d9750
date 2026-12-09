"""Write the one-sentence AgentQuest growth idea to /output/entry.txt."""

import os

ENTRY = (
    "Make every badge mint start a public 7-day check-in streak on the "
    "minter's profile, where each daily check-in fills one segment "
    "and day seven mints a rarer streak badge, so each mint "
    "creates a week of reasons to return and mint again."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
