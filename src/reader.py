"""Чтение программы на JSON-ассемблере во внутреннее представление."""

import json

from errors import AssemblerError
from isa import BY_NAME, Instruction

OP_KEY = "op"
MIN_OPERAND = 0
FIRST_NUMBER = 1


def command_error(number, message):
    """Создаёт ошибку с номером команды в программе."""
    return AssemblerError(f"команда №{number}: {message}")


def load_program(path):
    """Читает файл с программой и возвращает список команд."""
    try:
        with open(path, encoding="utf-8") as source:
            text = source.read()
    except UnicodeDecodeError as error:
        raise AssemblerError(f"файл не в кодировке UTF-8: {error}") from error
    return parse_program(text)


def parse_program(text):
    """Разбирает JSON-текст программы в список команд."""
    try:
        data = json.loads(text)
    except json.JSONDecodeError as error:
        raise AssemblerError(f"некорректный JSON: {error}") from error
    if not isinstance(data, list) or not data:
        raise AssemblerError("программа должна быть непустым JSON-массивом")
    numbered = enumerate(data, start=FIRST_NUMBER)
    return [parse_instruction(item, number) for number, item in numbered]


def parse_instruction(item, number):
    """Переводит один JSON-объект в команду внутреннего представления."""
    if not isinstance(item, dict):
        raise command_error(number, "команда должна быть JSON-объектом")
    spec = find_spec(item, number)
    return Instruction(spec.opcode, read_operand(item, spec, number))


def find_spec(item, number):
    """Находит описание команды по полю op."""
    if OP_KEY not in item:
        raise command_error(number, f"нет поля {OP_KEY!r}")
    name = item[OP_KEY]
    if not isinstance(name, str) or name not in BY_NAME:
        raise command_error(number, f"неизвестная операция {name!r}")
    return BY_NAME[name]


def read_operand(item, spec, number):
    """Проверяет поля команды и возвращает значение операнда."""
    extra = set(item) - {OP_KEY, spec.operand_key}
    if extra:
        raise command_error(number, f"лишние поля: {sorted(extra)}")
    if spec.operand_key not in item:
        raise command_error(number, f"нет поля {spec.operand_key!r}")
    value = item[spec.operand_key]
    if isinstance(value, bool) or not isinstance(value, int):
        raise command_error(number, f"{spec.operand_key!r}: нужно целое число")
    if not MIN_OPERAND <= value <= spec.max_operand:
        raise command_error(
            number,
            f"{spec.operand_key!r}: допустимо от {MIN_OPERAND} "
            f"до {spec.max_operand}, получено {value}",
        )
    return value
