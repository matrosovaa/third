"""Тесты консольного интерфейса ассемблера (этап 1)."""

import contextlib
import io
import tempfile
import unittest
from pathlib import Path

import assembler

EXAMPLE = Path(__file__).resolve().parent.parent / "examples/spec_tests.json"
EXPECTED_LINES = ["A=4, B=164", "A=0, B=564", "A=1, B=690", "A=6, B=101"]


def run_cli(args):
    """Запускает ассемблер и возвращает код выхода и вывод."""
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer):
        code = assembler.main(args)
    return code, buffer.getvalue()


class CliTest(unittest.TestCase):
    """Проверка режима тестирования и обработки ошибок."""

    def test_test_mode_prints_fields(self):
        code, output = run_cli([str(EXAMPLE), "unused.bin", "--test"])
        self.assertEqual(code, assembler.EXIT_OK)
        self.assertEqual(output.splitlines(), EXPECTED_LINES)

    def test_quiet_without_test_mode(self):
        code, output = run_cli([str(EXAMPLE), "unused.bin"])
        self.assertEqual(code, assembler.EXIT_OK)
        self.assertEqual(output, "")

    def test_missing_source(self):
        with tempfile.TemporaryDirectory() as folder:
            missing = str(Path(folder) / "none.json")
            with contextlib.redirect_stderr(io.StringIO()):
                code, _ = run_cli([missing, "unused.bin"])
        self.assertEqual(code, assembler.EXIT_ERROR)


if __name__ == "__main__":
    unittest.main()
