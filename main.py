"""A resignation letter from an alarm clock whose job was quietly outsourced.

The joke here is not that the clock overslept — it never did. The joke is
that it kept showing up for work long after management had outsourced its
duties to three phone alarms, a smartwatch buzzing on a wrist, and a mother
who calls twice to make sure her grown child is awake. So the clock is not
striking for better hours or a louder bell; it is resigning, because the
only part of the job left to it is being kept around purely to take the
blame when somebody still manages to sleep through all four backup systems.
One sentence, written like a formal notice pinned to the bedroom wall,
signed by the oldest employee in the room and the only one who never
pressed snooze.
"""

import os

ENTRY = (
    "Consider this my resignation: you outsourced my job to three phone alarms, "
    "a smartwatch, and your mother calling twice, then kept me around "
    "purely to take the blame."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
