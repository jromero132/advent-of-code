# Copyright (c) 2019 - Jose A. Romero (jromero132)

"""Advent of Code 2019 - Day 9, Task 1.

URL: https://adventofcode.com/2019/day/9
Author: Jose A. Romero
"""

import sys
from collections import defaultdict
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from collections.abc import Iterable


HALT_OPCODE = 99
JUMP_IF_FALSE_OPCODE = 6
JUMP_IF_TRUE_OPCODE = 5


class IntCode:
    """Execute an Intcode program with mutable memory and task-specific instructions."""

    def __init__(self, memory: list[int], initial_input: int) -> None:
        """Initialize Intcode memory, input and instruction state.

        Args:
            memory: The program's initial memory values.
            initial_input: The input value supplied to input instructions.
        """
        self.memory = defaultdict(int, enumerate(memory))
        self.initial_input = initial_input
        self.idx = 0
        self.base = 0

    def get_param(self, param: int) -> int:
        """Resolve a parameter's memory address from its addressing mode.

        Args:
            param: The one-based instruction parameter offset.

        Returns:
            The memory address used to read or write the parameter.
        """
        mode = (self.memory[self.idx] // (10 ** (1 + param))) % 10
        if mode == 0:
            return self.memory[self.idx + param]

        if mode == 1:
            return self.idx + param

        return self.base + self.memory[self.idx + param]

    def execute_arithmetic(self) -> None:  # opcode = 1, 2, 7, 8
        """Execute the current arithmetic or comparison instruction and advance."""
        param1 = self.memory[self.get_param(1)]
        param2 = self.memory[self.get_param(2)]
        output = self.get_param(3)

        match self.memory[self.idx] % 10:
            case 1:
                ans = param1 + param2

            case 2:
                ans = param1 * param2

            case 7:
                ans = int(param1 < param2)

            case 8:
                ans = int(param1 == param2)

        self.memory[output] = ans
        self.idx += 4

    def execute_input(self) -> None:  # opcode = 3
        """Store the configured input value and advance the instruction pointer."""
        param = self.get_param(1)
        self.memory[param] = self.initial_input
        self.idx += 2

    def execute_output(self) -> int:  # opcode = 4
        """Read the current output value and advance the instruction pointer.

        Returns:
            The value emitted by the output instruction.
        """
        out = self.memory[self.get_param(1)]
        self.idx += 2
        return out

    def execute_jump(self) -> None:  # opcode = 5, 6
        """Apply the current conditional jump or advance to the next instruction."""
        param1 = self.memory[self.get_param(1)]
        param2 = self.memory[self.get_param(2)]
        opcode = self.memory[self.idx] % 10
        self.idx = (
            param2
            if (opcode == JUMP_IF_TRUE_OPCODE and param1 != 0) or (opcode == JUMP_IF_FALSE_OPCODE and param1 == 0)
            else self.idx + 3
        )

    def execute_adjustment(self) -> None:  # opcode = 9
        """Adjust the relative addressing base and advance the instruction pointer."""
        param1 = self.memory[self.get_param(1)]
        self.base += param1
        self.idx += 2

    def run(self) -> Iterable[int]:
        """Execute instructions until the program halts, yielding its output values.

        Yields:
            Each value emitted by an output instruction.
        """
        while self.idx < len(self.memory) and self.memory[self.idx] != HALT_OPCODE:
            match self.memory[self.idx] % 10:
                case 1 | 2 | 7 | 8:
                    self.execute_arithmetic()

                case 3:
                    self.execute_input()

                case 4:
                    yield self.execute_output()

                case 5 | 6:
                    self.execute_jump()

                case 9:
                    self.execute_adjustment()


def main() -> None:
    """Main entry point.

    Run the BOOST Intcode program in test mode and print its output.
    """
    memory = [int(n) for n in sys.stdin.readline().split(",")]
    intcode = IntCode(memory, 1)
    print(",".join(str(x) for x in intcode.run()))


if __name__ == "__main__":
    main()
