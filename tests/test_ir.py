"""Тесты внутреннего представления: векторы из спецификации УВМ."""

import json
import unittest

from errors import AssemblerError
from isa import Instruction
from reader import parse_program

SPEC_VECTORS = (
    ({"op": "load_const", "value": 164}, Instruction(4, 164)),
    ({"op": "read", "address": 564}, Instruction(0, 564)),
    ({"op": "write", "address": 690}, Instruction(1, 690)),
    ({"op": "eq", "address": 101}, Instruction(6, 101)),
)

BAD_ITEMS = (
    {"op": "nop"},
    {"op": 7},
    {"address": 1},
    {"op": "read"},
    {"op": "read", "address": 1, "value": 2},
    {"op": "read", "address": 2048},
    {"op": "read", "address": -1},
    {"op": "read", "address": "5"},
    {"op": "read", "address": True},
    {"op": "read", "address": 1.5},
    {"op": "load_const", "value": 2 ** 31},
    "read",
)


def to_text(items):
    """Сериализует список команд в JSON."""
    return json.dumps(items)


class SpecVectorsTest(unittest.TestCase):
    """Каждая команда из спецификации даёт ожидаемые поля A и B."""

    def test_single_commands(self):
        for item, expected in SPEC_VECTORS:
            with self.subTest(item=item):
                self.assertEqual(parse_program(to_text([item])), [expected])

    def test_whole_program(self):
        items = [item for item, _ in SPEC_VECTORS]
        expected = [instruction for _, instruction in SPEC_VECTORS]
        self.assertEqual(parse_program(to_text(items)), expected)

    def test_boundary_operands(self):
        items = [
            {"op": "load_const", "value": 2 ** 31 - 1},
            {"op": "read", "address": 2047},
            {"op": "write", "address": 0},
        ]
        program = parse_program(to_text(items))
        self.assertEqual(program[0].field_b, 2 ** 31 - 1)
        self.assertEqual(program[1].field_b, 2047)

    def test_fields_text(self):
        self.assertEqual(str(Instruction(4, 164)), "A=4, B=164")


class InvalidProgramTest(unittest.TestCase):
    """Некорректные программы отклоняются с AssemblerError."""

    def test_bad_commands(self):
        for item in BAD_ITEMS:
            with self.subTest(item=item):
                with self.assertRaises(AssemblerError):
                    parse_program(to_text([item]))

    def test_bad_root(self):
        for text in ("[]", "{}", "42", "не json", ""):
            with self.subTest(text=text):
                with self.assertRaises(AssemblerError):
                    parse_program(text)

    def test_error_has_command_number(self):
        text = to_text([{"op": "read", "address": 1}, {"op": "nop"}])
        with self.assertRaisesRegex(AssemblerError, "№2"):
            parse_program(text)


if __name__ == "__main__":
    unittest.main()
