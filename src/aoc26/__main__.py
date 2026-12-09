from importlib import import_module
from sys import argv, exit


def day_caller(day: int | None) -> None:
    print("successful day call for", day)
    day_mod = import_module('day01')
    day_mod.part1('hello')


def main() -> None:
    args = argv[1:]
    args_len = len(args)
    if args_len != 1:
        print("error: wrong number of arguments")
        print("usage: uv run aoc <day_number>")
        exit(1);
    day_string = args[0]
    if day_string.isdigit() == False:
        print("error: day_number must be a plain positive number")
        print("usage: uv run aoc <day_number>")
        exit(1);
    day_number = int(day_string)
    num_of_aoc_days = 12
    if day_number <= 0 or day_number >= num_of_aoc_days:
        print(f"error: day_number must be between 1-{num_of_aoc_days}")
        print("usage: uv run aoc <day_number>")
        exit(1);
    day_caller(day_number)

if __name__ == "__main__":
    main()
