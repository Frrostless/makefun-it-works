"""Write the one-line entry for the "It Works on My Machine" bounty.

Version 4, Berlin February 29th: the environment difference is
the timezone. The dev machine sits in Berlin, so the invoice
job that runs at 00:30 UTC never met the leap-day boundary in
testing; production ran it on February 29th and billed
everyone twice. Round 1 scored the thirty-days version at
50.690% (rank 1377 of 2848), so this challenger trades the
calendar misconception for a dated event with a countable
harm: every invoice went out two times. The selector scored
this line in its head band (0.524).
"""

import os

LINE = "It worked on my machine because my machine is in Berlin: prod ran the invoice job at 00:30 UTC, met February 29th, and billed everyone twice."


def main() -> None:
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
