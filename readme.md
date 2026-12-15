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

#### Languages

Supported values for `-l`, `--lang` and `--language`:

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

#### Shared options

Place options after the command name. Not every command supports every option; the table below
shows where they apply and how their defaults differ.

| Option | Commands | Meaning and default |
| --- | --- | --- |
| `-h`, `--help` | All | Show help and exit. |
| `-y YEAR`, `--year YEAR` | `create`, `test`, `maketests` | Select the event year; defaults to the current UTC year. |
| `-y YEAR`, `--year YEAR` | `completion` | Select the completed event year; required. |
| `-y YEAR`, `--year YEAR` | `testall` | Filter by one year; omitted means all years. |
| `-d DAY`, `--day DAY` | `test`, `completion`, `maketests` | Select one day; required. |
| `-d DAY [DAY ...]`, `--day DAY [DAY ...]` | `create` | Select one or more days; required and repeatable. |
| `-d DAY`, `--day DAY` | `testall` | Filter by one day number; omitted means all days. |
| `-l LANG`, `--lang LANG`, `--language LANG` | `create`, `test` | Select a language from the table above; defaults to `py`. |
| `-l LANG`, `--lang LANG`, `--language LANG` | `testall` | Select a language, or `all` (the default). |

**`-t` is command-specific:** it selects a template for `create`, but a task/part number for
`test`, `testall` and `maketests`. See each command's options below.

#### `create`

Create one or more days in the requested language, downloading missing descriptions and input.
Uses the shared year, day and language options above.

| Option | Meaning | Default |
| --- | --- | --- |
| `-t PATH`, `--template PATH` | Use a custom starter file for new solutions. | Bundled template for the selected language. |
| `--refresh` | Download existing puzzle descriptions again. | Reuse existing descriptions. |

**Examples**

```powershell
# Create Python files for day 1 of the current year.
python aoc.py create -d 1

# Create several days using C++17 and a custom starter.
python aoc.py create -y 2026 -d 1 2 3 -l cpp17 -t .\templates\template.cpp

# Refresh descriptions after unlocking part 2.
python aoc.py create -y 2026 -d 1 --refresh
```

**Important behavior:** Days are processed in order, duplicate days are skipped, and creation
stops if a day fails. Existing input, solutions, tests and answers are preserved, including
with `--refresh`. If part 2's description is missing and a part 1 solution file exists, the
command checks the website again; even an unchanged starter counts as a solution file.
Website requests within one CLI process are spaced at least one second apart.

When a final-star button is available, creation automatically presses it and saves the response
as `task2/completion.md`, without creating solution, test or answer files for that part.
An existing completion file is preserved without pressing the button again.

#### `completion`

Save the final-star message for an already completed event. Both shared selectors are required:

| Option | Meaning |
| --- | --- |
| `-y YEAR`, `--year YEAR` | Year of the completed event. |
| `-d DAY`, `--day DAY` | Final day of that event. |

**Example**

```powershell
python aoc.py completion -y 2025 -d 12
```

**Important behavior:** This replays the event's final-star button; it does not earn a new star
or overwrite an existing completion file.

#### `test`

Test one solution against its samples and, when available, the stored personal answer.
Uses the shared year, day and language options above.

| Option | Meaning | Default |
| --- | --- | --- |
| `-t TASK`, `--task TASK` | Select the task/part number (`1` or `2`). | `1` |
| `-c`, `--continue-on-failure` | Continue checking samples after a mismatch. | Stop at the first mismatch. |
| `--debug` | Stream stdout/stderr for all samples and `task.in`, without comparing outputs. | Compare outputs normally. |
| `-a`, `--answer` | Generate an answer from `task.in`, save it and copy it to the clipboard. | Do not generate an answer. |
| `-s`, `--submit` | Generate and submit the answer; implies `--answer`. | Do not submit. |

**Examples**

```powershell
# Check an included Python solution, continuing through sample mismatches.
python aoc.py test -y 2017 -d 8 -t 2 -c

# Compile and test a C++17 solution.
python aoc.py test -y 2026 -d 1 -l cpp17

# Inspect debug prints without checking or saving answers.
python aoc.py test -y 2026 -d 1 --debug

# Generate and save an answer without submitting it.
python aoc.py test -y 2026 -d 1 --answer

# Submit only when you intend to send an answer to Advent of Code.
python aoc.py test -y 2026 -d 1 --submit
```

**Important behavior:** Fill each `tests/*.out` file with the full expected output, including
every line of visual answers. Compiled solutions are built once per run and reused for all
inputs; compilation progress is reported and temporary builds are removed afterward.
The selected language's solution must already exist and be implemented.

`--answer` and `--submit` run after samples pass. Missing samples are reported but do not prevent
explicit answer generation or submission. Generated answers are saved and copied; review the
solution before submitting. A rejected submission exits with a failure status. A single-line
answer with leading whitespace requires confirmation before submission; without confirmation,
it is not submitted, but the generated answer is still saved and copied.

For part 2 with a final-star button, `--submit` submits its hidden form (`level=2`, `answer=0`)
without running a solution, regardless of the event's final day. The response is saved as
`task2/completion.md`; an existing completion file is not overwritten.

`--debug` cannot be combined with `--answer` or `--submit`. It runs all inputs even if one
fails, does not need expected `.out` files, and never saves or submits an answer. Missing
`task.in` or a failed execution gives a nonzero exit status; missing samples are reported.

#### `testall`

Run all matching solutions and report a summary, continuing after failures. It never generates
or submits answers. The shared year, day and language options are optional filters here:
omitting them selects all years, days and languages, not the current year or Python alone.

| Option | Meaning | Default |
| --- | --- | --- |
| `-t TASK`, `--task TASK` | Filter by task/part number (`1` or `2`). | Both parts. |
| `-j N`, `--jobs N` | Run up to `N` solutions concurrently; use `1` for sequential execution. Must be positive. | `2` |
| `-v`, `--verbose` | Show one result line per solution plus totals. | Totals and failures only. |
| `-vv` | Repeat `-v` to show full test, runtime and compiler output. | Full output is hidden. |

**Examples**

```powershell
# Run every available solution and test case.
python aoc.py testall

# Check both Python parts of one included day, sequentially.
python aoc.py testall -y 2017 -d 8 -l py -j 1 -v

# Check only part 2 of one year using up to four workers.
python aoc.py testall -y 2025 -t 2 -j 4 -v

# Check all C++ solutions using C++17, with full diagnostics.
python aoc.py testall -l cpp17 -vv
```

For the included 2017 day 8 Python example, the summary is:

```text
Batch summary:
OK: 2 | FAIL: 0 | ERROR: 0 | INCOMPLETE: 0
Elapsed time: ...s
```

**Results and exit status**

| Result | Meaning |
| --- | --- |
| `OK` | All sample tests and the stored personal answer passed. |
| `FAIL` | An output did not match its expected answer. |
| `ERROR` | Execution or compilation failed, or required files/tools were unavailable. |
| `INCOMPLETE` | Samples or a nonempty stored answer were missing. |

The command exits with a nonzero status if any solution is not `OK`, or no solutions match.
Failed source, input and expected-output paths are shown at every verbosity level; missing
test or answer paths are also reported. Use `-vv` for full runtime and compiler diagnostics.

**Execution and progress:** Worker count is capped by matching solutions and available CPUs,
and by the Windows process limit. Compiled solutions are built once and reused for all input
cases; temporary build files are removed afterward. All-language runs require all corresponding
toolchains. C++ files run once in compiler-default mode, not once per standard.

With multiple workers, output is grouped in solution order, even at `-vv`: a slow solution can
delay the display of later results without delaying their execution. In a sequential interactive
run, the default shows temporary solution and input progress lines. With `-v`, solution headers
and results remain visible; `-vv` also prints input names and execution stages immediately.
Input counts include `task.in` when a stored answer is available. Temporary progress is disabled
when output is redirected, and summaries include elapsed time. Ctrl+C cancels queued work and
stops running solutions.

The year filter accepts one year per invocation. To run selected years in PowerShell:

```powershell
foreach ($year in 2015, 2016) {
    python aoc.py testall -y $year -l py
    if ($LASTEXITCODE -ne 0) { break }
}
```

#### `maketests`

Create empty input/output test-file pairs for one task. Uses the shared year and day options;
the day, task and number of pairs are required.

| Option | Meaning |
| --- | --- |
| `-t TASK`, `--task TASK` | Select the task/part number (`1` or `2`). |
| `-n N`, `--number N` | Ensure pairs numbered `1` through `N` exist, using names such as `01.in`/`01.out`. |

**Example**

```powershell
python aoc.py maketests -y 2026 -d 1 -t 2 -n 3
```

**Important behavior:** Existing files are preserved. This command only creates empty missing
files; fill in their input and expected output before running tests. `-n` is the desired
number of numbered pairs, not the number of additional pairs.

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

### Pull requests and continuous integration

GitHub Actions runs all solution tests on pull requests targeting `master` and on pushes to
`master`. Jobs are discovered automatically by year and language, using Python 3.14 and G++ with
C++17 on Ubuntu. Each solution runs its samples and checks its stored personal answer. Missing
samples, answers or inputs fail the check; CI never downloads inputs or submits answers and needs
no Advent of Code session cookie. New solution languages require adding their CI toolchains.
Jobs have a 60-minute timeout, and newer commits cancel older runs for the same pull request.

The README workflow is now read-only: it checks the generated statistics and language coverage
instead of pushing directly to a branch. Before committing new solutions, refresh and commit
the README when it changes:

```powershell
python .\vscode_tasks\update_readme.py
```

In the repository's **Settings > Rules > Rulesets**, create an active branch ruleset targeting
the default branch (`master`). Require pull requests with zero required approvals for solo work,
require the **Solution tests** and **README freshness** status checks, and require branches to
be up to date before merging. Block force pushes and branch deletion. Leave the bypass list
empty so the rules apply to administrators too. These GitHub settings are not enabled by
committing workflow files; a repository administrator must configure them separately.
If the checks are not listed yet, run the workflows once after pushing these files.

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

Run `python vscode_tasks/update_readme.py` to refresh this table; CI checks it is current.
`ALL` means every day of that year's calendar; days with only one part available are noted.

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
