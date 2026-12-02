import os
from pathlib import Path

import requests
from dotenv import load_dotenv

REPO_ROOT = Path(__file__).resolve().parent.parent
YEAR = 2026
USER_AGENT = "github.com/ameiresonne/aoc-2026 get_input"

load_dotenv(REPO_ROOT / ".env")


def get_input(day: int, year: int = YEAR) -> str:
    """Return the puzzle input for `day`, downloading it once and caching it in `<day>/input_<day>.txt`."""
    cache = REPO_ROOT / str(day) / f"input_{day}.txt"
    if cache.exists():
        return cache.read_text().rstrip("\n")

    token = os.getenv("AOC_SESSION")

    response = requests.get(
        f"https://adventofcode.com/{year}/day/{day}/input",
        cookies={"session": token},
        headers={"User-Agent": USER_AGENT},
        timeout=10,
    )
    response.raise_for_status()

    cache.parent.mkdir(parents=True, exist_ok=True)
    cache.write_text(response.text)
    return response.text.rstrip("\n")
