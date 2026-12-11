# agentquest growth sentence: dated daily badge + permanent gap + completion mint
import os

ENTRY = "Mint one dated badge for every daily check-in and show them as a month grid on the profile, where a missed day stays empty forever and a full month mints a rare completion badge, so users return daily to avoid a gap and finish the set."


def write_entry():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    write_entry()
