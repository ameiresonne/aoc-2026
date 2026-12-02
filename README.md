# Advent of Code 2026

My solutions for [Advent of Code 2026](https://adventofcode.com/2026), in Python. One folder per day (`1/`, `2/`, ...).

## Setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -e .
Copy-Item .env.example .env
```

Then put your session token in `.env`:

```
AOC_SESSION=53616c7465645f5f...
```

To get the token: log in on adventofcode.com, open DevTools > Application > Cookies > `https://adventofcode.com`, and copy the value of the `session` cookie. `.env` is git-ignored, so the token never gets committed.

## Fetching input

```python
from shared import get_input

puzzle_input = get_input(2)  # day 2 of 2026
```

`get_input(day, year=2026)` downloads `https://adventofcode.com/<year>/day/<day>/input` the first time and caches it in `<day>/input_<day>.txt`. Later calls read the file, so the AoC servers only get hit once per day. The trailing newline is stripped. Cached inputs are git-ignored, because AoC asks people not to share them. Delete the file if you need to download it again.

## Running a solution

With the venv active:

```powershell
python 2\part_1.py
python 2\part_2.py
```

## Layout

```
.
├── 1/                 # day 1: part_1.py, part_2.py, test input (+ cached input)
├── 2/                 # day 2
├── ...                # other days
├── shared/            # helpers (get_input)
├── .env.example       # template for .env
└── pyproject.toml     # dependencies (requests, python-dotenv)
```
