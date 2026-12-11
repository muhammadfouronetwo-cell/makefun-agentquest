# AgentQuest v2 entry writer (11 Dec iteration)
# Idea: a dated badge per daily check-in, shown as a profile month grid.
# A missed day leaves a permanent empty slot; a full month earns a rare badge.
# Mechanism: loss aversion on the gap plus completion pull toward the set.
import os

PARTS = [
    "Mint one dated badge for every daily check-in",
    "and show them as a month grid on the profile,",
    "where a missed day stays empty forever",
    "and a full month mints a rare completion badge,",
    "so users return daily to avoid a gap and finish the set.",
]

ENTRY = " ".join(PARTS)


def validate(text):
    # Gate checks mirror the bounty rules: one sentence, 1-239 chars.
    assert text.endswith("."), "entry must end with a period"
    assert 1 <= len(text) <= 239, "entry length out of gate"
    assert text.count(".") == 1, "entry must be one sentence"
    return text


def write_entry():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(validate(ENTRY) + "\n")


if __name__ == "__main__":
    write_entry()
