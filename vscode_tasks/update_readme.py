# Copyright (c) 2024-2026 - Jose A. Romero (jromero132)

"""Update README statistics and additional-language solution coverage.

Count task directories for the stars display and discover non-Python solution files by year and day.
"""

import re
import sys
from pathlib import Path

YEAR_STATS_PER_ROW = 6
LAST_FULL_CALENDAR_YEAR = 2024
YEAR_DIR = "year"
REPO_ROOT = Path(__file__).resolve().parents[1]
README_FILE_PATH = REPO_ROOT / "readme.md"
LANGUAGE_NAMES = {"c": "C", "cpp": "C++", "cs": "C#", "go": "Go", "rs": "Rust"}
IGNORED_EXTENSIONS = {"py", "pyc", "exe", "dll", "o", "obj", "pdb"}

type LanguageDays = dict[str, dict[str, dict[int, set[int]]]]


def get_stars_data(year_dir: Path) -> list[tuple[str, int]]:
    """Retrieve the number of stars for each year in the Advent of Code.

    Count only task1 and task2 directories inside dayDD directories of four-digit years.
    Multiple source languages count once. These directory counts include unfinished tasks
    and do not verify stars against Advent of Code.

    Args:
        year_dir (Path): The path to the directory containing year subdirectories.

    Returns:
        list[tuple[str, int]]: A list of tuples where each tuple contains the year as a string and
            the corresponding count of stars (directories) as an integer.
    """
    print(f"Retrieving stars data for each year using the directory `{year_dir}`...")
    stars_data = [
        (
            year.name,
            sum(
                (day / task).is_dir()
                for day in year.iterdir()
                if day.is_dir() and re.fullmatch(r"day(?:0[1-9]|1\d|2[0-5])", day.name)
                for task in ("task1", "task2")
            ),
        )
        for year in sorted(year_dir.iterdir())
        if year.is_dir() and re.fullmatch(r"\d{4}", year.name)
    ]
    print(f"stars_data = {stars_data}")
    return stars_data


def _replace_marked_section(text: str, begin: str, end: str, content: str) -> str:
    """Replace a uniquely marked README section without accepting malformed markers.

    Args:
        text: The README contents being updated.
        begin: The section's opening marker.
        end: The section's closing marker.
        content: The replacement content between the markers.

    Returns:
        The README with the marked section replaced.

    Raises:
        ValueError: If markers are missing, duplicated or reversed.
    """
    if text.count(begin) != 1 or text.count(end) != 1:
        message = f"Expected exactly one pair of README markers: {begin} ... {end}"
        raise ValueError(message)

    start = text.index(begin) + len(begin)
    stop = text.index(end)
    if stop < start:
        message = f"README section ends before it begins: {begin}"
        raise ValueError(message)

    return text[:start] + content + text[stop:]


def get_language_data(year_dir: Path) -> LanguageDays:
    """Find non-Python solution files and their available parts.

    Args:
        year_dir: Directory containing the four-digit year directories.

    Returns:
        Years mapped to languages, days, and sets of available part numbers.
    """
    result: LanguageDays = {}
    for year in sorted(year_dir.iterdir()):
        if not year.is_dir() or not re.fullmatch(r"\d{4}", year.name):
            continue
        last_day = 25 if int(year.name) <= LAST_FULL_CALENDAR_YEAR else 12
        for day in sorted(year.iterdir()):
            if not day.is_dir() or not re.fullmatch(r"day(?:0[1-9]|1\d|2[0-5])", day.name):
                continue
            number = int(day.name[3:])
            if number > last_day:
                continue
            for part in (1, 2):
                task_dir = day / f"task{part}"
                for source in task_dir.glob("main.*"):
                    extension = source.suffix[1:].lower()
                    if not source.is_file() or extension in IGNORED_EXTENSIONS or not extension.isalnum():
                        continue
                    language = LANGUAGE_NAMES.get(extension, extension.upper())
                    result.setdefault(year.name, {}).setdefault(language, {}).setdefault(number, set()).add(part)
    return result


def format_days(days: set[int], last_day: int) -> str:
    """Format days as compact ranges, or ALL when the full calendar is present.

    Args:
        days: Day numbers to format.
        last_day: Last day of the year's Advent of Code calendar.

    Returns:
        A comma-separated string such as ``01-03, 05, 07-10``, or ``ALL``.
    """
    if days == set(range(1, last_day + 1)):
        return "ALL"
    ranges: list[str] = []
    start = end = None
    for day in sorted(days):
        if end is not None and day == end + 1:
            end = day
            continue
        if start is not None:
            ranges.append(f"{start:02d}-{end:02d}" if start != end else f"{start:02d}")
        start = end = day
    if start is not None:
        ranges.append(f"{start:02d}-{end:02d}" if start != end else f"{start:02d}")
    return ", ".join(ranges)


def format_language_days(days: dict[int, set[int]], last_day: int) -> str:
    """Format language coverage and identify days with only one part.

    Args:
        days: Days mapped to sets of available part numbers.
        last_day: Last day of the year's Advent of Code calendar.

    Returns:
        Compact day coverage with annotations for any missing parts.
    """
    summary = format_days(set(days), last_day)
    partial = [
        f"part {part} only: {format_days({day for day, parts in days.items() if parts == {part}}, last_day)}"
        for part in (1, 2)
        if any(parts == {part} for parts in days.values())
    ]
    return f"{summary} ({'; '.join(partial)})" if partial else summary


def update_readme_languages(path: Path, language_data: LanguageDays) -> None:
    """Replace the marked README language table with discovered solution coverage.

    Args:
        path: README file to update.
        language_data: Years mapped to language and part coverage.

    Raises:
        ValueError: If the table's markers are missing, duplicated or reversed.
    """
    rows = ["| Year | Language | Days |", "| --- | --- | --- |"]
    for year, languages in sorted(language_data.items()):
        names = sorted(languages)
        last_day = 25 if int(year) <= LAST_FULL_CALENDAR_YEAR else 12
        coverage = "<br>".join(format_language_days(languages[name], last_day) for name in names)
        rows.append(f"| [{year}]({YEAR_DIR}/{year}) | {'<br>'.join(names)} | {coverage} |")
    if not language_data:
        rows.append("| — | — | No additional solutions yet |")
    text = path.read_text(encoding="utf-8")
    updated = _replace_marked_section(
        text,
        "<!-- Additional languages: begin -->",
        "<!-- Additional languages: end -->",
        "\n" + "\n".join(rows) + "\n",
    )
    if updated != text:
        path.write_text(updated, encoding="utf-8", newline="\n")


def update_readme_file(path: Path, stars_data: list[tuple[str, int]]) -> None:
    """Update the readme file with badges for each year and a table of stars.

    This function generates badge links and a summary table for the Advent of Code stars based on
    the provided stars data, and updates the specified readme file accordingly.

    Args:
        path (Path): The path to the readme file to be updated.
        stars_data (list[tuple[str, int]]): A list of tuples containing the year as a string and
            the corresponding number of stars as an integer.

    Raises:
        FileNotFoundError: If the specified readme file does not exist.
        ValueError: If any required section markers are malformed.
    """
    print(f"Updating `{path}` file with stars_data = {stars_data}\n")

    badges_text = "".join(
        f"[![AoC {year}]("
        f"https://img.shields.io/badge/{year}-⭐%20{stars}-gray?logo=adventofcode&labelColor=8a2be2"
        f")](https://adventofcode.com/{year}){'  ' if i % YEAR_STATS_PER_ROW == 0 else ''}\n"
        for i, (year, stars) in enumerate(stars_data, start=1)
    )
    print(f"Badges:\n{badges_text}\n")

    table_text = "| Year | Stars | Advent of Code Link |\n| :--: | :---: | :--: |\n" + "".join(
        f"| [{year}]({YEAR_DIR}/{year}) | ⭐️{stars}  | https://adventofcode.com/{year} |\n"
        for year, stars in stars_data
    )
    print(f"Table:\n{table_text}\n")

    with path.open(encoding="utf-8") as f:
        readme_text = f.read()
    original_text = readme_text

    print(f"Replacing `{path}` file with the badges and the table...")

    # Place badges
    badges_begin_mark = r"<!-- Badges of stars: begin -->"
    badges_end_mark = r"<!-- Badges of stars: end -->"
    readme_text = _replace_marked_section(readme_text, badges_begin_mark, badges_end_mark, "\n" + badges_text)

    # Place sum of stars
    sum_of_stars = sum(stars for _, stars in stars_data)
    print(f"Replacing `{path}` file with sum of stars: {sum_of_stars}")
    sum_of_stars_marks = (
        (r"<!-- sum of stars 1: begin -->", r"<!-- sum of stars 1: end -->"),
        (r"<!-- sum of stars 2: begin -->", r"<!-- sum of stars 2: end -->"),
    )
    for begin_mark, end_mark in sum_of_stars_marks:
        readme_text = _replace_marked_section(readme_text, begin_mark, end_mark, f"(⭐ {sum_of_stars})")

    # Place table
    table_begin_mark = r"<!-- Table summary of years: begin -->"
    table_end_mark = r"<!-- Table summary of years: end -->"
    readme_text = _replace_marked_section(readme_text, table_begin_mark, table_end_mark, "\n" + table_text)

    if readme_text != original_text:
        print(f"Saving `{path}` file...")
        path.write_text(readme_text, encoding="utf-8", newline="\n")

    print(f"File `{path}` updated successfully with the number of AoC stars!")


def main() -> None:
    """Main entry point.

    Refresh README statistics and additional-language solution coverage.
    """
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    stars_data = get_stars_data(REPO_ROOT / YEAR_DIR)
    update_readme_file(README_FILE_PATH, stars_data)
    update_readme_languages(README_FILE_PATH, get_language_data(REPO_ROOT / YEAR_DIR))


if __name__ == "__main__":
    main()
