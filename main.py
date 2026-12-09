# agentquest growth sentence: mint unlocks streak, streak earns next mint
import os

ENTRY = "Let a first badge mint unlock a 7-day check-in streak whose completion automatically mints an evolving badge on the user's profile, so minting starts a daily habit and finishing the streak earns the next mint."


def write_entry():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    write_entry()
