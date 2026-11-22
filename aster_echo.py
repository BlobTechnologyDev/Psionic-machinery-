"""A minimal, sandboxed interpreter for the Aster/Echo format."""


def decode_word(word: str) -> tuple[int, int, int]:
    if len(word) != 16 or any(bit not in "01" for bit in word):
        raise ValueError("A 16-bit binary string is required")
    return int(word[:4], 2), int(word[4:8], 2), int(word[8:], 2)


def run(aster_words: list[str], echo_words: list[str]) -> list[int]:
    echo = [decode_word(word) for word in echo_words]
    registers = [0] * 16
    comparison = 0
    instruction_pointer = 0
    virtual_tick = 0
    output: list[int] = []

    while instruction_pointer < len(aster_words):
        opcode, register, argument = decode_word(aster_words[instruction_pointer])
        instruction_pointer += 1

        if opcode == 0:
            if register != 0 or argument != 0:
                raise ValueError("HALT operands must be zero")
            break
        if opcode == 1:
            registers[register] = argument
        elif opcode == 2:
            registers[register] = (registers[register] + argument) & 0xFF
        elif opcode == 3:
            registers[register] = (registers[register] - argument) & 0xFF
        elif opcode == 4:
            if argument >= len(echo):
                raise ValueError("Echo record index out of range")
            registers[register] = echo[argument][2]
        elif opcode == 6:
            if argument != 0:
                raise ValueError("EMIT argument must be zero")
            output.append(registers[register])
        elif opcode == 7:
            comparison = (registers[register] > argument) - (registers[register] < argument)
        elif opcode == 8:
            if argument >= len(aster_words):
                raise ValueError("Jump target out of range")
            instruction_pointer = argument
        elif opcode == 9:
            if comparison == 0:
                instruction_pointer = argument
        elif opcode == 10:
            if comparison < 0:
                instruction_pointer = argument
        elif opcode == 11:
            if argument != 0:
                raise ValueError("TICK argument must be zero")
            registers[register] = virtual_tick & 0xFF
            virtual_tick += 1
        elif opcode == 12:
            registers[register] = (registers[register] << argument) & 0xFF
        elif opcode == 13:
            registers[register] >>= argument
        elif opcode == 14:
            registers[register] &= argument
        else:
            raise ValueError("Reserved opcode")

    return output


if __name__ == "__main__":
    echo = ["0100000100101010"]  # astronomy, field 1, value 42
    program = [
        "0100000000000000",  # LOAD R0, Echo[0]
        "0010000000000011",  # ADD 3 to R0
        "0110000000000000",  # EMIT R0
        "0000000000000000",  # HALT
    ]
    print(run(program, echo))
