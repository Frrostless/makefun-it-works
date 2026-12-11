"""Write the one-line entry for the "It Works on My Machine" bounty."""

import os

LINE = 'The client watched it work at 10:00 and watched it fail at 10:01, when my laptop went to sleep and took the "server" with it.'


def main() -> None:
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
