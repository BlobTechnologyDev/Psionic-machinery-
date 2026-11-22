# Aster 1.0

Aster is a 16-bit instructional language for a tiny virtual machine.

## Word format

```text
[opcode:4][register:4][argument:8]
```

## Opcodes

| Opcode | Name | Meaning |
|---|---|---|
| `0000` | HALT | Stop execution |
| `0001` | SET | Set a register to an immediate value |
| `0010` | ADD | Add an immediate value modulo 256 |
| `0011` | SUB | Subtract an immediate value modulo 256 |
| `0100` | LOAD | Load an Echo record by index |
| `0101` | STORE | Store a register into Echo memory |
| `0110` | EMIT | Append a register value to output |
| `0111` | COMPARE | Compare a register with an immediate value |
| `1000` | JUMP | Set the instruction pointer |
| `1001` | JUMP_IF_ZERO | Jump when the comparison status is zero |
| `1010` | JUMP_IF_NEGATIVE | Jump when the comparison status is negative |
| `1011` | TICK | Read and advance the virtual time counter |
| `1100` | SHIFT_LEFT | Shift a register left |
| `1101` | SHIFT_RIGHT | Shift a register right |
| `1110` | MASK | Apply an 8-bit mask |
| `1111` | RESERVED | Reserved for extensions |

## Safety model

Aster has no network, filesystem, process, or hardware-device instructions. It is sandboxed and platform-independent.
