"""Спецификация учебной виртуальной машины (вариант 16)."""

from dataclasses import dataclass

OPCODE_BITS = 3
BYTE_ORDER = "little"


@dataclass(frozen=True)
class CommandSpec:
    """Формат одной команды: код операции, операнд и размер в байтах."""

    name: str
    opcode: int
    operand_key: str
    operand_bits: int
    size: int

    @property
    def max_operand(self):
        """Наибольшее значение, которое помещается в поле B."""
        return (1 << self.operand_bits) - 1


@dataclass(frozen=True)
class Instruction:
    """Команда во внутреннем представлении: значения полей A и B."""

    field_a: int
    field_b: int

    def __str__(self):
        return f"A={self.field_a}, B={self.field_b}"


COMMANDS = (
    CommandSpec("load_const", 4, "value", 31, 5),
    CommandSpec("read", 0, "address", 11, 2),
    CommandSpec("write", 1, "address", 11, 2),
    CommandSpec("eq", 6, "address", 11, 2),
)

BY_NAME = {spec.name: spec for spec in COMMANDS}
BY_OPCODE = {spec.opcode: spec for spec in COMMANDS}
