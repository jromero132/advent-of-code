# 🎄 Advent of Code Solutions <!-- sum of stars 1: begin -->(⭐ 548)<!-- sum of stars 1: end --> and CLI 🎄

<a id="advent-of-code-solutions"></a>

[![Buy Me a Coffee](https://img.shields.io/badge/Buy%20Me%20a%20Coffee-ffdd00?logo=buy-me-a-coffee&logoColor=black)](https://buymeacoffee.com/jromero132 "Buy Me a Coffee - jromero132")
[![Advent of Code](https://img.shields.io/badge/Advent%20of%20Code-ffff66?logo=adventofcode&logoColor=000)](https://adventofcode.com/ "Advent of Code homepage")
[![Made with Python](https://img.shields.io/badge/Python->=3.14-blue?logo=python&logoColor=white)](https://python.org "Go to Python homepage")
![Last commit](https://img.shields.io/github/last-commit/jromero132/advent-of-code "Last commit")
![Language count](https://img.shields.io/github/languages/count/jromero132/advent-of-code?label=Languages)
![Badge](https://hitscounter.dev/api/hit?url=https%3A%2F%2Fgithub.com%2Fjromero132%2Fadvent-of-code&label=Visitors&icon=heart-fill&color=%23198754&message=&style=flat&tz=UTC)

---

<!-- Badges of stars: begin -->
[![AoC 2015](https://img.shields.io/badge/2015-⭐%2050-gray?logo=adventofcode&labelColor=8a2be2)](https://adventofcode.com/2015)
[![AoC 2016](https://img.shields.io/badge/2016-⭐%2050-gray?logo=adventofcode&labelColor=8a2be2)](https://adventofcode.com/2016)
[![AoC 2017](https://img.shields.io/badge/2017-⭐%2050-gray?logo=adventofcode&labelColor=8a2be2)](https://adventofcode.com/2017)
[![AoC 2018](https://img.shields.io/badge/2018-⭐%2050-gray?logo=adventofcode&labelColor=8a2be2)](https://adventofcode.com/2018)
[![AoC 2019](https://img.shields.io/badge/2019-⭐%2050-gray?logo=adventofcode&labelColor=8a2be2)](https://adventofcode.com/2019)
[![AoC 2020](https://img.shields.io/badge/2020-⭐%2050-gray?logo=adventofcode&labelColor=8a2be2)](https://adventofcode.com/2020)  
[![AoC 2021](https://img.shields.io/badge/2021-⭐%2050-gray?logo=adventofcode&labelColor=8a2be2)](https://adventofcode.com/2021)
[![AoC 2022](https://img.shields.io/badge/2022-⭐%2050-gray?logo=adventofcode&labelColor=8a2be2)](https://adventofcode.com/2022)
[![AoC 2023](https://img.shields.io/badge/2023-⭐%2050-gray?logo=adventofcode&labelColor=8a2be2)](https://adventofcode.com/2023)
[![AoC 2024](https://img.shields.io/badge/2024-⭐%2050-gray?logo=adventofcode&labelColor=8a2be2)](https://adventofcode.com/2024)
[![AoC 2025](https://img.shields.io/badge/2025-⭐%2024-gray?logo=adventofcode&labelColor=8a2be2)](https://adventofcode.com/2025)
[![AoC 2026](https://img.shields.io/badge/2026-⭐%2024-gray?logo=adventofcode&labelColor=8a2be2)](https://adventofcode.com/2026)  
<!-- Badges of stars: end -->

---

This project contains all my solutions <!-- sum of stars 2: begin -->(⭐ 548)<!-- sum of stars 2: end --> for
[Advent of Code](https://adventofcode.com/) challenges. All tasks from every year have a Python
solution, and some also have solutions in other languages. See
[Solutions in Other Languages](#solutions-in-other-languages) for the full list.

> [!TIP]
> If you are interested in other repositories containing solutions, you can check this compendium: <https://github.com/jromero132/really-awesome-advent-of-code>.

> [!WARNING]
> Note that **_this project can automatically download tasks and inputs and submit your solutions_** to the Advent of
> Code server. Please use it moderately.

A brief introduction taken from the website:

> Advent of Code is an Advent calendar of small programming puzzles for a variety of skill sets and skill levels that
> can be solved in any programming language you like. People use them as interview prep, company training, university
> coursework, practice problems, a speed contest, or to challenge each other.

In addition, this project contains a command-line application for managing, testing, solving and submitting
Advent of Code challenges. This tool allows users to create challenge setups, run tests, generate
test files, and provides solutions for various tasks.

> [!IMPORTANT]
> Take into account that if all tests passed and you select the option `-a` or `--answer` then
> the puzzle will be solved, and the output will be copied to the clipboard, so it can be
> easily pasted in the Advent of Code website. Also note that if you select the option
> `-s` or `--submit` then this answer will be automatically submitted to the Advent of Code
> server and you will get a console message to let you know whether you answered the task
> correctly or not 😄

## Table of Contents

<!-- no toc -->

- [Advent of Code Solutions and CLI](#advent-of-code-solutions)
  - [Stats](#-stats)
  - [Features](#features)
  - [Installation](#installation)
  - [Usage](#usage)
    - [Commands](#commands)
    - [VS Code helpers](#vs-code-helpers)
    - [Code quality](#code-quality)
  - [Solutions](#solutions)
    - [Solutions in Other Languages](#solutions-in-other-languages)
    - [Directory Structure](#directory-structure)
  - [Contributing](#contributing)
  - [License](#license)

## 🎄 Stats

From 2015 to 2024, the Advent of Code calendar had `25` challenges with `2` tasks per challenge, earning you up to `50`
stars ⭐️ per year. Starting from 2025, it will have `12` challenges per year, for a maximum of `24` stars annually.

The badges below count existing `task1` and `task2` directories, once per task regardless of language.
They include unfinished placeholders and are not a verified count of stars awarded by Advent of Code.
Run `python vscode_tasks/update_readme.py` to refresh them and the language table.

<!-- Table summary of years: begin -->
| Year | Stars | Advent of Code Link |
| :--: | :---: | :--: |
| [2015](year/2015) | ⭐️50  | https://adventofcode.com/2015 |
| [2016](year/2016) | ⭐️50  | https://adventofcode.com/2016 |
| [2017](year/2017) | ⭐️50  | https://adventofcode.com/2017 |
| [2018](year/2018) | ⭐️50  | https://adventofcode.com/2018 |
| [2019](year/2019) | ⭐️50  | https://adventofcode.com/2019 |
| [2020](year/2020) | ⭐️50  | https://adventofcode.com/2020 |
| [2021](year/2021) | ⭐️50  | https://adventofcode.com/2021 |
| [2022](year/2022) | ⭐️50  | https://adventofcode.com/2022 |
| [2023](year/2023) | ⭐️50  | https://adventofcode.com/2023 |
| [2024](year/2024) | ⭐️50  | https://adventofcode.com/2024 |
| [2025](year/2025) | ⭐️24  | https://adventofcode.com/2025 |
| [2026](year/2026) | ⭐️24  | https://adventofcode.com/2026 |
<!-- Table summary of years: end -->

## Features

- **Solutions**: Includes implementations for solving Advent of Code challenges.
- **Create Challenges**: Set up new Advent of Code challenges for a specified year and day.
- **Generate Test Files**: Create multiple test files for a given task.
- **Run Tests**: Execute tests for specific tasks with options to continue on failure and solve the
  task in case all tests passed. Take into account that if the puzzle is solved, then the output will
  be copied to the clipboard 😄
- **Batch Tests**: Filter existing solutions by year, day, task or language, with progress,
  failure paths, verbosity levels and an elapsed-time summary.
- **Submit Answer**: Allows you to automatically submit your answer for a specific task in the
  Advent of Code challenges. This feature is essential if you who want to validate your solutions
  against the official Advent of Code server without having to do it manually.

The `vscode_tasks` directory along with the `.vscode` directory enhances the development experience
for Advent of Code solutions by providing utility scripts and configurations specifically designed
for use within Visual Studio Code. This feature streamlines the process of executing and testing
solutions, making it easier to validate outputs and manage tasks. This will add a launch
configuration to inspect the current solution's sample outputs and tasks for running samples,
testing the solution and refreshing README statistics. Testing does not submit answers by default.

## Installation

This application is cross-platform, so it works on Linux, MacOS and Windows. To use it, ensure you
have `Python >= 3.14` installed. Clone the repository and create a virtual environment:

```bash
git clone https://github.com/jromero132/advent-of-code
cd advent-of-code
python -m venv .venv
```

Activate it in PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Or in bash/zsh:

```bash
source .venv/bin/activate
```

Then install dependencies using that interpreter:

```bash
python -m pip install -r requirements.txt
```

For downloads and submissions, create `.env` in the repository root, save it as UTF-8, and add:

```dotenv
AOC_COOKIE=<your-aoc-session-cookie>
```

UTF-8 with a BOM and BOM-marked UTF-16 are also accepted. Local testing does not require a cookie.
The requirements also include SciPy for `year/2025/day10/task2` and sortedcontainers for
`year/2022/day14`.

> [!NOTE]
> The `AOC_COOKIE` is your Advent of Code session cookie. You can search for it pressing `F12`
> and going into the `Network` tab in your browser.
>
> _See the image below for reference:_  
> ![Cookie Image](resources/cookie.png)

## Usage

Run CLI commands from the repository root with the virtual environment active. Use
`python aoc.py --help` or append `--help` to any command to see its options.

### Commands

Supported language options (`-l` / `--language`):

| Language | Options | Required toolchain |
| --- | --- | --- |
| Python | `py`, `python` | Python 3.14+ (the CLI's interpreter) |
| C | `c` | GCC, compiled as C17 |
| C++ (compiler default) | `cpp`, `c++` | G++ |
| C++98 | `cpp98`, `c++98` | G++ with `-std=c++98` |
| C++11 | `cpp11`, `c++11` | G++ with `-std=c++11` |
| C++14 | `cpp14`, `c++14` | G++ with `-std=c++14` |
| C++17 | `cpp17`, `c++17` | G++ with `-std=c++17` |
| C++20 | `cpp20`, `c++20` | G++ with `-std=c++20` |
| C# | `cs`, `c#`, `csharp` | .NET SDK 10+ (file-based apps) |
| Go | `go` | Go |

Install the selected toolchain and ensure its executable is on `PATH`.
C++ modes share `main.cpp`; switching standards does not create another solution file.
Creating a C++ solution with an explicit standard adds a compatibility comment to the starter.
The comment does not select or enforce the compiler standard; pass the language option when testing.
Compiled solutions use temporary build directories, removed after execution.
Selecting an older C++ standard requires source code compatible with that standard.

- `create`: Create one or more Advent of Code days in order. Duplicate days are skipped;
  creation stops if a day fails. Existing descriptions and input are reused; missing files are
  downloaded. If part 2's description is missing and a part 1 solution file exists, it checks
  the website for part 2; even an unchanged starter file counts, so it may check again on later
  runs. Use `--refresh` to download existing descriptions again. Input, solutions, tests and
  answers are preserved. Website requests within a CLI process are spaced at least one second
  apart, including description, input, and final-star requests.
  For a final-star button, creation automatically presses it and saves its response as
  `task2/completion.md`, without solution, test, or answer files. Existing completion files
  are preserved without pressing the button again.
  _Examples:_
  - `python aoc.py create -d 1`: It creates the Python solution for day 1 of the current year.
  - `python aoc.py create -y 2021 -d 13`: It creates the Python solution for day 13 of year 2021.
  - `python aoc.py create -y 2022 -d 19 20 21 22 23 24`: Create six days with one command.
  - `python aoc.py create -y 2021 -d 13 -l cpp`: It creates the C++ solution for day 13 of year 2021.
  - `python aoc.py create -y 2026 -d 1 -l cpp17`: Create C++ solution files for day 1 of 2026.
  - `python aoc.py create -y 2021 -d 13 --refresh`: Refresh descriptions and create any newly unlocked part.
  - `python aoc.py create -d 1 -l go`: It creates a Go solution.
  - `python aoc.py create -d 1 -l cs`: It creates a C# solution.

- `completion`: Save the final-star completion message for an already completed event.
  This replays its final-star button; it does not earn a new star or overwrite an existing
  completion file.
  _Examples:_
  - `python aoc.py completion -y 2023 -d 25`
  - `python aoc.py completion -y 2025 -d 12`

- `test`: Run tests for one Advent of Code challenge.  
  Compare complete sample outputs and, when available, the stored personal answer. Fill each
  `tests/*.out` file with the full expected output, including every line of visual answers.
  The command reports when compilation starts and finishes. Compiled solutions are built once per
  run and reused for all inputs; temporary builds are removed afterward.
  _Examples:_
  - `python aoc.py test -d 1`: Test Python task 1 of day 1 of the current year.
  - `python aoc.py test -y 2017 -d 8`: Test an included Python solution (task 1).
  - `python aoc.py test -y 2017 -d 8 -t 2`: Test the included task 2 solution.
  - `python aoc.py test -y 2025 -d 1 -t 2 -l cpp`: Test an included C++ solution with G++.
  - `python aoc.py test -y 2017 -d 8 -c`: Continue checking samples after a mismatch.
  - `python aoc.py test -d 6 -t 1 --debug`: Stream debug prints for every sample and `task.in`.
  - `python aoc.py test -d 1 --answer`: Save the generated answer and copy it to the clipboard.
  - `python aoc.py test -d 1 --submit`: Generate and submit the answer if samples do not fail.
  - `python aoc.py test -y 2024 -d 25 -t 2 --submit`: Press the final-star button and save its
    response as `task2/completion.md`.
  - `python aoc.py test -d 1 -l c`: It compiles and tests the C solution.
  - `python aoc.py test -d 1 -l cpp20`: It compiles and tests `main.cpp` using C++20.
  - `python aoc.py test -y 2026 -d 1 -l cpp17`: Compile and test part 1 using C++17.
  - `python aoc.py test -d 1 -l go`: It builds and tests the Go solution.
  - `python aoc.py test -d 1 -l cs`: It builds and tests the C# solution.

  C, Go and C# examples require creating and implementing those solutions first.
  `--submit` implies answer generation; a rejected submission exits with a failure status.
  When Advent of Code provides a final-star button, part 2 instead submits its hidden form
  (`level=2`, `answer=0`) without running a solution. It detects the button from the page, so it
  works regardless of the event's final day, and does not overwrite an existing completion file.
  A single-line answer with leading whitespace requires confirmation before submission; without
  confirmation, it is not submitted. The generated answer is still saved and copied.
  Missing sample files are reported, but an explicitly requested `--answer` or `--submit`
  can still run the personal input. Review the solution before submitting.
  Debug mode runs all inputs even if one fails and displays stdout and stderr without comparing
  outputs. It does not need expected `.out` files and cannot save or submit an answer. Missing
  `task.in` or a failed execution gives a nonzero exit status; missing samples are reported.

- `testall`: Run all matching solutions and print a summary. It never generates or submits answers.
  - `python aoc.py testall`: Run every solution in every available language.
  - `python aoc.py testall -t 1`: Run only task 1 across all years.
  - `python aoc.py testall -t 2`: Run only task 2 across all years.
  - `python aoc.py testall -y 2025`: Run all tasks from 2025.
  - `python aoc.py testall -y 2025 -t 1`: Run only task 1 from 2025.
  - `python aoc.py testall -y 2025 -d 1 -l py`: Run only Python solutions for day 1 of 2025.
  - `python aoc.py testall -l cpp20`: Run all C++ solutions using C++20.
  - `python aoc.py testall -l cpp17`: Run all C++ solutions using C++17.
  - `python aoc.py testall -j 1`: Run solutions sequentially.
  - `python aoc.py testall -j 4`: Run up to four solutions concurrently in separate processes.
  - `python aoc.py testall -v`: Show one `yXXXX/dX/tX -> RESULT [language]` line per solution and totals.
  - `python aoc.py testall -vv`: Show full test and compiler output, with result lines and totals.

  Solutions run with up to two workers by default. `--jobs` is capped by the number of matching solutions and
  available CPUs (and by the Windows process limit). Compiled solutions are built once per batch
  run and reused for all their input cases; their temporary build files are removed afterward.
  With multiple workers, output is grouped and displayed in solution order, including at `-vv`.
  A slow solution can delay the display of later results without delaying their execution.
  Pressing Ctrl+C cancels queued parallel work and stops running solutions.
  In a sequential interactive run, the default shows two replace-in-place progress lines: the current
  solution and its position in the batch, then the current input test and its position within that solution.
  The input count includes `task.in` when a stored answer is available for comparison.
  With `-v`, sequential solution headers and results are permanent, with one temporary input-progress line.
  With `-vv`, input names and compilation/execution stages are printed immediately in sequential runs.
  Temporary progress is disabled when output is redirected; summaries include the total elapsed time.
  By default, only totals and failed or incomplete solutions remain after execution. Failed source, input, and
  expected-output paths are shown at every verbosity level; missing tests or answer paths are also reported.
  Use `-vv` to see runtime and compiler diagnostics in full, including for successful solutions.
  The batch continues after failures. `OK` means all sample tests and the stored puzzle answer passed.
  `FAIL` means an output mismatch, `ERROR` means execution, compilation, or required files/tools failed,
  and `INCOMPLETE` means sample tests or a nonempty stored answer were missing.
  The command exits with a nonzero status if any result is not `OK`, or if no solutions match.
  All-language runs require all corresponding toolchains. C++ files run once, not once per standard.

  A small example using included Python solutions:

  ```bash
  python aoc.py testall -y 2017 -d 8 -l py
  ```

  Its summary is:

  ```text
  Batch summary:
  OK: 2 | FAIL: 0 | ERROR: 0 | INCOMPLETE: 0
  Elapsed time: ...s
  ```

  The year filter accepts one year per invocation. To run selected years in PowerShell:

  ```powershell
  foreach ($year in 2015, 2016) {
      python aoc.py testall -y $year -l py
      if ($LASTEXITCODE -ne 0) { break }
  }
  ```

- `maketests`: Create test files for one Advent of Code challenge.  
  This barely creates empty files, so, pretty much not used ;)  
  _Examples:_
  - `python aoc.py maketests -n 2 -d 1 -t 1`: It creates 2 tests for task 1 of day 1 of the current year.
  - `python aoc.py maketests -n 2 -y 2021 -d 13 -t 1`: It creates 2 tests for task 1 of day 13 of year 2021.

### VS Code helpers

Select the repository's `.venv` with **Python: Select Interpreter**. Tasks use the selected
interpreter and pass file paths as separate process arguments, including paths containing spaces.
Open a solution source file before running a task:

| Task | Behavior |
| --- | --- |
| Run solution | Display complete sample outputs and compare them with their `.out` files. |
| Test solution | Validate samples and the stored personal answer; never generate or submit by default. |
| Update AoC statistics and languages in readme.md | Refresh the task-directory badges, stats and language table. |

Both runners infer Python, C, C++, C# or Go from the source extension and share the CLI's
execution and temporary-build cleanup. Failures produce nonzero exit statuses.
The debugger configuration runs the sample-output helper.

The helpers also accept direct commands:

```powershell
python .\vscode_tasks\run.py .\year\2017\day08\task1\main.py
python .\vscode_tasks\test.py .\year\2017\day08\task1\main.py
python .\vscode_tasks\test.py .\year\2025\day01\task1\main.cpp -l cpp20
```

Add `--answer` to the test helper to save and copy an answer, or `--submit` to submit it explicitly.
Do not add these flags to the default VS Code task unless automatic submission is intentional.
The test helper treats missing samples or a missing/blank stored answer as an incomplete check
and exits with a failure status.

### Code quality

Python code uses the shared `ruff.toml` configuration. Across source files, docstrings and comments
are limited to **100 characters**, and code to **120 characters**. Both limits include indentation
but exclude the newline character. VS Code shows both rulers. Ruff checks Python code, docstrings
and standalone comments; inline comments should follow the same 100-character limit.

```bash
python -m pre_commit install
python -m ruff check aoc.py vscode_tasks year
python -m ruff format --check aoc.py vscode_tasks year
python -m pre_commit run --files aoc.py vscode_tasks/run.py vscode_tasks/test.py vscode_tasks/update_readme.py
```

The pre-commit Ruff lint hook excludes `year`, so run the direct Ruff check above for solutions.

C++ uses a contest-inspired project style, not an official ICPC style: four-space indentation,
120-column lines, `CamelCase` types, and `lower_case` functions, methods, variables and parameters.
Short names, numeric literals and non-static helper functions are allowed. The solutions and
template use GCC's non-standard `bits/stdc++.h` and include `<cassert>` explicitly. They require
a compatible GCC/libstdc++ setup; this header is not available in all C++ toolchains.
C++ formatting uses `.clang-format`; the pre-commit hook formats matching staged C++ files.
Review and re-stage its changes. The clang-tidy hook checks staged `.cpp` files with
`.clang-tidy` and C++17. It checks for bugs, performance issues, security problems, modernization,
readability and naming, among other issues; enabled warnings fail the hook. Some checks are
excluded because they conflict with the repository's C++ style. These checks overlap with Ruff but
are not identical.
The hook requires `clang-tidy` on `PATH` and compatible C++ headers. On MSYS2 UCRT64, install it with
`pacman -S mingw-w64-ucrt-x86_64-clang-tools-extra`. The formatter hook installs its own formatter.

In VS Code, the C++ extension uses `clang++` for IntelliSense and runs clang-tidy when a C++ file
is opened or saved. The CLI's C++ tests still use G++. If VS Code selects an incompatible bundled
clang-tidy, set `C_Cpp.codeAnalysis.clangTidy.path` to your installed executable in your **user**
settings; paths differ between machines.

```powershell
clang-tidy .\year\2026\day01\task1\main.cpp -- -std=c++17
python -m pre_commit run clang-format --files year\2026\day01\task1\main.cpp
python -m pre_commit run clang-tidy --files year\2026\day01\task1\main.cpp
```

The hooks check staged matching files on commit; `--files` checks the named files and
`--all-files` checks all tracked matching files. The C++17 setting is for these checks, not a
restriction on the standards supported by `aoc.py`.

## Solutions

This project includes all my solutions for Advent of Code challenges. You can run the solutions
directly or use the CLI to test them against provided inputs.

### Solutions in Other Languages

These are additional implementations alongside the Python solutions:

<!-- Additional languages: begin -->
| Year | Language | Days |
| --- | --- | --- |
| [2024](year/2024) | C++ | 01-03 |
| [2025](year/2025) | C++ | 01-05 |
| [2026](year/2026) | C++ | 01-02 |
<!-- Additional languages: end -->

The table updates automatically when solution files change. `ALL` means every day of that year's
calendar; days with only one part available are noted. Run `python vscode_tasks/update_readme.py`
to refresh it locally.

### Directory Structure

Each solution is organized by year, day and task, allowing easy access to the implementations.

```tree
advent-of-code
├── ⋮
├── year
│   ├── 2015
│   │   ├── day01
│   │   │   ├── task1
│   │   │   │   ├── tests
│   │   │   │   │   ├── 01.in
│   │   │   │   │   ├── 01.out
│   │   │   │   │   └── ⋮
│   │   │   │   ├── description.md
│   │   │   │   └── main.py
│   │   │   ├── task2
│   │   │   │   └── ⋮
│   │   │   ├── task.in
│   │   │   ├── task1.out
│   │   │   └── task2.out
│   │   ├── ⋮
│   │   ├── ⋮
│   │   ├── ⋮
│   │   └── day25
│   │       └── ⋮
│   ├── ⋮
│   ├── ⋮
│   ├── ⋮
│   └── 2026
│       └── ⋮
└── ⋮
```

`year/**`: Contains a subdirectory for each represented challenge year.

`day##/**`: Contains the solutions and additional files for each specified day of the Advent of Code
challenges. Days run from `01` to `25` through 2024, and from `01` to `12` starting in 2025.
Inside each day directory you will find:

- `task1/**`: This directory contains the solution for the first task of the Advent of Code
  challenge for a specific year and day.
  - `tests/*`: Contains input and output files used for validating the solutions.
    - `*.in`: Sample input data for testing the solutions.
    - `*.out`: Expected output for the corresponding input.
  - `main.py`: Contains the implementation of the solution for the respective task.
    Programs read standard input; the runner supplies `task.in` or a sample `.in` file.
    Other languages use `main.c`, `main.cpp`, `main.cs` or `main.go` in the same task directory.
- `task2/**`: This directory contains the solution for the second task of the Advent of Code
  challenge for a specific year and day. It has the same structure as the `task1` directory.
  On a final day, `completion.md` can contain the message shown after collecting the last star.
- `task.in`: This file contains my personal input data required for both tasks solutions for the
  specified year and day.
- `task1.out`: This file contains my output or solution for the first task. It serves as a record
  of the result generated by my implementation based on the input provided in `task.in`.
- `task2.out`: When the second task is created, this file contains my output or solution for that
  task. It records the result generated by my implementation based on the input in `task.in`.

## Contributing

Contributions are welcome! Please open an issue or submit a pull request for any improvements or bug
fixes.

## License

This project is licensed under the MIT License - see the [license](license) file for details.

### Happy Coding! 🚀
