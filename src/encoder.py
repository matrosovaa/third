"""Преобразование команд из внутреннего представления в машинный код."""

from isa import BY_OPCODE, BYTE_ORDER, OPCODE_BITS


def encode_instruction(instruction):
    """Упаковывает команду в байты: A в младших битах, дальше поле B."""
    spec = BY_OPCODE[instruction.field_a]
    word = instruction.field_a | (instruction.field_b << OPCODE_BITS)
    return word.to_bytes(spec.size, BYTE_ORDER)


def assemble(program):
    """Переводит программу в список байтовых представлений команд."""
    return [encode_instruction(instruction) for instruction in program]


def format_bytes(code):
    """Форматирует байты как в спецификации: 0x24, 0x05, 0x00."""
    return ", ".join(f"0x{byte:02X}" for byte in code)
