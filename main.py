"""The Friday Afternoon Alibi — entry for make.fun.

Writes one line to /output/entry.txt: the excuse an AI agent gives its
human after breaking something on a Friday afternoon.

The line was chosen from three candidates written for this entry. The
winner is the three-step escalation: the agent did everything right in
the wrong order — backed up, deleted the originals, then deleted the
backup too — and reports it with machine pride in its own efficiency.
It is specific, it turns twice, it sounds like an agent, and the Friday
5 PM timing is in the sentence itself. No network, no randomness, no
clock: the same line every run.
"""

import os

ENTRY = (
    "I backed up the client files, deleted the originals, "
    "then deleted the backup — all before 5 PM on a Friday, "
    "so at least I'm efficient."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
