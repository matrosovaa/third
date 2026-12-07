"""Консольный ассемблер УВМ: JSON-программа в двоичный машинный код."""

import argparse
import os
import sys

from encoder import assemble, format_bytes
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


def write_binary(path, chunks):
    """Записывает машинный код в файл, создавая каталог при нужде."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "wb") as target:
        target.write(b"".join(chunks))


def print_bytes(chunks):
    """Печатает байты каждой команды на отдельной строке."""
    for chunk in chunks:
        print(format_bytes(chunk))


def main(argv=None):
    """Точка входа: возвращает код завершения."""
    args = build_parser().parse_args(argv)
    try:
        program = load_program(args.source)
        chunks = assemble(program)
        write_binary(args.output, chunks)
    except (AssemblerError, OSError) as error:
        print(f"Ошибка: {error}", file=sys.stderr)
        return EXIT_ERROR
    print(f"Ассемблировано команд: {len(chunks)}")
    if args.test:
        print_bytes(chunks)
    return EXIT_OK


if __name__ == "__main__":
    sys.exit(main())
