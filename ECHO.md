# Echo 1.0

Echo is a 16-bit typed record format for contextual data.

## Word format

```text
[tag:4][field_id:4][value:8]
```

## Tags

| Tag | Domain |
|---|---|
| `0000` | Scalar |
| `0001` | Time |
| `0010` | Space |
| `0011` | Symbol |
| `0100` | Astronomy |
| `0101` | Robotics |
| `0110` | Bioengineering |
| `0111` | Security |
| `1000` | Quantum physics |
| `1001` | Philosophy |
| `1010` | Numerology |
| `1011` | Language |
| `1100` | Device |
| `1101` | Protocol |
| `1110` | Reserved |
| `1111` | Reserved |

## Required metadata

Scientific or operational values should include:

- Units
- Coordinate or reference frame
- Source and provenance
- Observation or generation time
- Uncertainty or precision
- Schema version
- Validation status

Symbolic, fictional, religious, occult, or narrative values must be explicitly marked as interpretations, not scientific measurements.
