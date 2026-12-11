"""Write the one-line entry for the "It Works on My Machine" bounty."""

import os

LINE = "It worked on my machine at 9:04, in front of the whole sales team, and died at 9:05 when the demo account's session hit its one-hour limit."


def main() -> None:
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
