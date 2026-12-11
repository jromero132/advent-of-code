# Copyright (c) 2024-2026 - Jose A. Romero (jromero132)

"""Main module for the Advent of Code project.

This module provides a command-line interface for managing and testing solutions to Advent of Code
challenges. It includes functionality for creating tasks, running tests, submit answers and
parsing command-line arguments to facilitate user interaction with the project.

The module defines various subcommands, each associated with specific actions, and utilizes
argument parsing to handle user inputs effectively.
"""

import argparse
import datetime as dt
import inspect
import multiprocessing
import os
import re
import shutil
import signal
import subprocess
import sys
from collections import defaultdict, deque
from concurrent.futures import ProcessPoolExecutor, as_completed
from contextlib import ExitStack, nullcontext, redirect_stderr, redirect_stdout, suppress
from http import HTTPStatus
from pathlib import Path
from tempfile import TemporaryDirectory, TemporaryFile
from time import perf_counter, sleep
from typing import TYPE_CHECKING, BinaryIO, cast

import bs4
import pyperclip
import requests
from dotenv import load_dotenv

if TYPE_CHECKING:
    from collections.abc import Callable
    from multiprocessing.synchronize import Event

DAY_PATH = "year/{year}/day{day:02}"
TASK_PATH = DAY_PATH + "/task{task}"
TESTS_PATH = f"{TASK_PATH}/tests"
REQUESTS_TIMEOUT = 5  # 5 seconds
REQUEST_INTERVAL = 1.0
REPO_URL = "https://github.com/jromero132/advent-of-code"
BATCH_FULL_VERBOSITY = 2
FINAL_STAR_TASK = 2
_batch_cancel_event: Event | None = None
_request_times: deque[float] = deque(maxlen=1)

LANG_EXTENSION = {
    "py": "py",
    "python": "py",
    "cpp": "cpp",
    "c++": "cpp",
    "cpp98": "cpp",
    "c++98": "cpp",
    "cpp11": "cpp",
    "c++11": "cpp",
    "cpp14": "cpp",
    "c++14": "cpp",
    "cpp17": "cpp",
    "c++17": "cpp",
    "cpp20": "cpp",
    "c++20": "cpp",
    "c": "c",
    "cs": "cs",
    "c#": "cs",
    "csharp": "cs",
    "go": "go",
}

try:
    load_dotenv(encoding="utf-8-sig")

except UnicodeDecodeError as error:
    try:
        if error.object.startswith(b"\xff\xfe\x00\x00") or not error.object.startswith((b"\xff\xfe", b"\xfe\xff")):
            raise
        load_dotenv(encoding="utf-16")

    except UnicodeDecodeError:
        message = (
            "Could not read the .env file. In VS Code, open .env and select "
            "Save with Encoding > UTF-8 from the encoding menu."
        )
        raise SystemExit(message) from None


def font_color(txt: str, color: str) -> str:
    """Format the given text with the specified color.

    This function takes a string and a color code, returning the text wrapped in the color code
    for terminal output. The formatting is reset after the text to ensure subsequent text is not
    affected.

    Args:
        txt (str): The text to be formatted.
        color (str): The color code to apply to the text.

    Returns:
        str: The formatted text with the specified color.
    """
    return f"{color}{txt}\033[0m"


def font_color_green(txt: str) -> str:
    """Format the given text in green color.

    This function wraps the provided text in a green color code for terminal output, allowing the
    text to be displayed in green. It utilizes the `font_color` function to apply the formatting.

    Args:
        txt (str): The text to be formatted in green.

    Returns:
        str: The formatted text in green color.
    """
    return font_color(txt, "\033[92m")


def font_color_red(txt: str) -> str:
    """Format the given text in red color.

    This function wraps the provided text in a red color code for terminal output, allowing the
    text to be displayed in red. It utilizes the `font_color` function to apply the formatting.

    Args:
        txt (str): The text to be formatted in red.

    Returns:
        str: The formatted text in red color.
    """
    return font_color(txt, "\033[91m")


def font_color_orange(txt: str) -> str:
    """Format the given text in orange color.

    This function wraps the provided text in an orange color code for terminal output, allowing
    the text to be displayed in orange. It utilizes the `font_color` function to apply the
    formatting.

    Args:
        txt (str): The text to be formatted in orange.

    Returns:
        str: The formatted text in orange color.
    """
    return font_color(txt, "\033[93m")


def font_color_blue(txt: str) -> str:
    """Format the given text in blue color.

    This function wraps the provided text in a blue color code for terminal output, allowing the
    text to be displayed in blue. It utilizes the `font_color` function to apply the formatting.

    Args:
        txt (str): The text to be formatted in blue.

    Returns:
        str: The formatted text in blue color.
    """
    return font_color(txt, "\033[94m")


def font_color_status(status: str, text: str | None = None) -> str:
    """Color a batch status using the same palette as single-task tests.

    Args:
        status: An OK, FAIL, ERROR or INCOMPLETE result.
        text: Optional text to color instead of the status alone.

    Returns:
        The text wrapped in the appropriate terminal color.
    """
    colors = {
        "OK": font_color_green,
        "FAIL": font_color_red,
        "ERROR": font_color_red,
        "INCOMPLETE": font_color_orange,
    }
    return colors[status](status if text is None else text)


def get_supported_languages_str() -> str:
    """Generate a user-friendly string listing all supported programming languages.

    The function groups language names/aliases by their file extension and
    formats them as (alias1 | alias2 | ...) for each extension group.

    Returns:
        str: A formatted string showing supported languages grouped by extension,
            prefixed with "Current supported languages: ".
    """
    lang_group = defaultdict(list)
    for lang, group in LANG_EXTENSION.items():
        lang_group[group].append(lang)

    return "Current supported languages: " + " ".join(f"({' | '.join(aliases)})" for aliases in lang_group.values())


def get_url(year: int, day: int) -> str:
    """Construct the URL for a specific Advent of Code challenge.

    This function generates a URL based on the provided year and day parameters, allowing users to
    easily access the corresponding challenge page. The URL is formatted to point to the specific
    challenge for the given year and day.

    Args:
        year (int): The year of the Advent of Code challenge.
        day (int): The day of the Advent of Code challenge.

    Returns:
        str: The constructed URL for the specified challenge.
    """
    return f"https://adventofcode.com/{year}/day/{day}"


def get_response(url: str, data: dict | None = None) -> requests.Response:
    """Fetch the HTTP response from the specified URL.

    Send GET or POST requests using the session cookie for authentication, spacing request
    starts by at least one second within this process. Report unsuccessful responses and exit.

    Args:
        url (str): The URL to send the GET request to.
        data (dict, optional): Form data for a POST request. With no data, send a GET request.

    Returns:
        requests.Response: The HTTP response object from the request.

    Raises:
        SystemExit: If the response status code is not 200 OK.
    """
    if _request_times:
        delay = REQUEST_INTERVAL - (perf_counter() - _request_times[-1])
        if delay > 0:
            sleep(delay)

    _request_times.append(perf_counter())
    response = (
        requests.get(
            url,
            cookies={"session": os.getenv("AOC_COOKIE", "")},
            timeout=REQUESTS_TIMEOUT,
        )
        if data is None
        else requests.post(
            url,
            cookies={"session": os.getenv("AOC_COOKIE", "")},
            data=data,
            timeout=REQUESTS_TIMEOUT,
        )
    )

    if response.status_code != HTTPStatus.OK:
        print(
            font_color_red("ERROR:"),
            f"Querying the url {url} resulted in status code {response.status_code} with the",
            f"following text: {response.text}",
        )
        sys.exit(1)

    return response


def get_html(year: int, day: int) -> str:
    """Retrieve the HTML content for a specific Advent of Code challenge.

    This function constructs the URL for the given year and day, then fetches the corresponding
    HTML content by making an HTTP request. It returns the text of the response, allowing users
    to access the challenge details.

    Args:
        year (int): The year of the Advent of Code challenge.
        day (int): The day of the Advent of Code challenge.

    Returns:
        str: The HTML content of the specified challenge page.
    """
    return get_response(get_url(year, day)).text


def get_input(year: int, day: int) -> str:
    """Retrieve the input data for a specific Advent of Code challenge.

    This function constructs the URL for the given year and day, then fetches the input data by
    making an HTTP request to the appropriate endpoint. It returns the text of the response,
    providing access to the challenge input.

    Args:
        year (int): The year of the Advent of Code challenge.
        day (int): The day of the Advent of Code challenge.

    Returns:
        str: The input data for the specified challenge.
    """
    return get_response(f"{get_url(year, day)}/input").text


def submit_answer(year: int, day: int, task: int, answer: str) -> int:
    """Submit an answer for a specific task of a given day in a specified year.

    This function sends the provided answer to the Advent of Code server for the specified  year,
    day, and task level, and checks if the response indicates that the answer is correct.

    Args:
        year (int): The year of the Advent of Code event.
        day (int): The day of the challenge within the specified year.
        task (int): The task level for which the answer is being submitted.
        answer (str): The answer to be submitted.

    Returns:
        int: 0 if the answer is wrong, 1 if the answer is correct and -1 if the problem was already
            solved.

    Raises:
        SystemExit: If the server returns another submission response.
    """
    response = get_response(
        f"{get_url(year, day)}/answer",
        data={"level": task, "answer": answer},
    ).text

    if "That's the right answer!" in response:
        return 1
    if "That's not the right answer" in response:
        return 0
    if "Both parts of this puzzle are complete!" in response or (
        "The first half of this puzzle is complete!" in response and task == 1
    ):
        return -1
    if "You don't seem to be solving the right level" in response:
        puzzle = bs4.BeautifulSoup(get_html(year, day), "html.parser")
        answers = [p for p in puzzle.find_all("p") if p.get_text(strip=True).startswith("Your puzzle answer was")]
        if len(answers) >= task:
            return -1

    article = bs4.BeautifulSoup(response, "html.parser").find("article")
    detail = article.get_text(" ", strip=True) if article else "Unrecognized response from Advent of Code."
    message = f"Submission failed: {detail}"
    raise SystemExit(message)


# Simplification of https://github.com/dlon/html2markdown/blob/master/html2markdown.py
def _markdown_delimiters(tag: bs4.element.Tag) -> tuple[str, str]:
    """Choose Markdown delimiters for an inline or heading tag.

    Args:
        tag: The HTML tag whose children have already been converted.

    Returns:
        The text to insert before and after the tag's contents.

    Raises:
        ValueError: If the tag has no supported Markdown representation.
    """
    match tag.name:
        case "h2":
            delimiters = "# ", "\n"

        case "p" | "br":
            delimiters = "\n", ""

        case "em":
            delimiters = "**", "**"

        case "s":
            delimiters = "~~", "~~"

        case "li":
            delimiters = "    - ", ""

        case "code":
            delimiters = ("```\n", "```") if "\n" in tag.text else ("`", "`")

        case _:
            error_msg = (
                font_color_red("ERROR:")
                + f" Missing condition for tag: {tag}. "
                + font_color_blue("Please report this in the repo: ")
                + font_color_orange(REPO_URL)
            )
            raise ValueError(error_msg)
    return delimiters


def _convert_html_span(tag: bs4.element.Tag, footnotes: list[str]) -> None:
    """Convert an annotated or styled span, collecting footnotes in traversal order.

    Args:
        tag: The span whose children have already been converted.
        footnotes: The footnotes accumulated during the conversion.

    Raises:
        ValueError: If the span has neither a title nor a supported class.
    """
    if tag.has_attr("title"):
        footnotes.append(f"[^{len(footnotes) + 1}]: [{tag.text}] {tag['title']}")
        tag.insert_after(f"[^{len(footnotes)}]")

    elif tag.has_attr("class") and "quiet" in tag["class"]:
        tag.insert_before("*")
        tag.insert_after("*")

    elif tag.has_attr("class") and "day-success" in tag["class"]:
        tag.insert_before("**")
        tag.insert_after("**")

    elif tag.has_attr("class") and any(name in tag["class"] for name in ("share", "share-content")):
        pass

    else:
        error_msg = (
            font_color_red("ERROR:")
            + f" Missing condition for tag: {tag}. "
            + font_color_blue("Please report this in the repo: ")
            + font_color_orange(REPO_URL)
        )
        raise ValueError(error_msg)
    tag.unwrap()


def _html_tags_to_markdown(tag: bs4.element.Tag, footnotes: list[str]) -> None:
    """Convert a tag's children before replacing the tag's own formatting.

    Args:
        tag: The HTML tag to modify in place.
        footnotes: The footnotes accumulated during the conversion.

    Raises:
        ValueError: If an unsupported tag or span is encountered.
    """
    for child in tag.find_all(recursive=False):
        _html_tags_to_markdown(child, footnotes)

    match tag.name:
        case "a":
            tag.insert_before("[")
            tag.insert_after(f"]({tag['href']})")
            tag.unwrap()

        case "span":
            _convert_html_span(tag, footnotes)

        case "ul":
            tag.contents = tag.contents[1:-1]
            tag.unwrap()

        case "pre":
            tag.unwrap()

        case "article":
            pass

        case _:
            prefix, suffix = _markdown_delimiters(tag)
            tag.insert_before(prefix)
            if suffix:
                tag.insert_after(suffix)
            tag.unwrap()


def convert_html_to_markdown(tag: bs4.element.Tag) -> str:
    """Convert an HTML tag and its children into Markdown format.

    This function processes an HTML structure, transforming specific HTML elements into their
    corresponding Markdown representations while handling footnotes. It returns the converted
    Markdown text, including any footnotes generated during the conversion.

    Args:
        tag (bs4.element.Tag): The root HTML tag to be converted to Markdown.

    Returns:
        str: The Markdown representation of the HTML content, including footnotes if present.

    Raises:
        ValueError: If an unsupported HTML tag is encountered during conversion.
    """
    footnotes: list[str] = []
    _html_tags_to_markdown(tag, footnotes)
    content = tag.text
    if footnotes:
        content += "\n" + "\n\n".join(footnotes) + "\n"
    return content


def get_markdown(year: int, day: int, *, puzzle: bs4.BeautifulSoup | None = None) -> list[str]:
    """Retrieve and converts the articles of a specific Advent of Code challenge to Markdown.

    This function fetches the HTML content for the given year and day, parses it to extract the
    articles, and converts each article into Markdown format. It returns a list of Markdown
    strings representing the articles.

    Args:
        year (int): The year of the Advent of Code challenge.
        day (int): The day of the Advent of Code challenge.
        puzzle: An already fetched puzzle page, if available.

    Returns:
        list[str]: A list of Markdown representations of the articles.
    """
    soup = bs4.BeautifulSoup(get_html(year, day), features="html.parser") if puzzle is None else puzzle
    if soup.body is None or soup.body.main is None:
        return []

    articles = soup.body.main.find_all("article", recursive=False)
    return [convert_html_to_markdown(article) for article in articles]


def create(args: argparse.Namespace) -> None:
    """Create one or more Advent of Code days in the requested order.

    Process each distinct day once and stop if a day cannot be created.

    Args:
        args: The year, day numbers, language, template path, and description refresh option.
    """
    days = [args.day] if isinstance(args.day, int) else args.day
    for day in dict.fromkeys(days):
        day_args = argparse.Namespace(**vars(args))
        day_args.day = day
        print(f"Creating AOC y{args.year}/d{day}...", flush=True)
        _create_day(day_args)
        print(font_color_green(f"Done! Created AOC y{args.year}/d{day}."), flush=True)


def _update_descriptions(args: argparse.Namespace, task_dirs: list[Path], descriptions: list[Path]) -> bool:
    """Fetch missing descriptions or check for an unlocked part two.

    Args:
        args: The selected year, day, and optional refresh flag.
        task_dirs: The part-one and part-two directories.
        descriptions: The paths to their corresponding descriptions.

    Returns:
        Whether the puzzle has a final-star button or a saved completion message.

    Raises:
        SystemExit: If a requested puzzle page contains no articles.
    """
    refresh = getattr(args, "refresh", False)
    part_one_exists = any((task_dirs[0] / f"main.{extension}").is_file() for extension in set(LANG_EXTENSION.values()))
    needs_page = (
        refresh
        or not descriptions[0].is_file()
        or (not descriptions[1].is_file() and (task_dirs[1].is_dir() or part_one_exists))
    )
    final_star = (task_dirs[1] / "completion.md").is_file()
    if needs_page:
        puzzle = bs4.BeautifulSoup(get_html(args.year, args.day), "html.parser")
        final_star = final_star or _has_final_star_button(puzzle)
        mds = get_markdown(args.year, args.day, puzzle=puzzle)
        if not mds:
            print(font_color_red("ERROR:"), "No puzzle articles found. Check the year, day and AOC_COOKIE.")
            sys.exit(1)
        for description, md in zip(descriptions, mds, strict=False):
            if refresh or not description.exists():
                description.parent.mkdir(parents=True, exist_ok=True)
                with description.open("w" if refresh else "x", encoding="utf-8", newline="\n") as file:
                    file.write(md)
    return final_star


def _read_solution_template(args: argparse.Namespace) -> str:
    """Read the selected template and fill its year, day, and C++ standard.

    Args:
        args: The selected year, day, language, and optional template path.

    Returns:
        The template with placeholders replaced, except for the task number.

    Raises:
        FileNotFoundError: If the selected template does not exist.
    """
    if not args.template:
        args.template = f"templates/template.{LANG_EXTENSION[args.lang]}"

    with Path(args.template).open(encoding="utf-8") as f:
        template_content = f.read().replace("`copyright_year`", str(dt.datetime.now(tz=dt.UTC).year))
        template_content = template_content.replace("`year`", str(args.year))
        template_content = template_content.replace("`day`", str(args.day))
        if LANG_EXTENSION[args.lang] == "cpp":
            standard = args.lang.removeprefix("cpp").removeprefix("c++")
            label = f"// Compatible with C++{standard}\n" if standard else ""
            marker = "// `cpp_standard`\n"
            if marker in template_content:
                template_content = template_content.replace(marker, label)
            elif label:
                template_content = label + template_content
    return template_content


def _create_day(args: argparse.Namespace) -> None:
    """Create task directories and files for a specific Advent of Code challenge.

    Reuse existing descriptions and input; check for missing or explicitly refreshed descriptions.
    Final-star buttons automatically save their completion message without coding scaffolding.

    Args:
        args (argparse.Namespace): The command-line arguments containing the year, day, and
            optional template file path.

    Raises:
        FileNotFoundError: If the specified template file does not exist.
        SystemExit: If the language is unsupported, articles are missing, or capture fails.
    """
    if args.lang not in LANG_EXTENSION:
        print(
            font_color_red("ERROR:"),
            "Sorry, but that language is not supported yet.",
            get_supported_languages_str(),
        )
        print("For more information please run with the", font_color_blue("--help"), "flag.")
        sys.exit(1)

    template_content = _read_solution_template(args)

    day_dir = Path(DAY_PATH.format(year=args.year, day=args.day))
    task_dirs = [Path(TASK_PATH.format(year=args.year, day=args.day, task=i)) for i in (1, 2)]
    descriptions = [task_dir / "description.md" for task_dir in task_dirs]
    final_star = _update_descriptions(args, task_dirs, descriptions)

    input_path = day_dir / "task.in"
    if not input_path.exists():
        input_data = get_input(args.year, args.day)
        day_dir.mkdir(parents=True, exist_ok=True)
        with input_path.open("x", encoding="utf-8", newline="\n") as file:
            file.write(input_data)

    for i, (task_dir, description) in enumerate(zip(task_dirs, descriptions, strict=True), start=1):
        if not description.is_file():
            continue
        task_dir.mkdir(parents=True, exist_ok=True)

        if i == FINAL_STAR_TASK and final_star:
            if not (task_dir / "completion.md").exists():
                print("Part two is a final-star button; capturing its completion message...", flush=True)
                _submit_final_star(args.year, args.day)
            continue

        code_content = template_content.replace("`task`", str(i))
        if not (py_file := task_dir / f"main.{LANG_EXTENSION[args.lang]}").exists():
            with py_file.open("w", encoding="utf-8", newline="\n") as f:
                f.write(code_content)

        test_dir = Path(TESTS_PATH.format(year=args.year, day=args.day, task=i))
        test_dir.mkdir(parents=True, exist_ok=True)
        (test_dir / "01.in").touch()
        (test_dir / "01.out").touch()

        with (task_dir.parent / f"task{i}.out").open("a", encoding="utf-8", newline="\n"):
            pass


def _has_final_star_button(puzzle: bs4.BeautifulSoup) -> bool:
    """Check whether a puzzle page contains the final-star submission button.

    Match its hidden part-two and answer fields rather than assuming a final day by year.

    Args:
        puzzle: The parsed Advent of Code puzzle page.

    Returns:
        Whether the page has a final-star POST form.
    """
    return bool(
        puzzle.select_one(
            'main > form[method="post"]:has(input[type="hidden"][name="level"][value="2"])'
            ':has(input[type="hidden"][name="answer"][value="0"])'
        )
    )


def _submit_final_star(year: int, day: int) -> None:
    """Press the final-star button and save its response as Markdown.

    Skip the request if a completion file already exists and report unsuccessful server responses.

    Args:
        year: The event year.
        day: The final day.

    Raises:
        SystemExit: If the final-star button does not return a completion message.
    """
    task_dir = Path(TASK_PATH.format(year=year, day=day, task=2))
    output = task_dir / "completion.md"
    if output.exists():
        print("Existing completion file was not overwritten:", output)
        return

    response = get_response(f"{get_url(year, day)}/answer", data={"level": 2, "answer": "0"})
    article = bs4.BeautifulSoup(response.text, "html.parser").select_one("main > article")
    if article is None or "Congratulations!" not in article.get_text():
        detail = article.get_text(" ", strip=True) if article else "Unrecognized response from Advent of Code."
        message = f"Final-star submission failed: {detail}"
        raise SystemExit(message)

    content = "# Completion\n\n" + convert_html_to_markdown(article).lstrip()
    task_dir.mkdir(parents=True, exist_ok=True)
    with output.open("x", encoding="utf-8", newline="\n") as file:
        file.write(content)
    print("Saved completion message:", output)


def completion(args: argparse.Namespace) -> None:
    """Save the final-star completion message for an already completed puzzle.

    Replay the completed final-day button without changing solution or answer files.

    Args:
        args: The year and final day to capture.

    Raises:
        SystemExit: If the puzzle is incomplete, the response is unexpected, or the file exists.
    """
    output = Path(TASK_PATH.format(year=args.year, day=args.day, task=2)) / "completion.md"
    if output.exists():
        message = f"Completion file already exists: {output}"
        raise SystemExit(message)

    puzzle = bs4.BeautifulSoup(get_html(args.year, args.day), "html.parser")
    success = puzzle.select_one("main > p.day-success")
    if (
        success is None
        or "Both parts of this puzzle are complete!" not in success.get_text()
        or not _has_final_star_button(puzzle)
    ):
        message = "This puzzle is not complete or does not have a final-star button; nothing was submitted."
        raise SystemExit(message)
    _submit_final_star(args.year, args.day)


def completion_cli(subparsers: argparse._SubParsersAction) -> None:
    """Configure the final-star completion capture command.

    Args:
        subparsers: The application's subcommand parser collection.
    """
    parser = subparsers.add_parser(
        "completion",
        help="Save the final-star message for an already completed puzzle.",
    )
    parser.add_argument("-y", "--year", type=int, required=True, help="Year of the completed event.")
    parser.add_argument("-d", "--day", type=int, required=True, help="Final day of the completed event.")


def create_cli(subparsers: argparse._SubParsersAction) -> None:
    """Set up the command-line interface for the 'create' command.

    This function configures the argument parser for the 'create' command, allowing users to
    specify the year, days, and an optional template file when deploying the project. It ensures
    that the necessary arguments are available for the command's execution.

    Args:
        subparsers (argparse._SubParsersAction): The subparsers action object to which the
            'create' command parser will be added.
    """
    parser: argparse.ArgumentParser = subparsers.add_parser(
        "create",
        help="Create a new Advent of Code challenge setup.",
    )
    parser.add_argument(
        "-l",
        "--lang",
        "--language",
        type=str,
        default="py",
        help="The language of the solution you want to create. Defaults to python. " + get_supported_languages_str(),
    )
    parser.add_argument(
        "-y",
        "--year",
        type=int,
        default=dt.datetime.now(tz=dt.UTC).year,
        help="The year of the Advent of Code challenge (e.g., 2024). Defaults to the current year.",
    )
    parser.add_argument(
        "-d",
        "--day",
        type=int,
        nargs="+",
        action="extend",
        required=True,
        help="One or more days to create (e.g., -d 1 2 3). Repeated days are created only once.",
    )
    parser.add_argument(
        "-t",
        "--template",
        default=None,
        help=(
            "Specify an optional template file to use as the starting solution to the challenge. "
            "If not provided, the bundled template for the selected language will be used."
        ),
    )
    parser.add_argument(
        "--refresh",
        action="store_true",
        help="Fetch puzzle descriptions again, for example after unlocking part two; keep the existing input.",
    )


def maketests(args: argparse.Namespace) -> None:
    """Create input and output test files for a specific task.

    This function generates a directory for test files based on the specified year, day, and task,
    and creates input and output files for a given number of tests. It ensures that the necessary
    files are created if they do not already exist.

    Args:
        args (argparse.Namespace): The command-line arguments containing the year, day, task, and
            number of tests to create.
    """
    tests_dir = Path(TESTS_PATH.format(year=args.year, day=args.day, task=args.task))
    tests_dir.mkdir(exist_ok=True, parents=True)

    for i in range(1, args.number + 1):
        if not (test_in := tests_dir / f"{i:02}.in").exists():
            test_in.touch()

        if not (test_out := tests_dir / f"{i:02}.out").exists():
            test_out.touch()


def maketests_cli(subparsers: argparse._SubParsersAction) -> None:
    """Set up the command-line interface for the 'maketests' command.

    This function configures the argument parser for the 'maketests' command, allowing users to
    specify the year, day, task, and number of test files to create. It ensures that the necessary
    arguments are available for the command's execution.

    Args:
        subparsers (argparse._SubParsersAction): The subparsers action object to which the
            'maketests' command parser will be added.
    """
    parser: argparse.ArgumentParser = subparsers.add_parser(
        "maketests",
        help="Create test files for one Advent of Code challenge.",
    )
    parser.add_argument(
        "-y",
        "--year",
        type=int,
        default=dt.datetime.now(tz=dt.UTC).year,
        help="The year of the Advent of Code challenge (e.g., 2024). Defaults to the current year.",
    )
    parser.add_argument(
        "-d",
        "--day",
        type=int,
        required=True,
        help="The day of the Advent of Code challenge (e.g., 13). This option is required.",
    )
    parser.add_argument(
        "-t",
        "--task",
        type=int,
        required=True,
        help="The task number for which to create test files. This option is required.",
    )
    parser.add_argument(
        "-n",
        "--number",
        type=int,
        required=True,
        help="The number of test files to create. This option is required.",
    )


class BatchProgress:
    """Display transient batch progress without adding cursor controls to redirected output."""

    def __init__(self, verbosity: int) -> None:
        """Initialize progress on the original output stream.

        Args:
            verbosity: The batch output level.
        """
        self.stream = sys.stdout
        self.verbosity = verbosity
        self.enabled = self.stream.isatty() and os.environ.get("TERM") != "dumb"
        self.line_count = 0
        self.heading = ""
        self.detail = "Preparing input tests..."
        self.test_index = 0
        self.test_total = 0

    def begin(self, label: str, index: int, total: int) -> None:
        """Show which solution is running.

        Args:
            label: The year, day, task and language.
            index: The current solution number.
            total: The number of selected solutions.
        """
        self.heading = f"Running {label} ({index}/{total})"
        if self.verbosity:
            print(font_color_blue(self.heading), file=self.stream, flush=True)
        self.refresh()

    def start_tests(self, total: int) -> None:
        """Set the number of input cases, including the personal input when available.

        Args:
            total: The number of planned input checks.
        """
        self.test_total = total
        self.detail = f"Preparing input tests (0/{total})"
        self.refresh()

    def start_test(self, path: Path) -> None:
        """Advance progress to the next input file.

        Args:
            path: The input being checked.
        """
        self.test_index += 1
        self.detail = f"Running test {self.test_index}/{self.test_total}: {path.name}"
        self.refresh()

    def stage(self, message: str) -> None:
        """Show whether the current case is compiling or executing.

        Args:
            message: The current execution phase.
        """
        if self.verbosity >= BATCH_FULL_VERBOSITY:
            print(font_color_blue(f"  {message}"), file=self.stream, flush=True)

        else:
            self.refresh(f"{self.detail} - {message}")

    def refresh(self, detail: str | None = None) -> None:
        """Replace transient rows, or emit live details in full-verbosity mode.

        Args:
            detail: An optional phase-specific detail line.
        """
        text = self.detail if detail is None else detail
        if self.verbosity >= BATCH_FULL_VERBOSITY:
            print(font_color_blue(text), file=self.stream, flush=True)

        elif self.enabled:
            self.clear()
            lines = [self.heading, text] if self.verbosity == 0 else [text]
            width = max(shutil.get_terminal_size().columns - 1, 1)
            for line in lines:
                self.stream.write(f"\r\x1b[2K{font_color_blue(line[:width])}\n")

            self.line_count = len(lines)
            self.stream.flush()

    def clear(self) -> None:
        """Erase the transient rows and leave the cursor ready for permanent output."""
        if self.line_count:
            self.stream.write(f"\x1b[{self.line_count}A")
            for _ in range(self.line_count):
                self.stream.write("\r\x1b[2K\x1b[1B")

            self.stream.write(f"\x1b[{self.line_count}A\r")
            self.stream.flush()
            self.line_count = 0


def report_execution_stage(progress: BatchProgress | None, message: str) -> None:
    """Update live execution progress and flush output before starting a subprocess.

    Args:
        progress: Optional batch progress.
        message: The current compilation or execution phase.
    """
    if progress is not None:
        progress.stage(message)
    sys.stdout.flush()
    sys.stderr.flush()


def _initialize_batch_worker(cancel_event: Event) -> None:
    """Configure a worker to respond to parent-controlled cancellation.

    Args:
        cancel_event: The event shared by the batch parent and workers.
    """
    global _batch_cancel_event  # noqa: PLW0603
    _batch_cancel_event = cancel_event
    signal.signal(signal.SIGINT, signal.SIG_IGN)


def _stop_batch_process(process: subprocess.Popen[bytes]) -> None:
    """Stop a batch subprocess and its process group, then collect its output.

    Args:
        process: The subprocess started by this worker.
    """
    try:
        if os.name == "nt":
            process.send_signal(signal.CTRL_BREAK_EVENT)
        else:
            os.killpg(process.pid, signal.SIGTERM)  # type: ignore[attr-defined]
    except OSError:
        process.terminate()

    try:
        process.communicate(timeout=1)
    except subprocess.TimeoutExpired:
        if os.name == "nt":
            process.kill()
        else:
            with suppress(ProcessLookupError):
                os.killpg(process.pid, signal.SIGKILL)  # type: ignore[attr-defined]
        process.communicate()


def _run_batch_process(
    command: list[str], stdin: BinaryIO | None, env: dict[str, str] | None, *, capture: bool
) -> bytes:
    """Run a batch child while watching for a cancellation request.

    Args:
        command: The executable and its arguments.
        stdin: An input file, or None to inherit standard input.
        env: The child environment, or None to inherit it.
        capture: Whether to capture standard output instead of sending it to standard error.

    Returns:
        Captured standard output, or empty bytes when output is not captured.

    Raises:
        InterruptedError: If the parent requests cancellation.
        OSError: If the child process cannot be started.
        subprocess.CalledProcessError: If the child exits unsuccessfully.
    """
    assert _batch_cancel_event is not None
    message = "Batch execution interrupted."
    if _batch_cancel_event.is_set():
        raise InterruptedError(message)

    options = {"creationflags": subprocess.CREATE_NEW_PROCESS_GROUP} if os.name == "nt" else {"start_new_session": True}
    with subprocess.Popen[bytes](
        command,
        stdin=stdin,
        stdout=subprocess.PIPE if capture else sys.stderr,
        stderr=sys.stderr,
        env=env,
        text=False,
        **options,
    ) as running_process:
        process = cast("subprocess.Popen[bytes]", running_process)
        while True:
            if _batch_cancel_event.is_set():
                _stop_batch_process(process)
                raise InterruptedError(message)
            try:
                output, _ = process.communicate(timeout=0.1)
                break
            except subprocess.TimeoutExpired:
                continue
        if process.returncode:
            raise subprocess.CalledProcessError(process.returncode, command, output=output)
        return output or b""


def _execute_solution(
    command: list[str],
    inp: Path,
    env: dict[str, str] | None,
    *,
    stream_output: bool,
    on_ready: Callable[[], None] | None = None,
) -> bytes:
    """Run a solution with the selected input and either stream or capture its output."""
    if on_ready is not None:
        on_ready()
    with inp.open("rb") as in_file:
        if _batch_cancel_event is not None and not stream_output:
            return _run_batch_process(command, in_file, env, capture=True).rstrip()
        if stream_output:
            stream_env = {**(env if env is not None else os.environ), "PYTHONUNBUFFERED": "1"}
            subprocess.run(command, stdin=in_file, check=True, env=stream_env)  # noqa: S603
            return b""
        return subprocess.check_output(  # noqa: S603 - Run the user-selected local solution.
            command, stdin=in_file, stderr=sys.stderr, env=env
        ).rstrip()


def _build_solution(
    command: list[str], output: Path, env: dict[str, str] | None, progress: BatchProgress | None, message: str
) -> None:
    """Compile a solution unless its private build already exists.

    Args:
        command: The compiler invocation.
        output: The expected build artifact.
        env: The compiler environment, or None to inherit it.
        progress: Optional live batch progress.
        message: The compilation progress message.

    Raises:
        OSError: If the compiler cannot be executed.
        subprocess.CalledProcessError: If compilation fails.
    """
    if not output.is_file():
        if progress is None:
            print(f"  {message}...", flush=True)
        else:
            report_execution_stage(progress, message)
        try:
            if _batch_cancel_event is not None:
                _run_batch_process(command, None, env, capture=False)
            else:
                subprocess.run(  # noqa: S603 - Use the local toolchain with an explicit argument list.
                    command, check=True, stdout=sys.stderr, stderr=sys.stderr, env=env
                )
        except OSError, subprocess.CalledProcessError:
            output.unlink(missing_ok=True)
            if progress is None:
                print(font_color_red("  Compilation failed."), flush=True)
            else:
                report_execution_stage(progress, "Compilation failed.")
            raise
        if progress is None:
            print(font_color_green("  Compilation complete."), flush=True)
        else:
            report_execution_stage(progress, "Compilation complete.")


def get_code_output(  # noqa: PLR0913
    sol_file: Path,
    inp: Path,
    lang: str,
    progress: BatchProgress | None = None,
    *,
    stream_output: bool = False,
    build_dir: Path | None = None,
    on_ready: Callable[[], None] | None = None,
) -> bytes:
    """Build and execute a solution, capturing or streaming its standard output.

    Args:
        sol_file: The source file to execute.
        inp: The file to use as standard input.
        lang: A supported language alias, including an optional C++ standard.
        progress: Optional live batch progress.
        stream_output: Display output directly instead of capturing it.
        build_dir: Optional private directory for reusing a compiled solution within one test run.
        on_ready: Optional callback invoked immediately before executing the solution.

    Returns:
        The solution output with trailing whitespace removed, or empty bytes when streaming.

    Raises:
        FileNotFoundError: If a source file, input file, or toolchain is missing.
        subprocess.CalledProcessError: If compilation or execution fails.
        ValueError: If the language is unsupported.
    """
    sol_file = sol_file.resolve()
    extension = LANG_EXTENSION.get(lang)
    if extension is None:
        message = f"Unsupported language: {lang}"
        raise ValueError(message)

    if extension == "py":
        report_execution_stage(progress, f"Running {sol_file.name} with Python")
        return _execute_solution(
            [sys.executable, "-B", str(sol_file)],
            inp,
            {**os.environ, "PYTHONIOENCODING": "utf-8"},
            stream_output=stream_output,
            on_ready=on_ready,
        )

    tool = {"c": "gcc", "cpp": "g++", "go": "go", "cs": "dotnet"}[extension]
    compiler = shutil.which(tool)
    if compiler is None:
        message = f"Cannot run {lang}: install {tool} and make sure it is on PATH."
        if extension == "cs":
            message += " C# file-based apps require .NET SDK 10 or newer."
        raise FileNotFoundError(message)

    directory = TemporaryDirectory(prefix="aoc-") if build_dir is None else nullcontext(str(build_dir))
    with directory as directory_name:
        executable = Path(directory_name) / ("solution.exe" if os.name == "nt" else "solution")
        command = [str(executable)]
        build_output = executable
        build_env = None
        if extension == "cpp":
            standard = lang.removeprefix("cpp").removeprefix("c++")
            flags = [f"-std=c++{standard}"] if standard else []
            if sys.platform == "win32":
                flags.append("-Wl,--stack,268435456")

            elif sys.platform.startswith("linux"):
                flags.append("-Wl,-z,stack-size=268435456")

            build_command = [compiler, *flags, "-O2", str(sol_file), "-o", str(executable)]

        elif extension == "c":
            build_command = [compiler, "-std=c17", "-O2", str(sol_file), "-o", str(executable), "-lm"]

        elif extension == "go":
            build_command = [compiler, "build", "-o", str(executable), str(sol_file)]

        else:
            build_env = {**os.environ, "DOTNET_NOLOGO": "true"}
            build_command = [
                compiler,
                "build",
                str(sol_file),
                "--configuration",
                "Release",
                "--output",
                directory_name,
                "--nologo",
                "--verbosity",
                "quiet",
                "-p:AssemblyName=aoc_solution",
                f"-p:BaseIntermediateOutputPath={Path(directory_name) / 'obj'}{os.sep}",
            ]
            build_output = Path(directory_name) / "aoc_solution.dll"
            command = [compiler, str(build_output)]

        _build_solution(build_command, build_output, build_env, progress, f"Compiling {sol_file.name} with {tool}")
        report_execution_stage(progress, f"Running {sol_file.name} [{lang}]")
        return _execute_solution(command, inp, build_env, stream_output=stream_output, on_ready=on_ready)


def _is_correct_solution(
    args: argparse.Namespace, sol_file: Path, input_file: Path, output_file: Path, failure_files: list[Path]
) -> bool:
    """Run one input case and report whether it matches the expected output.

    Args:
        args: The selected language and optional live progress display.
        sol_file: The source file to execute.
        input_file: The input case to run.
        output_file: The expected output file.
        failure_files: Paths to extend when execution or comparison fails.

    Returns:
        Whether the normalized output matches the stored expectation.

    Raises:
        OSError: If a file or toolchain cannot be accessed.
        subprocess.CalledProcessError: If compilation or execution fails.
    """
    progress: BatchProgress | None = getattr(args, "progress", None)
    if progress is not None:
        progress.start_test(input_file)

    live_prefix = progress is None or progress.verbosity < BATCH_FULL_VERBOSITY
    on_ready = (lambda: print(f"  - {input_file.name:<8}", end=" ", flush=True)) if live_prefix else None

    try:
        ans = get_code_output(
            sol_file, input_file, args.lang, progress, build_dir=getattr(args, "build_dir", None), on_ready=on_ready
        )
        with output_file.open("rb") as out_file:
            sol = out_file.read().rstrip()

    except OSError, subprocess.CalledProcessError:
        failure_files.extend((input_file, output_file))
        raise

    if not live_prefix:
        print(f"  - {input_file.name:<8}", end=" ", flush=True)

    if ans.replace(b"\r\n", b"\n") == sol.replace(b"\r\n", b"\n"):
        print(font_color_green("OK"))
        return True

    failure_files.extend((input_file, output_file))
    print(
        font_color_red("FAIL")
        + " ["
        + font_color_orange(f"found={ans.decode('utf-8', errors='replace')}")
        + " ; "
        + font_color_blue(f"expected={sol.decode('utf-8', errors='replace')}")
        + "]",
    )
    return False


def _run_sample_tests(
    args: argparse.Namespace, sol_file: Path, sample_inputs: list[Path], failure_files: list[Path]
) -> int:
    """Run sample cases, stopping at the first failure unless requested otherwise.

    Args:
        args: The language, progress and continue-on-failure options.
        sol_file: The source file to execute.
        sample_inputs: The ordered sample input paths.
        failure_files: Paths to extend when a case fails.

    Returns:
        The number of failed sample comparisons.
    """
    failed_testcases = 0
    for inp in sample_inputs:
        if not _is_correct_solution(args, sol_file, inp, inp.with_suffix(".out"), failure_files):
            failed_testcases += 1
            if not args.continue_on_failure:
                break
    return failed_testcases


def _generate_answer(args: argparse.Namespace, sol_file: Path, day_dir: Path) -> None:
    """Save and copy the personal answer, optionally submitting it.

    Args:
        args: The selected challenge, language, progress and submission options.
        sol_file: The source file to execute.
        day_dir: The directory containing the personal input and answer files.

    Raises:
        SystemExit: If submission is declined or Advent of Code rejects the answer.
    """
    progress: BatchProgress | None = getattr(args, "progress", None)
    if progress is not None:
        progress.start_test(day_dir / "task.in")

    ans_decoded = get_code_output(
        sol_file, day_dir / "task.in", args.lang, progress, build_dir=getattr(args, "build_dir", None)
    ).decode("utf-8")
    with Path(day_dir / f"task{args.task}.out").open("w", encoding="utf-8", newline="\n") as f:
        f.write(ans_decoded)
        f.write("\n")

    print("Answer:", ("\n" if "\n" in ans_decoded else " "), font_color_blue(ans_decoded), sep="")
    pyperclip.copy(ans_decoded)

    if args.submit:
        if ans_decoded and len(ans_decoded.splitlines()) == 1 and ans_decoded[0].isspace():
            try:
                confirmation = input("Warning: answer has leading whitespace. Submit anyway? [y/N]: ")

            except EOFError:
                confirmation = ""

            if confirmation.strip().lower() not in ("y", "yes"):
                print("Answer not submitted.")
                sys.exit(1)

        match submit_answer(args.year, args.day, args.task, ans_decoded):
            case 1:
                print(font_color_green("Task solved!"))

            case 0:
                print(font_color_red("Wrong answer!"))
                sys.exit(1)

            case -1:
                print(font_color_orange("This task was already solved!"))


def _run_debug_tests(args: argparse.Namespace, sol_file: Path, sample_inputs: list[Path], day_dir: Path) -> str:
    """Stream each input case without comparing, saving, or submitting output.

    Args:
        args: The selected challenge, language, progress and submission options.
        sol_file: The source file to execute.
        sample_inputs: List of sample input files to test.
        day_dir: The directory containing the personal input and answer files.

    Returns:
        A string indicating the result of the debug tests: "OK" if all tests ran, or "INCOMPLETE"
            if no samples were found.

    Raises:
        OSError: If there is an error accessing the input files.
        subprocess.CalledProcessError: If the solution script fails to execute.
    """
    print("Debug mode: output is not compared, saved, or submitted.", flush=True)
    if not sample_inputs:
        print(font_color_orange("No sample input files found."), flush=True)

    inputs = [*sample_inputs, day_dir / "task.in"]
    failed = False
    for inp in inputs:
        print(font_color_blue(f"\n--- {inp.name} ({inp.parent}) ---"), flush=True)
        try:
            get_code_output(sol_file, inp, args.lang, stream_output=True, build_dir=getattr(args, "build_dir", None))

        except (OSError, subprocess.CalledProcessError) as error:
            failed = True
            print(font_color_red("ERROR:"), str(error), file=sys.stderr, flush=True)

    if failed:
        sys.exit(1)
    return "OK" if sample_inputs else "INCOMPLETE"


def _try_submit_final_star(args: argparse.Namespace, sol_file: Path) -> bool:
    """Submit a final-star button when part-two submission is requested.

    Ordinary tasks continue through the usual solution and sample checks.

    Args:
        args: The selected challenge and submission options.
        sol_file: The normal solution file for the selected language.

    Returns:
        Whether a final-star button was submitted.

    Raises:
        SystemExit: If neither a final-star button nor a solution is available.
    """
    if not args.submit or args.task != FINAL_STAR_TASK:
        return False
    puzzle = bs4.BeautifulSoup(get_html(args.year, args.day), "html.parser")
    if _has_final_star_button(puzzle):
        print(f"Submitting the final star for AOC y{args.year}/d{args.day}/t2...", flush=True)
        _submit_final_star(args.year, args.day)
        return True
    if not sol_file.is_file():
        message = "No solution file or final-star button found. Check that part two is unlocked."
        raise SystemExit(message)
    return False


def _validate_test_options(args: argparse.Namespace) -> bool:
    """Validate test options before running or submitting a solution.

    Args:
        args: The selected language and testing options.

    Returns:
        Whether debug mode is enabled.

    Raises:
        ValueError: If debug mode is combined with answer generation or submission.
        SystemExit: If the selected language is unsupported.
    """
    debug = getattr(args, "debug", False)
    if debug and (args.answer or args.submit):
        message = "--debug cannot be combined with --answer or --submit."
        raise ValueError(message)
    if args.lang not in LANG_EXTENSION:
        print(
            font_color_red("ERROR:"),
            "Sorry, but that language is not supported yet.",
            get_supported_languages_str(),
        )
        print("For more information please run with the", font_color_blue("--help"), "flag.")
        sys.exit(1)
    return debug


def test(args: argparse.Namespace) -> str:
    """Test one solution, reusing a private build for the duration of this run.

    Args:
        args: The selected challenge, language, and testing options.

    Returns:
        The test result reported by the single-task runner.
    """
    if LANG_EXTENSION.get(args.lang) in {"c", "cpp", "go", "cs"} and getattr(args, "build_dir", None) is None:
        with TemporaryDirectory(prefix="aoc-test-") as build_dir:
            local_args = argparse.Namespace(**vars(args))
            local_args.build_dir = Path(build_dir)
            return _test_with_build(local_args)
    return _test_with_build(args)


def _test_with_build(args: argparse.Namespace) -> str:
    """Run tests for a specific Advent of Code task and compare outputs.

    This function executes a series of input tests against a solution file, comparing the actual
    output to the expected output. It reports the results of each test, indicating whether they
    passed or failed, and can optionally solve the task and submit the answer if all tests pass.
    For a final-star button, submission instead saves its completion message without running code.

    Args:
        args (argparse.Namespace): The command-line arguments containing the year, day, task, and
            options for continuing on failure or solving the task.

    Returns:
        OK if all checks pass or the final-star submission succeeds, or INCOMPLETE if samples
            or a stored answer are missing.

    Raises:
        FileNotFoundError: If the input or output test files do not exist.
        subprocess.CalledProcessError: If the solution script fails to execute.
    """
    failure_files: list[Path] = getattr(args, "failure_files", [])
    progress: BatchProgress | None = getattr(args, "progress", None)
    debug = _validate_test_options(args)

    day_dir = Path(DAY_PATH.format(year=args.year, day=args.day)).absolute()
    task_dir = Path(TASK_PATH.format(year=args.year, day=args.day, task=args.task)).absolute()
    tests_dir = Path(TESTS_PATH.format(year=args.year, day=args.day, task=args.task)).absolute()

    sol_file = task_dir / f"main.{LANG_EXTENSION[args.lang]}"
    if _try_submit_final_star(args, sol_file):
        return "OK"
    sample_inputs = sorted(f for f in tests_dir.iterdir() if f.suffix == ".in") if tests_dir.exists() else []
    if debug:
        print(f"Start debugging AOC y{args.year}/d{args.day}/t{args.task}...", flush=True)
        return _run_debug_tests(args, sol_file, sample_inputs, day_dir)

    answer_file = day_dir / f"task{args.task}.out"
    has_stored_answer = answer_file.is_file() and bool(answer_file.read_bytes().strip())
    if progress is not None:
        progress.start_tests(len(sample_inputs) + int(args.answer or args.submit or has_stored_answer))

    no_tests = not sample_inputs
    result = "OK"
    print(f"Start testing AOC y{args.year}/d{args.day}/t{args.task}...", flush=True)
    failed_testcases = _run_sample_tests(args, sol_file, sample_inputs, failure_files)

    if failed_testcases == 0:
        if no_tests:
            print(font_color_orange("No test files found!"))
            failure_files.append(tests_dir)
            result = "INCOMPLETE"

        if args.answer or args.submit:
            _generate_answer(args, sol_file, day_dir)

        elif has_stored_answer:
            if not _is_correct_solution(args, sol_file, day_dir / "task.in", answer_file, failure_files):
                sys.exit(1)

        else:
            result = "INCOMPLETE"
            failure_files.append(day_dir / f"task{args.task}.out")
            print(
                font_color_orange(
                    f"No answer file found for task {args.task}. Skipping solution check.\n"
                    "If you want to solve the task, use the --answer option.",
                )
            )

    else:
        print(
            font_color_red(
                f"{failed_testcases} {'testcase' if failed_testcases == 1 else 'testcases'} failed!",
            ),
        )
        sys.exit(1)

    return result


def find_solutions(args: argparse.Namespace) -> list[argparse.Namespace]:
    """Find existing solution files matching the batch command's filters.

    Args:
        args: Optional year, day, task and language filters from the batch command.

    Returns:
        Single-task test configurations, with answer generation and submission disabled.
    """
    solutions = []
    filters = (args.year, args.day, args.task, LANG_EXTENSION.get(args.lang))
    for source in sorted(Path("year").rglob("main.*")):
        match = re.fullmatch(
            r"(\d{4})/day(\d{2})/task([12])/main\.(\w+)",
            source.relative_to("year").as_posix(),
        )
        if not source.is_file() or match is None:
            continue

        year, day, task, extension = match.groups()
        if extension not in LANG_EXTENSION.values():
            continue

        values = (int(year), int(day), int(task), extension)
        if any(expected is not None and expected != actual for expected, actual in zip(filters, values, strict=True)):
            continue

        solutions.append(
            argparse.Namespace(
                year=int(year),
                day=int(day),
                task=int(task),
                lang=extension if args.lang == "all" else args.lang,
                continue_on_failure=True,
                answer=False,
                submit=False,
            )
        )
    return solutions


def run_batch_solution(solution: argparse.Namespace, verbosity: int, index: int = 1, total: int = 1) -> str:
    """Run a solution with verbosity-controlled output and visible failure paths.

    Args:
        solution: A single-task configuration with answer generation and submission disabled.
        verbosity: Zero for failures only, one for result lines, or two for full details.
        index: The current solution's position in the batch.
        total: The total number of selected solutions.

    Returns:
        The solution's OK, FAIL, ERROR or INCOMPLETE status.
    """
    failure_files: list[Path] = []
    solution.failure_files = failure_files
    progress = BatchProgress(verbosity)
    solution.progress = progress
    label = f"y{solution.year}/d{solution.day}/t{solution.task} [{solution.lang}]"
    progress.begin(label, index, total)
    error_message = None
    with TemporaryFile(mode="w+", encoding="utf-8", errors="replace") as log:
        with ExitStack() as output:
            if verbosity < BATCH_FULL_VERBOSITY:
                output.enter_context(redirect_stdout(log))
                output.enter_context(redirect_stderr(log))

            try:
                with TemporaryDirectory(prefix="aoc-batch-") as build_dir:
                    solution.build_dir = Path(build_dir)
                    status = test(solution)

            except SystemExit:
                status = "FAIL"

            except (OSError, subprocess.CalledProcessError) as error:
                error_message = str(error)
                print(font_color_red("ERROR:"), error_message)
                status = "ERROR"

            finally:
                progress.clear()

        if verbosity or status != "OK":
            print(
                f"y{solution.year}/d{solution.day}/t{solution.task} -> {font_color_status(status)} [{solution.lang}]",
                flush=True,
            )

        if status != "OK":
            source = Path(TASK_PATH.format(year=solution.year, day=solution.day, task=solution.task))
            print("  Source:", font_color_blue(str((source / f"main.{LANG_EXTENSION[solution.lang]}").absolute())))
            for path in dict.fromkeys(failure_files):
                print("  File:", font_color_blue(str(path)))

            if error_message and verbosity < BATCH_FULL_VERBOSITY:
                print(font_color_red("  Error:"), error_message)

    return status


def run_parallel_solution(solution: argparse.Namespace, verbosity: int, index: int, total: int) -> tuple[str, str]:
    """Run one batch solution in a worker with isolated output.

    Args:
        solution: The solution configuration.
        verbosity: The batch output level.
        index: The solution's position in the batch.
        total: The number of selected solutions.

    Returns:
        The solution status and its captured output.
    """
    with TemporaryFile(mode="w+", encoding="utf-8", errors="replace") as log:
        with redirect_stdout(log), redirect_stderr(log):
            status = run_batch_solution(solution, verbosity, index, total)
        log.seek(0)
        return status, log.read()


def run_parallel_batch(solutions: list[argparse.Namespace], verbosity: int, workers: int) -> dict[str, int]:
    """Run solutions concurrently and display their results in solution order.

    Args:
        solutions: The selected solution configurations.
        verbosity: The batch output level.
        workers: The maximum number of concurrent workers.

    Returns:
        Counts of each solution status.
    """
    counts: dict[str, int] = defaultdict(int)
    print(f"Running {len(solutions)} solutions with {workers} workers.", flush=True)
    interactive = sys.stdout.isatty() and os.environ.get("TERM") != "dumb"
    context = multiprocessing.get_context()
    cancel_event = context.Event()
    with ProcessPoolExecutor(
        max_workers=workers, mp_context=context, initializer=_initialize_batch_worker, initargs=(cancel_event,)
    ) as executor:
        try:
            futures = {
                executor.submit(run_parallel_solution, solution, verbosity, index, len(solutions)): index
                for index, solution in enumerate(solutions, start=1)
            }
            pending: dict[int, str] = {}
            next_index = 1
            for completed, future in enumerate(as_completed(futures), start=1):
                status, output = future.result()
                pending[futures[future]] = output
                if interactive:
                    print("\r\x1b[2K", end="")
                while next_index in pending:
                    output = pending.pop(next_index)
                    if output:
                        print(output, end="", flush=True)
                    next_index += 1
                counts[status] += 1
                if interactive and completed < len(solutions):
                    print(f"\rCompleted {completed}/{len(solutions)} solutions", end="", flush=True)
        except KeyboardInterrupt:
            print("\nStopping batch workers...", file=sys.stderr, flush=True)
            cancel_event.set()
            executor.shutdown(wait=True, cancel_futures=True)
            raise
    return counts


def testall(args: argparse.Namespace) -> None:
    """Run all matching solutions and report failures without stopping the batch.

    Args:
        args: Optional filters, worker count and output verbosity.
    """
    started = perf_counter()
    solutions = find_solutions(args)
    if not solutions:
        print(font_color_red("No matching solution files found."))
        sys.exit(1)

    counts: dict[str, int] = defaultdict(int)
    verbosity = getattr(args, "verbose", 0)
    workers = min(getattr(args, "jobs", 2), len(solutions), os.cpu_count() or 1)
    if os.name == "nt":
        workers = min(workers, 61)

    if workers == 1:
        for index, solution in enumerate(solutions, start=1):
            status = run_batch_solution(solution, verbosity, index, len(solutions))
            counts[status] += 1
    else:
        counts = run_parallel_batch(solutions, verbosity, workers)

    print("\n" + font_color_blue("Batch summary:"))
    print(
        " | ".join(
            font_color_status(status, f"{status}: {counts[status]}") for status in ("OK", "FAIL", "ERROR", "INCOMPLETE")
        )
    )
    print(font_color_blue("Elapsed time:"), f"{perf_counter() - started:.2f}s")
    if counts["OK"] != len(solutions):
        sys.exit(1)


def positive_int(value: str) -> int:
    """Parse a positive worker count for the batch command.

    Args:
        value: The command-line argument.

    Returns:
        The positive integer worker count.

    Raises:
        argparse.ArgumentTypeError: If the value is not a positive integer.
    """
    message = "must be a positive integer"
    try:
        result = int(value)
    except ValueError as error:
        raise argparse.ArgumentTypeError(message) from error
    if result < 1:
        raise argparse.ArgumentTypeError(message)
    return result


def testall_cli(subparsers: argparse._SubParsersAction) -> None:
    """Configure batch testing with optional year, day, task and language filters.

    Args:
        subparsers: The application's subcommand parser collection.
    """
    parser = subparsers.add_parser(
        "testall",
        help="Test all matching solutions without generating or submitting answers.",
    )
    parser.add_argument("-y", "--year", type=int, help="Only test this year. Defaults to all years.")
    parser.add_argument("-d", "--day", type=int, help="Only test this day. Defaults to all days.")
    parser.add_argument("-t", "--task", type=int, choices=(1, 2), help="Only test this task. Defaults to both tasks.")
    parser.add_argument(
        "-j",
        "--jobs",
        type=positive_int,
        default=2,
        help="Number of worker processes (default: 2), capped by CPU count and matching solutions.",
    )
    parser.add_argument(
        "-v",
        "--verbose",
        action="count",
        default=0,
        help="Show one result line per solution; use -vv for full test and compiler output. Failures are always shown.",
    )
    parser.add_argument(
        "-l",
        "--lang",
        "--language",
        choices=["all", *LANG_EXTENSION],
        default="all",
        help="Only test this language. Defaults to all languages; C++ files run once in compiler-default mode.",
    )


def test_cli(subparsers: argparse._SubParsersAction) -> None:
    """Set up the command-line interface for the 'test' command.

    This function configures the argument parser for the 'test' command, allowing users to specify
    the year, day, task, and options for continuing on failure or solving the task. It ensures
    that all necessary arguments are available for executing the testing process.

    Args:
        subparsers (argparse._SubParsersAction): The subparsers action object to which the 'test'
            command parser will be added.
    """
    parser: argparse.ArgumentParser = subparsers.add_parser(
        "test",
        help="Run tests for one Advent of Code challenge.",
    )
    parser.add_argument(
        "-l",
        "--lang",
        "--language",
        type=str,
        default="py",
        help="The language of the solution you want to test. Defaults to python. " + get_supported_languages_str(),
    )
    parser.add_argument(
        "-y",
        "--year",
        type=int,
        default=dt.datetime.now(tz=dt.UTC).year,
        help="The year of the Advent of Code challenge (e.g., 2024). Defaults to the current year.",
    )
    parser.add_argument(
        "-d",
        "--day",
        type=int,
        required=True,
        help="The day of the Advent of Code challenge (e.g., 13). This option is required.",
    )
    parser.add_argument(
        "-t",
        "--task",
        type=int,
        default=1,
        help="The task number to test. Defaults to 1.",
    )
    parser.add_argument(
        "-c",
        "--continue-on-failure",
        action="store_true",
        help="Continue running tests even if some fail.",
    )
    parser.add_argument(
        "--debug",
        action="store_true",
        help="Stream every sample and task.in without comparing, saving or submitting output.",
    )
    parser.add_argument(
        "-a",
        "--answer",
        action="store_true",
        help="Solve the task after running the tests, in case all tests passed.",
    )
    parser.add_argument(
        "-s",
        "--submit",
        action="store_true",
        help="Submit the answer of the task after running the tests, in case all tests passed. "
        "Note that this option implies the --answer option.",
    )


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments for the application.

    This function sets up an argument parser with subcommands based on functions that end with
    '_cli'. It returns the parsed arguments as a Namespace object, allowing for easy access to the
    command-line inputs.

    Returns:
        argparse.Namespace: The parsed command-line arguments.
    """
    parser = argparse.ArgumentParser(
        "aoc",
        description=(
            "A command-line application for managing and testing Advent of Code challenges, "
            "featuring modular subcommands for various tasks and easy argument parsing."
        ),
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )

    subparsers = parser.add_subparsers(dest="command", required=True)
    for name, obj in inspect.getmembers(sys.modules[__name__]):
        # Find method with name <command>_cli. E.g.: create_cli, test_cli, ...
        if inspect.isfunction(obj) and name.endswith("_cli"):
            obj(subparsers)

    args = parser.parse_args()
    if args.command == "test" and args.debug and (args.answer or args.submit):
        parser.error("--debug cannot be combined with --answer or --submit.")

    return args


def configure_output() -> None:
    """Use UTF-8 for terminal output in both CLI and editor entry points."""
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")


def main() -> None:
    """Main entry point.

    Configure UTF-8 output and dispatch the requested Advent of Code command.
    """
    configure_output()
    args = parse_args()
    try:
        getattr(sys.modules[__name__], args.command)(args)
    except KeyboardInterrupt:
        print("\nInterrupted.", file=sys.stderr)
        sys.exit(130)


if __name__ == "__main__":
    main()
