"""Тесты машинного кода: байтовые последовательности из спецификации."""

import unittest

from encoder import assemble, encode_instruction, format_bytes
from isa import Instruction

SPEC_BYTES = (
    (Instruction(4, 164), bytes([0x24, 0x05, 0x00, 0x00, 0x00])),
    (Instruction(0, 564), bytes([0xA0, 0x11])),
    (Instruction(1, 690), bytes([0x91, 0x15])),
    (Instruction(6, 101), bytes([0x2E, 0x03])),
)


class EncoderTest(unittest.TestCase):
    """Каждая команда кодируется в байты из спецификации."""

    def test_spec_vectors(self):
        for instruction, expected in SPEC_BYTES:
            with self.subTest(instruction=str(instruction)):
                self.assertEqual(encode_instruction(instruction), expected)

    def test_command_sizes(self):
        sizes = [len(chunk) for chunk in assemble(i for i, _ in SPEC_BYTES)]
        self.assertEqual(sizes, [5, 2, 2, 2])

    def test_max_operands_fit(self):
        self.assertEqual(
            encode_instruction(Instruction(4, 2 ** 31 - 1)),
            bytes([0xFC, 0xFF, 0xFF, 0xFF, 0x03]),
        )
        self.assertEqual(
            encode_instruction(Instruction(0, 2047)), bytes([0xF8, 0x3F])
        )

    def test_format_bytes(self):
        text = format_bytes(bytes([0x24, 0x05, 0x00, 0xA0]))
        self.assertEqual(text, "0x24, 0x05, 0x00, 0xA0")


if __name__ == "__main__":
    unittest.main()
