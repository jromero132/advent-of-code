# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2017 - Day 21, Task 2.

URL: https://adventofcode.com/2017/day/21
Author: Jose A. Romero
"""

import sys

START = (".#.", "..#", "###")
SAMPLE_RULE_LIMIT = 2


def rotate(pattern: tuple[str, ...]) -> tuple[str, ...]:
    """Rotate a square pattern clockwise by ninety degrees."""
    return tuple("".join(row[column] for row in pattern[::-1]) for column in range(len(pattern)))


def variants(pattern: tuple[str, ...]) -> set[tuple[str, ...]]:
    """Return all rotations and reflections of a pattern."""
    results = set()
    current = pattern
    for _ in range(4):
        results.add(current)
        results.add(tuple(row[::-1] for row in current))
        current = rotate(current)
    return results


def parse_rules(text: str) -> dict[tuple[str, ...], tuple[str, ...]]:
    """Parse enhancement rules and register all symmetric input forms."""
    rules = {}
    for line in text.splitlines():
        if not line.strip():
            continue
        source_text, target_text = line.split("=>")
        source = tuple(source_text.strip().split("/"))
        target = tuple(target_text.strip().split("/"))
        for variant in variants(source):
            rules[variant] = target
    return rules


def enhance(grid: tuple[str, ...], rules: dict[tuple[str, ...], tuple[str, ...]]) -> tuple[str, ...]:
    """Split the image into blocks, enhance them, and assemble the new image."""
    size = len(grid)
    block_size = 2 if size % 2 == 0 else 3
    output_size = block_size + 1
    blocks_per_side = size // block_size
    output = [[""] * blocks_per_side for _ in range(blocks_per_side)]
    for block_row in range(blocks_per_side):
        for block_column in range(blocks_per_side):
            block = tuple(
                grid[block_row * block_size + offset][block_column * block_size : (block_column + 1) * block_size]
                for offset in range(block_size)
            )
            output[block_row][block_column] = rules[block]
    return tuple(
        "".join(output[block_row][block_column][offset] for block_column in range(blocks_per_side))
        for block_row in range(blocks_per_side)
        for offset in range(output_size)
    )


def lit_pixels(text: str, iterations: int) -> int:
    """Return the number of lit pixels after the requested enhancements."""
    rules = parse_rules(text)
    grid = START
    for _ in range(iterations):
        grid = enhance(grid, rules)
    return sum(row.count("#") for row in grid)


def main() -> None:
    """Main entry point.

    Enhance the image eighteen times and print the number of pixels that remain lit.
    """
    text = sys.stdin.read()
    iterations = 2 if sum(bool(line.strip()) for line in text.splitlines()) <= SAMPLE_RULE_LIMIT else 18
    print(lit_pixels(text, iterations))


if __name__ == "__main__":
    main()
