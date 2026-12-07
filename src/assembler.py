"""Консольный ассемблер УВМ: JSON-программа во внутреннее представление."""

import argparse
import sys

from errors import AssemblerError
from reader import load_program

EXIT_OK = 0
EXIT_ERROR = 1


def build_parser():
    """Создаёт разбор аргументов командной строки."""
    parser = argparse.ArgumentParser(
        description="Ассемблер учебной виртуальной машины (вариант 16)"
    )
    parser.add_argument("source", help="путь к JSON-файлу с программой")
    parser.add_argument("output", help="путь к двоичному файлу-результату")
    parser.add_argument(
        "--test", action="store_true", help="режим тестирования"
    )
    return parser


def print_intermediate(program):
    """Печатает поля и значения каждой команды."""
    for instruction in program:
        print(instruction)


def main(argv=None):
    """Точка входа: возвращает код завершения."""
    args = build_parser().parse_args(argv)
    try:
        program = load_program(args.source)
    except (AssemblerError, OSError) as error:
        print(f"Ошибка: {error}", file=sys.stderr)
        return EXIT_ERROR
    if args.test:
        print_intermediate(program)
    return EXIT_OK


if __name__ == "__main__":
    sys.exit(main())
