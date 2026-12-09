# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2021 - Day 24, Task 2.

URL: https://adventofcode.com/2021/day/24
Author: Jose A. Romero
"""

import sys

Registers = tuple[int, int, int, int]
Block = list[list[str]]
REGISTERS = "wxyz"
MONAD_BLOCK = """inp w
mul x 0
add x z
mod x 26
div z 1
add x 0
eql x w
eql x 0
mul y 0
add y 25
mul y x
add y 1
mul z y
mul y 0
add y w
add y 0
mul y x
add z y"""
PARAMETERS = (4, 5, 15)
BASE = 26
MAX_ADDITION = 16
MAX_DIGIT = 9


def execute(block: Block, initial: Registers, digit: int) -> Registers:
    """Execute one input block with exact ALU integer arithmetic.

    Args:
        block: The instructions beginning with one input operation.
        initial: The incoming register values.
        digit: The input digit for this block.

    Returns:
        The four outgoing register values.

    Raises:
        ValueError: If an instruction has an unknown operation.
    """
    registers = list(initial)
    for instruction in block:
        operation, target = instruction[:2]
        index = REGISTERS.index(target)
        if operation == "inp":
            registers[index] = digit
            continue

        operand = instruction[2]
        value = registers[REGISTERS.index(operand)] if operand in REGISTERS else int(operand)
        match operation:
            case "add":
                registers[index] += value

            case "mul":
                registers[index] *= value

            case "div":
                quotient = abs(registers[index]) // abs(value)
                registers[index] = -quotient if (registers[index] < 0) != (value < 0) else quotient

            case "mod":
                assert registers[index] >= 0
                assert value > 0
                registers[index] %= value

            case "eql":
                registers[index] = int(registers[index] == value)

            case _:
                message = f"Unknown ALU operation: {operation}"
                raise ValueError(message)

    return tuple(registers)


def monad_model(blocks: list[Block], *, maximize: bool) -> str | None:
    """Solve canonical MONAD blocks as balanced base-twenty-six stack constraints.

    Args:
        blocks: The parsed ALU input blocks.
        maximize: Whether to choose the largest rather than smallest valid digits.

    Returns:
        The optimal model number, or no fast path for a different program structure.

    Raises:
        ValueError: If a digit constraint cannot be satisfied.
    """
    skeleton = [line.split() for line in MONAD_BLOCK.splitlines()]
    stack = []
    digits = [0] * len(blocks)
    for index, block in enumerate(blocks):
        if len(block) != len(skeleton) or any(
            (line[:2] != expected[:2] or len(line) != len(expected)) if i in PARAMETERS else line != expected
            for i, (line, expected) in enumerate(zip(block, skeleton, strict=True))
        ):
            return None

        divisor, comparison, addition = (int(block[i][2]) for i in PARAMETERS)
        if not 0 <= addition <= MAX_ADDITION:
            return None

        if divisor == 1 and comparison > MAX_DIGIT:
            stack.append((index, addition))

        elif divisor == BASE and stack:
            previous, pushed = stack.pop()
            difference = pushed + comparison
            low, high = max(1, 1 - difference), min(MAX_DIGIT, MAX_DIGIT - difference)
            if low > high:
                message = "No model number satisfies the MONAD digit constraints"
                raise ValueError(message)

            digits[previous] = high if maximize else low
            digits[index] = digits[previous] + difference

        else:
            return None

    return None if stack else "".join(map(str, digits))


def model_number(text: str, *, maximize: bool = False) -> str:
    """Find an optimal accepted model, with a generic state search for small programs.

    Args:
        text: The ALU program.
        maximize: Whether to find the largest rather than smallest model.

    Returns:
        The optimal nonzero-digit input leaving register z equal to zero.

    Raises:
        ValueError: If no model is accepted.
    """
    blocks = []
    for line in text.splitlines():
        instruction = line.split()
        if not instruction:
            continue

        if instruction[0] == "inp":
            blocks.append([])

        blocks[-1].append(instruction)

    candidate = monad_model(blocks, maximize=maximize)
    if candidate is not None:
        registers = (0, 0, 0, 0)
        for block, digit in zip(blocks, candidate, strict=True):
            registers = execute(block, registers, int(digit))

        assert registers[-1] == 0
        return candidate

    choose = max if maximize else min
    states = {(0, 0, 0, 0): ""}
    for block in blocks:
        following = {}
        for registers, prefix in states.items():
            for digit in range(1, MAX_DIGIT + 1):
                result = execute(block, registers, digit)
                candidate = prefix + str(digit)
                previous = following.get(result)
                following[result] = candidate if previous is None else choose(previous, candidate)

        states = following

    accepted = [prefix for registers, prefix in states.items() if registers[-1] == 0]
    if not accepted:
        message = "No model number is accepted by the ALU program"
        raise ValueError(message)

    return choose(accepted)


def main() -> None:
    """Main entry point.

    Reuse the same constraints and interpreter to find the smallest accepted model.
    """
    print(model_number(sys.stdin.read()))


if __name__ == "__main__":
    main()
