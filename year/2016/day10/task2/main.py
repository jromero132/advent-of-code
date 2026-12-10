# Copyright (c) 2016 - Jose A. Romero (jromero132)

"""Advent of Code 2016 - Day 10, Task 2.

URL: https://adventofcode.com/2016/day/10
Author: Jose A. Romero
"""

import sys
from collections import defaultdict


def main() -> None:
    """Main entry point.

    Reads instructions from standard input, simulates the behavior of bots passing microchips,
    and prints the product of the values in outputs 0, 1, and 2.
    """
    num_of_bots_in_sample = 2

    bots, outputs, instructions, queue = defaultdict(list), {}, {}, []
    for line in sys.stdin:
        lp = line.split()  # lp: line_parts
        if not lp:
            continue
        if lp[0] == "value":
            bot = int(lp[-1])
            bots[bot].append(int(lp[1]))
            if len(bots[bot]) == num_of_bots_in_sample:
                bots[bot].sort()
                queue.append(bot)

        else:
            instructions[int(lp[1])] = ((lp[5], int(lp[6])), (lp[10], int(lp[11])))

    i = 0
    while i < len(queue):
        bot = queue[i]
        for val, (dest, num) in zip(bots[bot], instructions[bot], strict=False):
            if dest == "bot":
                bots[num].append(val)
                if len(bots[num]) == num_of_bots_in_sample:
                    bots[num].sort()
                    queue.append(num)

            else:
                outputs[num] = val

        bots[bot] = []
        i += 1

    print(outputs[0] * outputs[1] * outputs[2])


if __name__ == "__main__":
    main()
