# Copyright (c) 2023 - Jose A. Romero (jromero132)

"""Advent of Code 2023 - Day 19, Task 2.

URL: https://adventofcode.com/2023/day/19
Author: Jose A. Romero
"""

import sys
from math import prod


def main() -> None:
    """Main entry point.

    Count rating combinations accepted by the workflow rules.
    """
    workflows, _ = sys.stdin.read().strip().split("\n\n")

    workflow = {}
    for w in workflows.split("\n"):
        idx = w.find("{")
        name, rules = w[:idx], w[idx + 1 : -1]
        rules = rules.split(",")
        rules[-1] = ["True", rules[-1]]
        for i in range(len(rules) - 1):
            rules[i] = rules[i].split(":")
        workflow[name] = rules

    ans = 0
    queue = [("in", [(1, 4000)] * 4, ["in"])]
    while queue:
        cur_workflow, cur_range, p = queue.pop()

        if cur_workflow in ("A", "R"):
            ans += prod(hi - lo + 1 for lo, hi in cur_range) if cur_workflow == "A" else 0
            continue

        rules = workflow[cur_workflow]
        for cond, dest in rules[:-1]:
            i = "xmas".index(cond[0])
            n = int(cond[2:])
            lo, hi = cur_range[i]
            matched = (lo, min(hi, n - 1)) if cond[1] == "<" else (max(lo, n + 1), hi)
            remaining = (max(lo, n), hi) if cond[1] == "<" else (lo, min(hi, n))
            if matched[0] <= matched[1]:
                next_range = cur_range.copy()
                next_range[i] = matched
                queue.append((dest, next_range, [*p, dest]))
            if remaining[0] > remaining[1]:
                break
            cur_range[i] = remaining
        else:
            queue.append((rules[-1][1], cur_range, [*p, rules[-1][1]]))

    print(ans)


if __name__ == "__main__":
    main()
