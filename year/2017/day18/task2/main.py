# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2017 - Day 18, Task 2.

URL: https://adventofcode.com/2017/day/18
Author: Jose A. Romero
"""

import sys
from collections import deque


def value(token: str, registers: dict[str, int]) -> int:
    """Resolve an instruction operand as an integer or register value."""
    try:
        return int(token)
    except ValueError:
        return registers.get(token, 0)


def execute_instruction(
    instruction: list[str],
    pointer: int,
    program_id: int,
    runtime: tuple[list[dict[str, int]], list[deque[int]], list[int]],
) -> tuple[int, bool]:
    """Execute one instruction and return the next pointer and progress status."""
    registers, queues, send_counts = runtime
    operation, target = instruction[:2]
    current = registers[program_id]
    if operation == "snd":
        queues[1 - program_id].append(value(target, current))
        send_counts[program_id] += 1
    elif operation in {"set", "add", "mul", "mod"}:
        operand = value(instruction[2], current)
        previous = current.get(target, 0)
        if operation == "set":
            current[target] = operand
        elif operation == "add":
            current[target] = previous + operand
        elif operation == "mul":
            current[target] = previous * operand
        else:
            current[target] = previous % operand
    elif operation == "rcv":
        if not queues[program_id]:
            return pointer, False
        current[target] = queues[program_id].popleft()
    elif operation == "jgz" and value(target, current) > 0:
        return pointer + value(instruction[2], current), True
    return pointer + 1, True


def program_one_sends(program: list[list[str]]) -> int:
    """Run both programs until neither can make progress and return program one's sends."""
    registers = [{"p": 0}, {"p": 1}]
    queues = [deque(), deque()]
    pointers = [0, 0]
    send_counts = [0, 0]

    while True:
        progressed = False
        for program_id in (0, 1):
            pointer = pointers[program_id]
            if not 0 <= pointer < len(program):
                continue
            pointers[program_id], made_progress = execute_instruction(
                program[pointer],
                pointer,
                program_id,
                (registers, queues, send_counts),
            )
            progressed |= made_progress
        if not progressed:
            return send_counts[1]


def main() -> None:
    """Main entry point.

    Print how many values program one sends before the duet deadlocks.
    """
    program = [line.split() for line in sys.stdin.read().splitlines() if line.strip()]
    print(program_one_sends(program))


if __name__ == "__main__":
    main()
