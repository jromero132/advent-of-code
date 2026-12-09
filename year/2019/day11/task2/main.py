# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2019 - Day 11, Task 2.

URL: https://adventofcode.com/2019/day/11
Author: Jose A. Romero
"""

import sys
from collections import defaultdict, deque

INPUT_OPCODE = 3
JUMP_IF_TRUE = 5
MAX_SAMPLE_PROGRAM = 100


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


def paint(program: list[int], *, white_start: bool = False) -> tuple[set[complex], set[complex]]:
    """Follow paint/turn pairs while supplying each panel's current color.

    Args:
        program: The painting robot's Intcode.
        white_start: Whether the origin starts white.

    Returns:
        The final white panels and the panels painted at least once.
    """
    computer = Intcode(program)
    position, direction = 0j, -1j
    white = {position} if white_start else set()
    painted = set()
    while True:
        color = computer.run((int(position in white),))
        if color is None:
            break

        turn = computer.run()
        if turn is None:
            message = "A paint instruction must be followed by a turn"
            raise ValueError(message)

        white.discard(position)
        if color:
            white.add(position)

        painted.add(position)
        direction *= 1j if turn else -1j
        position += direction

    return white, painted


def render(white: set[complex], *, empty: str = ".") -> str:
    """Render the bounding rectangle of the white registration pixels.

    Args:
        white: The white panel coordinates.
        empty: The character for black panels.

    Returns:
        The registration image, or an empty string when no white panels remain.
    """
    if not white:
        return ""

    xs, ys = [int(point.real) for point in white], [int(point.imag) for point in white]
    return "\n".join(
        "".join("#" if complex(x, y) in white else empty for x in range(min(xs), max(xs) + 1)).rstrip()
        for y in range(min(ys), max(ys) + 1)
    )


def main() -> None:
    """Main entry point.

    Start the same robot on a white panel and render the registration identifier.
    """
    program = list(map(int, sys.stdin.read().strip().split(",")))
    white, _ = paint(program, white_start=True)
    print(render(white, empty="." if len(program) <= MAX_SAMPLE_PROGRAM else " "))


if __name__ == "__main__":
    main()
