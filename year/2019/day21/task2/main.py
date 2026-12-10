# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2019 - Day 21, Task 2.

URL: https://adventofcode.com/2019/day/21
Author: Jose A. Romero
"""

import sys
from collections import defaultdict, deque

INPUT_OPCODE = 3
JUMP_IF_TRUE = 5


class Intcode:
    """Run a resumable Intcode computer with sparse memory and queued input."""

    def __init__(self, program: list[int], inputs: tuple[int, ...] = ()) -> None:
        """Initialize an independent computer.

        Args:
            program: The initial memory cells.
            inputs: Values queued before execution begins.
        """
        self.memory = defaultdict(int, enumerate(program))
        self.inputs = deque(inputs)
        self.pointer = 0
        self.base = 0
        self.halted = False

    def copy(self) -> Intcode:
        """Clone the complete machine state.

        Returns:
            An independently mutable computer at the same instruction.
        """
        other = Intcode([])
        other.memory = self.memory.copy()
        other.inputs = self.inputs.copy()
        other.pointer, other.base, other.halted = self.pointer, self.base, self.halted
        return other

    def address(self, offset: int) -> int:
        """Resolve a parameter's position, immediate or relative address.

        Args:
            offset: The one-based parameter position.

        Returns:
            The effective memory address.
        """
        mode = self.memory[self.pointer] // 10 ** (offset + 1) % 10
        match mode:
            case 0:
                return self.memory[self.pointer + offset]

            case 1:
                return self.pointer + offset

            case 2:
                return self.base + self.memory[self.pointer + offset]

            case _:
                message = f"Unknown parameter mode: {mode}"
                raise ValueError(message)

    def arithmetic(self, opcode: int) -> None:
        """Execute arithmetic and comparison instructions.

        Args:
            opcode: The current operation number.
        """
        left, right = self.memory[self.address(1)], self.memory[self.address(2)]
        match opcode:
            case 1:
                value = left + right

            case 2:
                value = left * right

            case 7:
                value = int(left < right)

            case 8:
                value = int(left == right)

            case _:
                message = f"Unknown arithmetic opcode: {opcode}"
                raise ValueError(message)

        self.memory[self.address(3)] = value
        self.pointer += 4

    def execute(self, opcode: int) -> int | None:
        """Execute one instruction, returning an output only when one is emitted.

        Args:
            opcode: The current operation number.

        Returns:
            An emitted value, or no output.
        """
        match opcode:
            case 1 | 2 | 7 | 8:
                self.arithmetic(opcode)

            case 3:
                self.memory[self.address(1)] = self.inputs.popleft()
                self.pointer += 2

            case 4:
                value = self.memory[self.address(1)]
                self.pointer += 2
                return value

            case 5 | 6:
                condition = self.memory[self.address(1)] != 0
                self.pointer = (
                    self.memory[self.address(2)] if condition == (opcode == JUMP_IF_TRUE) else self.pointer + 3
                )

            case 9:
                self.base += self.memory[self.address(1)]
                self.pointer += 2

            case 99:
                self.halted = True

            case _:
                message = f"Unknown Intcode opcode: {opcode}"
                raise ValueError(message)

        return None

    def run(self, inputs: tuple[int, ...] = ()) -> int | None:
        """Resume until output, an unavailable input or a halt.

        Args:
            inputs: Additional values appended to the input queue.

        Returns:
            The next output, or no value when blocked or halted.
        """
        self.inputs.extend(inputs)
        while not self.halted:
            opcode = self.memory[self.pointer] % 100
            if opcode == INPUT_OPCODE and not self.inputs:
                return None

            value = self.execute(opcode)
            if value is not None:
                return value

        return None


ASCII_LIMIT = 255


def spring_script(*, running: bool = False) -> str:
    """Build a jump predicate requiring a safe landing and a hole before it.

    Running additionally requires either immediate continuation at E or another landing at H.

    Args:
        running: Whether to use the extended running-mode sensors.

    Returns:
        The newline-terminated SpringScript program.
    """
    instructions = ["NOT A J", "NOT B T", "OR T J", "NOT C T", "OR T J", "AND D J"]
    if running:
        instructions.extend(("NOT E T", "NOT T T", "OR H T", "AND T J"))
    instructions.append("RUN" if running else "WALK")
    return "\n".join(instructions) + "\n"


def damage(program: list[int], *, running: bool = False) -> int:
    """Supply the springdroid script and read its successful hull-damage report.

    Args:
        program: The springdroid's Intcode.
        running: Whether to enable the longer-range running strategy.

    Returns:
        The reported hull damage.

    Raises:
        ValueError: If the springdroid reports failure instead of hull damage.
    """
    computer = Intcode(program, tuple(map(ord, spring_script(running=running))))
    transcript = []
    while (value := computer.run()) is not None:
        if value > ASCII_LIMIT:
            return value
        transcript.append(chr(value))
    message = "The springdroid did not report hull damage:\n" + "".join(transcript)
    raise ValueError(message)


def main() -> None:
    """Main entry point.

    Extend the jump predicate with safe continuation and run using the farther sensors.
    """
    print(damage(list(map(int, sys.stdin.read().strip().split(","))), running=True))


if __name__ == "__main__":
    main()
