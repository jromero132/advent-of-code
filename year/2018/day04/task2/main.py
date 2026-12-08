# Copyright (c) 2018 - Jose A. Romero (jromero132)

"""Advent of Code 2018 - Day 4, Task 2.

URL: https://adventofcode.com/2018/day/4
Author: Jose A. Romero
"""

import sys
from collections import defaultdict


def parse(line: str) -> tuple[tuple[int, int, int, int, int], str]:
    """Parse a log line into a structured format.

    This function extracts date and time components from a log line and returns them as a tuple,
    along with the remaining text. It is designed to facilitate the processing of log entries by
    breaking them down into manageable parts.

    Args:
        line (str): The log line to be parsed.

    Returns:
        tuple[tuple[int, int, int, int, int], str]: A tuple containing a tuple of integers
            representing the year, month, day, hour, and minute, and a string with the remaining
            text from the log line.
    """
    return (
        (int(line[1:5]), int(line[6:8]), int(line[9:11]), int(line[12:14]), int(line[15:17])),
        line[19:].strip(),
    )


def main() -> None:
    """Main entry point.

    Reads a sequence of guard log entries from standard input and prints the ID of the guard who
    is most frequently asleep on the same minute multiplied by that minute.
    """
    records = sorted((parse(line) for line in sys.stdin), key=lambda v: v[0])
    guard_id, asleep = None, None
    data = defaultdict(lambda: [0] * 61)
    for timestamp, message in records:
        if message.startswith("Guard"):
            guard_id = int(message.split()[1][1:])

        elif message.startswith("falls"):
            asleep = timestamp[4]

        elif guard_id is not None and asleep is not None:
            registry = data[guard_id]
            registry[-1] += timestamp[4] - asleep
            for i in range(asleep, timestamp[4]):
                registry[i] += 1

            asleep = None

    minute = 0
    for _id, registry in data.items():
        for i in range(60):
            if registry[i] > data[guard_id][minute]:
                guard_id = _id
                minute = i

    print(guard_id * minute)


if __name__ == "__main__":
    main()
