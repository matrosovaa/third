"""Тесты консольного интерфейса ассемблера (этапы 1 и 2)."""

import contextlib
import io
import tempfile
import unittest
from pathlib import Path

import assembler

EXAMPLE = Path(__file__).resolve().parent.parent / "examples/spec_tests.json"
EXPECTED_BINARY = bytes(
    [0x24, 0x05, 0x00, 0x00, 0x00, 0xA0, 0x11, 0x91, 0x15, 0x2E, 0x03]
)
EXPECTED_OUTPUT = [
    "Ассемблировано команд: 4",
    "0x24, 0x05, 0x00, 0x00, 0x00",
    "0xA0, 0x11",
    "0x91, 0x15",
    "0x2E, 0x03",
]


def run_cli(args):
    """Запускает ассемблер и возвращает код выхода и вывод."""
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer):
        code = assembler.main(args)
    return code, buffer.getvalue()


class CliTest(unittest.TestCase):
    """Проверка записи файла, режима тестирования и ошибок."""

    def test_binary_file_matches_spec(self):
        with tempfile.TemporaryDirectory() as folder:
            target = Path(folder) / "nested" / "program.bin"
            code, _ = run_cli([str(EXAMPLE), str(target)])
            self.assertEqual(code, assembler.EXIT_OK)
            self.assertEqual(target.read_bytes(), EXPECTED_BINARY)

    def test_prints_command_count(self):
        with tempfile.TemporaryDirectory() as folder:
            target = str(Path(folder) / "program.bin")
            _, output = run_cli([str(EXAMPLE), target])
        self.assertEqual(output.splitlines(), EXPECTED_OUTPUT[:1])

    def test_test_mode_prints_bytes(self):
        with tempfile.TemporaryDirectory() as folder:
            target = str(Path(folder) / "program.bin")
            _, output = run_cli([str(EXAMPLE), target, "--test"])
        self.assertEqual(output.splitlines(), EXPECTED_OUTPUT)

    def test_missing_source(self):
        with tempfile.TemporaryDirectory() as folder:
            missing = str(Path(folder) / "none.json")
            target = str(Path(folder) / "program.bin")
            with contextlib.redirect_stderr(io.StringIO()):
                code, _ = run_cli([missing, target])
            self.assertEqual(code, assembler.EXIT_ERROR)
            self.assertFalse(Path(target).exists())

    def test_invalid_program_keeps_no_output(self):
        with tempfile.TemporaryDirectory() as folder:
            source = Path(folder) / "bad.json"
            source.write_text('[{"op": "nop"}]', encoding="utf-8")
            target = Path(folder) / "program.bin"
            with contextlib.redirect_stderr(io.StringIO()):
                code, _ = run_cli([str(source), str(target)])
            self.assertEqual(code, assembler.EXIT_ERROR)
            self.assertFalse(target.exists())


if __name__ == "__main__":
    unittest.main()
