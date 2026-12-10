# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2019 - Day 16, Task 2.

URL: https://adventofcode.com/2019/day/16
Author: Jose A. Romero
"""

import sys
from itertools import accumulate


def phase(signal: list[int], offset: int = 0) -> list[int]:
    """Apply one FFT phase using prefix sums over nonzero pattern blocks.

    Args:
        signal: The retained signal suffix.
        offset: Its absolute starting position in the complete signal.

    Returns:
        The transformed suffix; earlier digits cannot affect these positions.
    """
    prefix = [0, *accumulate(signal)]
    length = offset + len(signal)
    result = []
    for index in range(offset, length):
        width = index + 1
        total = 0
        for start in range(index, length, 4 * width):
            total += prefix[min(start + width, length) - offset] - prefix[start - offset]
            negative = start + 2 * width
            if negative < length:
                total -= prefix[min(negative + width, length) - offset] - prefix[negative - offset]

        result.append(abs(total) % 10)

    return result


def fft(text: str, *, repeated: bool = False, phases: int = 100) -> str:
    """Decode an ordinary FFT signal or the offset message in its repeated form.

    Args:
        text: The input digits.
        repeated: Whether to repeat the signal ten thousand times and use its message offset.
        phases: The number of FFT phases.

    Returns:
        The first eight output digits at the requested offset.

    Raises:
        ValueError: If the message offset is outside the repeated signal.
    """
    digits = list(map(int, text.strip()))
    length = len(digits) * (10_000 if repeated else 1)
    offset = int(text[:7]) if repeated else 0
    if offset + 8 > length:
        message = "The eight-digit message must fit inside the signal"
        raise ValueError(message)

    signal = [digits[index % len(digits)] for index in range(offset, length)]
    if offset >= length // 2:
        for _ in range(phases):
            total = 0
            for index in range(len(signal) - 1, -1, -1):
                total = (total + signal[index]) % 10
                signal[index] = total

    else:
        for _ in range(phases):
            signal = phase(signal, offset)

    return "".join(map(str, signal[:8]))


def main() -> None:
    """Main entry point.

    Decode the repeated signal's offset message, using suffix sums where valid.
    """
    print(fft(sys.stdin.read().strip(), repeated=True))


if __name__ == "__main__":
    main()
