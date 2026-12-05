import argparse
import os
import runpy
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def run(year, day, part):
    """Run the solution script for the given year, day and part."""
    day_dir = ROOT / str(year) / f"Day{int(day):02d}"
    if not day_dir.is_dir():
        raise FileNotFoundError(f"No folder found: {day_dir}")

    matches = sorted(day_dir.glob(f"*Part{int(part):02d}.py"))
    if not matches:
        raise FileNotFoundError(f"No Part{int(part):02d} script found in {day_dir}")
    script = matches[0]

    # Scripts read their input files relative to the current directory,
    # so run them from inside the day's folder.
    original_cwd = os.getcwd()
    os.chdir(day_dir)
    try:
        runpy.run_path(str(script), run_name="__main__")
    finally:
        os.chdir(original_cwd)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run an Advent of Code solution")
    parser.add_argument("--year", type=int, required=True)
    parser.add_argument("--day", type=int, required=True)
    parser.add_argument("--part", type=int, required=True, choices=[1, 2])
    args = parser.parse_args()
    run(args.year, args.day, args.part)
