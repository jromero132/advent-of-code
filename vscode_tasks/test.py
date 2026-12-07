# Copyright (c) 2024-2026 - Jose A. Romero (jromero132)

"""Module for configuring and executing tests for Advent of Code tasks.

This module is responsible for setting up the necessary parameters to run tests on specific Advent
of Code solutions. It extracts relevant information from the file path and initiates the testing
process, ensuring that solutions are validated against expected outcomes.
"""

import argparse
import os
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import aoc

REPO_ROOT = Path(__file__).resolve().parents[1]


def parse_args() -> argparse.Namespace:
    """Parse a solution path and explicit answer-generation or submission options.

    Returns:
        The single-task configuration expected by the shared CLI test runner.
    """
    parser = argparse.ArgumentParser(description="Test the selected solution without submitting by default.")
    parser.add_argument("solution", type=Path, help="A main source file under year/YYYY/dayDD/taskN.")
    parser.add_argument(
        "-l", "--lang", "--language", choices=aoc.LANG_EXTENSION, help="Defaults to the file extension."
    )
    parser.add_argument(
        "-c", "--continue-on-failure", action="store_true", help="Run remaining samples after a failure."
    )
    parser.add_argument("-a", "--answer", action="store_true", help="Generate, save and copy the personal answer.")
    parser.add_argument("-s", "--submit", action="store_true", help="Generate and submit the personal answer.")
    args = parser.parse_args()
    source = args.solution.resolve()
    if not source.is_file():
        parser.error(f"Solution file does not exist: {source}")

    try:
        relative = source.relative_to(REPO_ROOT / "year")

    except ValueError:
        parser.error("Select a solution inside this repository's year directory.")

    match = re.fullmatch(r"(\d{4})/day(\d{2})/task([12])/main\.(\w+)", relative.as_posix())
    if match is None:
        parser.error("Expected a source path like year/YYYY/dayDD/taskN/main.py.")

    year, day, task, extension = match.groups()
    lang = args.lang or extension
    if aoc.LANG_EXTENSION.get(lang) != extension:
        parser.error("The selected language must match the solution file extension.")

    return argparse.Namespace(
        year=int(year),
        day=int(day),
        task=int(task),
        lang=lang,
        continue_on_failure=args.continue_on_failure,
        answer=args.answer,
        submit=args.submit,
    )


def main() -> None:
    """Main entry point.

    Validate the selected solution, generating or submitting answers only when explicitly
    requested.
    """
    aoc.configure_output()
    args = parse_args()
    os.chdir(REPO_ROOT)
    try:
        status = aoc.test(args)

    except (OSError, subprocess.CalledProcessError) as error:
        print(aoc.font_color_red("ERROR:"), str(error), file=sys.stderr)
        sys.exit(1)

    if status != "OK":
        sys.exit(1)


if __name__ == "__main__":
    main()
