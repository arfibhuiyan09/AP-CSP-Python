# Changelog

All notable changes to this project will be documented in this file. This project follows a standard chronological logging format.

For AP CSP tracking, refer to the [README.md](README.md) file.

## [2027-01-01]
### Added
- Created [`Python/misc/unspecified/new_years_resolution.py`](Python/misc/unspecified/new_years_resolution.py) which is basically a 8-ball with new years resolutions --> `v.1.0.0`
- Added a ton of vibe-coded text styliser scripts to decorate text in projects (sometimes its okay to vibe-code, maybe i'll rewrite it some day)
  - [`Python/misc/util/glitch.py`](Python/misc/util/glitch.py)
  - [`Python/misc/util/spinner.py`](Python/misc/util/spinner.py)
  - [`Python/misc/util/pulse.py`](Python/misc/util/pulse.py)
### Changed
- Renamed `ui-helper/` to `util` to add more importable scripts in any niche

## [2026-12-31]
### Changed
- Updated [`cli_wordle.py`](Python/misc/side-projects/terminal-games/cli_wordle.py) (`v.1.2.1`):
  - Added ANSI text formatting (via [`ansi.py`](Python/misc/side-projects/ui-helper/ansi.py) import).
  - Prevented script recursion after losing by removing the recalling of the `main()` function.
  - Extracted the 5-letter word lists into [`offline_words.py`](Python/misc/side-projects/ui-helper/imports/CLI_WORDLE/offline_words.py) (`SOLUTION_WORDS` with 1,362 words and `ALLOWED_WORDS` with 12,504 words) to separate word data from `cli_wordle.py`.


## [2026-12-30]
### Added
- Released [`cli_wordle.py`](Python/misc/side-projects/terminal-games/cli_wordle.py) as a functional CLI-Wordle app featuring custom error-handling (via `raise`), Datamuse API integration (frequency-filtered word generation, real-word validation, and an offline fallback list), custom `'create'` word mode, and a modular definition hint system in [`Python/misc/side-projects/ui-helper/imports/CLI_WORDLE/hints.py`](Python/misc/side-projects/ui-helper/imports/CLI_WORDLE/hints.py). My Magnum Opus, if you can call it so. --> `v.1.1.0`
- Added [`cli_wordle.py`](Python/misc/side-projects/terminal-games/cli_wordle.py) to the "side-project standouts" list in [README.md](README.md)
### Changed
- Renamed `wordle.py` to [`cli_wordle.py`](Python/misc/side-projects/terminal-games/cli_wordle.py)
- Added hyperlinks in the `Side Project Standouts` in README.md

## [2026-12-29]
### Added
- [`Python/misc/side-projects/terminal-games/cli_wordle.py`](Python/misc/side-projects/terminal-games/cli_wordle.py): WIP, built the foundation

## [2026-12-28]
### Changed
- Fixed several bugs that inaccurately represented powerball odds in [`Python/misc/side-projects/tools/powerball_simulation.py`](Python/misc/side-projects/tools/powerball_simulation.py) alongside adding better input-validation (via raising negative ticket inputs), adding a stopwatch, and adding ANSI formatting. --> `v.1.1.0`
- Added [`powerball_simulation.py`](Python/misc/side-projects/terminal-games/powerball_simulation.py) to the "side-project standouts" list in [README.md](README.md)
### Removed
- Removed [`the_most_inefficient_2func_calc.py`](Python/misc/side-projects/misc/the_most_inefficient_2func_calc.py) from the "side-project standouts" list in [README.md](README.md)
## [2026-12-27]
### Added
- [`Python/misc/side-projects/terminal-games/powerball_simulation.py`](Python/misc/side-projects/terminal-games/powerball_simulation.py): A script that simulates n amount of tickets and checks whether you win or not. (HAS BUGS, NEED FIXING)--> `v.1.0.0`

## [2026-12-26] - Major Repo Update
### Added
- [`Python/misc/side-projects/terminal-games`](Python/misc/side-projects/terminal-games): A folder only for terminal games
  - [`digit_game.py`](Python/misc/side-projects/terminal-games/digit_game.py) --> `v.1.1.0`
  - [`rand_num.py`](Python/misc/side-projects/terminal-games/rand_num.py) --> `v.1.2.0`
  - [`rng_simulation.py`](Python/misc/side-projects/terminal-games/rng_simulation.py) --> `v.1.0.2`
- [`Python/misc/side-projects/tools`](Python/misc/side-projects/tools): A folder only for calculations and utilies
  - [`Python/misc/side-projects/tools/random_riddles.py`](Python/misc/side-projects/tools/random_riddles.py)
  - [`tilapia_index_conversion.py`](Python/misc/side-projects/tools/tilapia_index_conversion.py) --> `v.1.1.0`
- [`Python/misc/side-projects/ui-helper`](Python/misc/side-projects/ui-helper): A folder only scripts that help stylise or format text
  - [`ansi.py`](Python/misc/side-projects/ui-helper/ansi.py)
  - [`typewriter.py`](Python/misc/side-projects/ui-helper/typewriter.py) --> `v.1.3.0`
- [`Python/misc/side-projects/misc`](Python/misc/side-projects/misc): Anything that doesnt fit the categories above
  - [`is_it_christmas.py`](Python/misc/side-projects/misc/is_it_christmas.py) --> `v.1.2.0`
  - [`the_most_inefficient_2func_calc.py`](Python/misc/side-projects/misc/the_most_inefficient_2func_calc.py) --> `v.1.0.0`

### Changed
- Renamed `Python/misc/side-projects/RNG_simulation.py` --> [`rng_simulation.py`](Python/misc/side-projects/terminal-games/rng_simulation.py) to maintain naming consistancy in the folder --> `v.1.0.2`
- Edited [`typewriter.py`](Python/misc/side-projects/ui-helper/typewriter.py) to make the `type_effect(text, WPM)` function versatile to any script --> `v.1.3.0`
    - Tested it with [`digit_game.py`](Python/misc/side-projects/terminal-games/digit_game.py)
- Revamped or Added Docstring Changelogs to each script in [`side-projects`](Python/misc/side-projects)
- Fixed the inconsistant filepaths in `changelog.md`
- Updated [`Python/misc/README.md`](Python/misc/README.md) to be updated (12/26/26)

## [2026-12-25]
### Added
- [`Python/misc/side-projects/misc/is_it_christmas.py`](Python/misc/side-projects/misc/is_it_christmas.py): A binary script to determine whether it is Christmas or not. --> `v.1.2.0`
### Changed
- Renamed `Python/misc/IO` and `Python/misc/IO/IO.py` --> [`File_IO`](Python/misc/File_IO) and [`File_IO.py`](Python/misc/File_IO/File_IO.py) respectively

## [2026-12-24] - Major Repo Update
### Changed
- Added code in [`typewriter.py`](Python/misc/side-projects/ui-helper/typewriter.py) to allow the user to input a custom WPM speed to display the text, and added ANSI formatting in it --> `v.1.2.0`
- Changed the code in ALL programs containing ANSI formatting to import the ansi.py file instead of declaring variables from ansi.py in the program
- Revamped the [README.md](README.md) file to show broader milestones, and quick links rather than detailed file summaries (that's what `changelog.md` is for)
### Removed
- Removed the entire `Examples` section in the [ansi.py](Python/misc/side-projects/ui-helper/ansi.py) file.

## [2026-12-23]
### Added
- [`Python/misc/side-projects/terminal-games/rng_simulation.py`](Python/misc/side-projects/terminal-games/rng_simulation.py): A text-based incremental game where you earn money manually and passively while buying tiered RNG multiplier crates to reach $100,000,000. --> `v.1.0.1`
- Created a gitignored folder `Python/misc/IO/user_files`.
### Changed
- Added code in [`File_IO.py`](Python/misc/File_IO/File_IO.py) for any new files outputted by the user to not appear in git pushes.
- Changed the entire `changelog.md` file to have hyperlinks directing to their respective files.
### Removed
- Removed the entire `SemVer` section in the [README.md](README.md) file.

## [2026-12-20]
### Added
- [`Python/misc/side-projects/tools/tilapia_index_conversion.py`](Python/misc/side-projects/tools/tilapia_index_conversion.py): a "feels-like" temperature conversion from a tilapia to a human using a bunch of inter and expolations. --> `v.1.0.0`
### Changed
- Rearanged ANSI escape codes in [`ansi.py`](Python/misc/side-projects/ui-helper/ansi.py) to be easily copy-pasteable for future projects.

## [2026-12-18]
### Added
- [`Python/misc/bubble.py`](Python/misc/bubble.py): experimentation with sorting algorithms, using bubble sort as the first test. --> `v.1.0.0`

## [2026-12-15]
### Added
- [`Python/misc/side-projects/misc/the_most_inefficient_2func_calc.py`](Python/misc/side-projects/misc/the_most_inefficient_2func_calc.py): an intentionally inefficient terminal calculator for addition and subtraction using two functions. --> `v.1.0.0`

## [2026-12-09]
### Changed
- Added code-tracing with functions demos in [`AP-CSP-Notes-Q2.md`](notes/AP-CSP-Notes-Q2.md) with a MS paint flowchart aswell.

## [2026-12-04]
### Added
- Tested file I/O in [`Python/misc/File_IO`](Python/misc/File_IO/) with [`Python/misc/File_IO/File_IO.py`](Python/misc/File_IO/File_IO.py) including reading, writing, appending, and deleting.
### Removed
- Removed `Python/misc/side-projects/totally_a_normal_calculator.py`.

## [2026-12-01]
### Added
- Added a customizable, pre-selected speed feature to [`typewriter.py`](Python/misc/side-projects/ui-helper/typewriter.py) --> `v.1.1.0`.

## [2026-11-30]
### Changed
- Added video notes for functions and for loops in [`AP-CSP-Notes-Q2.md`](notes/AP-CSP-Notes-Q2.md) with examples.

## [2026-11-27]
### Added
- [`Python/misc/side-projects/terminal-games/digit_game.py`](Python/misc/side-projects/terminal-games/digit_game.py): a constant digit-guessing game for constants like pi, e, phi, root 2, etc. --> `v.1.0.0`
### Changed
- Added orange and dark grey to the ANSI directory in [`Python/misc/side-projects/ui-helper/ansi.py`](Python/misc/side-projects/ui-helper/ansi.py).

## [2026-11-25]
### Changed
- Finished [`Q2-midterm-reflection.md`](notes/misc/Q2-midterm-reflection.md) with all 25 questions.

## [2026-11-19]
### Changed
- Updated [`Q2-midterm-reflection.md`](notes/misc/Q2-midterm-reflection.md) to add Q5 and Q6.

## [2026-11-18]
### Added
- [`notes/misc/Q2-midterm-reflection.md`](notes/misc/Q2-midterm-reflection.md) for test corrections for Q1-4.

## [2026-11-13]
### Changed
- Refactored some of the responses in [`Ethical-Uses-of-AI.md`](notes/Worksheets/Ethical-Uses-of-AI.md).

## [2026-11-10]
### Changed
- Updated [`AP-CSP-Notes-Q2.md`](notes/AP-CSP-Notes-Q2.md) to include review of `while` loops.

## [2026-11-09]
### Added
- [`notes/Worksheets/Ethical-Uses-of-AI-sub-work.md`](notes/Worksheets/Ethical-Uses-of-AI-sub-work.md) sub work; completed all of the scenarios and PSQs.

## [2026-11-06]
### Added
- [`changelog.md`](changelog.md) was added to isolate changes in the `ap-csp-python` repo in a separate file for readability.
### Changed
- Updated folder names to replace spaces with hyphenated names.

## [2026-11-05]
### Added
- [`notes/Worksheets/Ethical-Uses-of-AI.md`](notes/Worksheets/Ethical-Uses-of-AI.md), covering classroom activities on the ethical uses of AI.

## [2026-11-04]
### Added
- `Fridays/10-30-26/home_security.py` (Individual Contest 3 part 2).
- `Fridays/10-30-26/movie_ticket.py` (Individual Contest 3 part 2).
- `Fridays/10-30-26/waterpark.py` (Individual Contest 3 part 2).
### Changed
- Updated `Fridays/10-30-26/` directory structure to host contest submissions.

## [2026-10-29]
### Added
- Created `3.5 Boolean Logic/` directory.
### Changed
- Updated [`AP-CSP-Notes-Q2.md`](notes/AP-CSP-Notes-Q2.md) with additional nested condition practices.

## [2026-10-28]
### Changed
- Updated [`AP-CSP-Notes-Q2.md`](notes/AP-CSP-Notes-Q2.md) with nested if-else programming practice logs.

## [2026-10-27]
### Changed
- Updated [`AP-CSP-Notes-Q2.md`](notes/AP-CSP-Notes-Q2.md) with regular conditional syntax practice logs.

## [2026-10-26]
### Added
- [`.gitignore`](.gitignore) file to eliminate tracking local cache and editor clutter.

## [2026-10-21]
### Changed
- Updated [`rand_num.py`](Python/misc/side-projects/terminal-games/rand_num.py) to lower print verbosity and increase algorithm performance. --> `v.1.1.1`

## [2026-10-20]
### Changed
- Corrected syntax on broken code blocks inside [`AP-CSP-Notes-Q1.md`](notes/AP-CSP-Notes-Q1.md).

## [2026-10-16]
### Added
- [`notes/AP-CSP-Notes-Q2.md`](notes/AP-CSP-Notes-Q2.md) to start tracking second-quarter concepts.
### Changed
- Renamed `notes/AP-CSP-Notes.md` --> [`AP-CSP-Notes-Q1.md`](notes/AP-CSP-Notes-Q1.md) to split lecture tracking by quarter for better readability.

## [2026-10-15]
### Changed
- Updated [`AP-CSP-Notes-Q1.md`](notes/AP-CSP-Notes-Q1.md) to add an internal index directory structure.

## [2026-10-14]
### Changed
- Updated [`AP-CSP-Notes-Q1.md`](notes/AP-CSP-Notes-Q1.md) with truth tables and logic verification charts.

## [2026-10-13]
### Changed
- Updated [`AP-CSP-Notes-Q1.md`](notes/AP-CSP-Notes-Q1.md) with Boolean expression principles (`not`, `and`, `or`).

## [2026-10-10]
### Changed
- Updated [`rand_num.py`](Python/misc/side-projects/terminal-games/rand_num.py) with custom search implementations (Binary, Linear, and Bogo search). --> `v.1.1.0`

## [2026-10-07]
### Changed
- Updated [`AP-CSP-Notes-Q1.md`](notes/AP-CSP-Notes-Q1.md) with manual array execution tracking and loop matrix analysis.

## [2026-10-06]
### Changed
- Updated [`AP-CSP-Notes-Q1.md`](notes/AP-CSP-Notes-Q1.md) with error profiling logs regarding `while True` statements.

## [2026-10-05]
### Added
- [`Python/misc/side-projects/ui-helper/typewriter.py`](Python/misc/side-projects/ui-helper/typewriter.py) to experiment with time delays and standard stream parameters. --> `v.1.0.0`
### Changed
- Fixed [`rand_num.py`](Python/misc/side-projects/terminal-games/rand_num.py) by removing one space in a `for` loop --> `v.1.0.1`

## [2026-10-04]
### Added
- Created [`Python/misc/side-projects`](Python/misc/side-projects/) workspace directory.
- Created [`Python/misc/side-projects/terminal-games/rand_num.py`](Python/misc/side-projects/terminal-games/rand_num.py), which lets users play a higher/lower number-guessing game or generate random numbers within custom bounds, then return to the menu or quit. --> `v.1.0.0`
### Changed
- Updated `3.10 Lists/scenario2_cont_list.py` to include functional docstrings.

## [2026-10-02]
### Changed
- Updated `3.10 Lists/scenario2_cont_list.py` with quality-of-life adjustments.

## [2026-10-01]
### Added
- `3.10 Lists/ansi.py` for text formatting and styling parameters.
### Changed
- Updated `3.10 Lists/scenario2_cont_list.py` for architectural debugging adjustments.

## [2026-09-30]
### Added
- Created `3.10 Lists/` directory.
- `3.10 Lists/scenario2_cont_list.py` for the introductory lists lecture.
### Changed
- Updated [`AP-CSP-Notes-Q1.md`](notes/AP-CSP-Notes-Q1.md) with primitive sequence data structures tracking.

## [2026-09-29] - Major Repo Update
### Added
- `3.7 Nested If-Else Statements/scenario2_cont.py` as an advanced functional iteration of the original script.
### Changed
- Restructured overall repository architecture to isolate files under specific unit module folders.
### Deleted
- Flattened root tracking directories: `selection/` and `loops/`.

## [2026-09-28]
### Added
- Created `loops/` directory.
- `loops/scenario1.py`
- `loops/scenario2.py`
- `loops/random_riddles.py`

## [2026-09-26]
### Added
- Created `misc/` folder.
- `misc/match.py`
- `misc/raise.py`

## [2026-09-24]
### Added
- `ticket_prices.py` (Individual Contest 2).
- `internet_layers.py` (Individual Contest 2).
- `letter_grades.py` (Individual Contest 2).
### Changed
- Updated [`AP-CSP-Notes-Q1.md`](notes/AP-CSP-Notes-Q1.md).
### Deleted
- `receipt_total.py`.

## [2026-09-23]
### Added
- `even_or_odd.py` introducing the Modulo (`%`) operator.
- `even_odd_clean.py`
- `receipt_total.py`

## [2026-09-22]
### Changed
- Updated `notes/AP-CSP-Notes.md` with comparative studies of `IPv4` and `IPv6` mechanics.

## [2026-09-21]
### Changed
- Updated `notes/AP-CSP-Notes.md` with reference specifications detailing standard Internet protocol layer abstractions.

## [2026-09-18]
### Added
- Created `Worksheets/` folder.
- `Worksheets/If-Then-Else Worksheet.md`
### Changed
- Updated `notes/AP-CSP-Notes.md` with detailed multi-condition code paths.

## [2026-09-16]
### Added
- `grade_converter.py`
- `single_line_code.py`

## [2026-09-15]
### Added
- [`notes/AP-CSP-Vocab.md`](notes/AP-CSP-Vocab.md) covering introductory Internet terminology.

## [2026-09-14]
### Added
- Created [`notes`](notes/) folder.
- [`notes/AP-CSP-Notes-Q1.md`](notes/AP-CSP-Notes-Q1.md)
- `check_drink_driving_status.py`

## [2026-09-11]
### Added
- Initialized `AP-CSP-Python` repository workspace.
- Created root folders: `selection/` and `Fridays/`.
- `soccer_score.py`
- `bank_balance.py`
- `helloname.py`
