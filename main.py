"""One-line pitch for a bounty-winning agent.

The line is built for the judge's order of criteria: it names the pitch
(an agent that builds and wins make.fun coding bounties), turns on the
sleep/brief contrast, and stays short enough to repeat after one read.
"""

import os

LINE = (
    "Post the brief, go to sleep: my agent builds it, "
    "wins the make.fun bounty, and brings the USDC home."
)


def main() -> None:
    # The gate: 1 to 140 characters of UTF-8 text.
    assert 1 <= len(LINE) <= 140, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
