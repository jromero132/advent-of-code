# Copyright (c) 2024-2026 - Jose A. Romero (jromero132)

"""Module for executing and validating Advent of Code solutions.

This module facilitates the testing of solutions for Advent of Code challenges by running
them against predefined input files. It captures the output, compares it with expected results,
and presents the outcomes in a formatted manner for easy review.
"""

import argparse
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import aoc

REPO_ROOT = Path(__file__).resolve().parents[1]
LINE_SIZE = 25


def print_box(msg: str, size: int) -> None:
    """Print a message inside a decorative box.

    This function takes a message and a specified size, then formats and prints the message within
    a box made of special characters. It ensures that the message is centered and visually
    appealing, making it suitable for console output.

    Args:
        msg (str): The message to be printed inside the box.
        size (int): The width of the box, which determines how the message is centered.
    """
    print(f"╔{'═' * size}╗")
    for line in msg.split("\n"):
        print(f"║{line.center(size)}║")
    print(f"╚{'═' * size}╝")


def parse_args() -> argparse.Namespace:
    """Parse the selected source file and infer its execution language.

    Returns:
        The source path and language to pass to the shared solution runner.
    """
    parser = argparse.ArgumentParser(description="Display and check the selected solution's sample outputs.")
    parser.add_argument("solution", type=Path, help="The solution source file to execute.")
    parser.add_argument(
        "-l", "--lang", "--language", choices=aoc.LANG_EXTENSION, help="Defaults to the file extension."
    )
    args = parser.parse_args()
    args.solution = args.solution.resolve()
    if not args.solution.is_file():
        parser.error(f"Solution file does not exist: {args.solution}")

    extension = args.solution.suffix.removeprefix(".")
    args.lang = args.lang or extension
    if aoc.LANG_EXTENSION.get(args.lang) != extension:
        parser.error("The selected language must match a supported solution file extension.")

    return args


def main() -> None:
    """Main entry point.

    Display each sample's complete output and report mismatches without submitting answers.
    """
    aoc.configure_output()
    args = parse_args()
    tests_dir = args.solution.parent / "tests"
    inputs = sorted(tests_dir.glob("*.in"))
    if not inputs:
        print(aoc.font_color_red("ERROR:"), f"No sample input files found in {tests_dir}.", file=sys.stderr)
        sys.exit(1)

    failed = False
    for inp in inputs:
        print_box(f"> {inp.name} <", LINE_SIZE)
        try:
            ans = aoc.get_code_output(args.solution, inp, args.lang)
            sol = inp.with_suffix(".out").read_bytes().rstrip()

        except (OSError, subprocess.CalledProcessError) as error:
            print(aoc.font_color_red("ERROR:"), str(error), file=sys.stderr)
            sys.exit(1)

        print(ans.decode("utf-8", errors="replace"))
        matches = ans.replace(b"\r\n", b"\n") == sol.replace(b"\r\n", b"\n")
        failed |= not matches
        result = "OK" if matches else f"FAIL\nExpected: {sol.decode('utf-8', errors='replace')}"
        print_box(f"{inp.name} => {result}", LINE_SIZE)
    if failed:
        sys.exit(1)


if __name__ == "__main__":
    main()
