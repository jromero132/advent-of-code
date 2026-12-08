# Copyright (c) 2022 - Jose A. Romero (jromero132)

"""Advent of Code 2022 - Day 11, Task 2.

URL: https://adventofcode.com/2022/day/11
Author: Jose A. Romero
"""

import math
import re
import sys
from dataclasses import dataclass
from operator import add, mul

OPERATIONS = {"+": add, "*": mul}


@dataclass
class Monkey:
    """Represents a monkey in a simulation with specific attributes and behaviors.

    This class models a monkey that holds a list of items and performs operations based on defined
    rules. It includes attributes for the monkey's index, operation, division criteria, and the
    results of its actions, as well as a counter for the number of items inspected.

    Args:
        idx (int): The unique identifier for the monkey.
        items (list): A list of items held by the monkey.
        op (str): The operation that the monkey performs on its items.
        div (int): The divisor used for determining the outcome of the operation.
        result_true (int): The index of the monkey to which the result is sent if the condition is
            true.
        result_false (int): The index of the monkey to which the result is sent if the condition is
            false.
        items_inspected (int, optional): The count of items inspected by the monkey. Defaults to 0.

    """

    idx: int
    items: list
    op: str
    div: int
    result_true: int
    result_false: int
    items_inspected: int = 0

    def inspect_item(self, old: int) -> int:
        """Apply the monkey's addition or multiplication operation to an item.

        Args:
            old: The item's current worry level.

        Returns:
            The worry level before modular reduction is applied.
        """
        left, operation, right = self.op.split()
        return OPERATIONS[operation](old if left == "old" else int(left), old if right == "old" else int(right))


def main() -> None:
    """Main entry point.

    Simulate extended monkey inspections using modular worry levels.
    """
    pattern = (
        r"Monkey (\d+):\n  Starting items: (.*)\n  Operation: new = (.*)\n  Test: divisible by (\d+)\n"
        r"    If true: throw to monkey (\d+)\n    If false: throw to monkey (\d+)"
    )

    monkeys_data = sys.stdin.read().split("\n\n")
    monkeys = []
    lcm = 1  # least common multiple for all numbers in test
    for monkey_data in monkeys_data:
        d = re.match(pattern, monkey_data).groups()
        monkeys.append(
            Monkey(
                int(d[0]),
                [int(x) for x in d[1].split(", ")],
                d[2],
                int(d[3]),
                int(d[4]),
                int(d[5]),
            ),
        )
        lcm = math.lcm(lcm, monkeys[-1].div)  # update lcm

    for _ in range(10000):
        for monkey in monkeys:
            monkey.items_inspected += len(monkey.items)  # update items processed
            items, monkey.items = [monkey.inspect_item(old) % lcm for old in monkey.items], []
            for item in items:
                monkeys[monkey.result_true if item % monkey.div == 0 else monkey.result_false].items.append(item)

    most_active = sorted((monkey.items_inspected for monkey in monkeys), reverse=True)
    print(most_active[0] * most_active[1])


if __name__ == "__main__":
    main()
