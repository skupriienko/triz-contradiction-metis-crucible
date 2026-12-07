# TRIZ Contradiction & Metis Crucible (`triz-contradiction-metis-crucible`)

[![OSS License](https://img.shields.io/static/v1?label=OSS%20License&message=Apache-2.0&color=blue)](LICENSE)
[![Python](https://img.shields.io/static/v1?label=Python&message=3.11%2B&color=blue)](pyproject.toml)

Zero-dependency TRIZ & BWI invention engine (**OSS Apache-2.0**) consolidating 4 core ideas:

1. **Contradiction Decoder**: 39x39 Altshuller Technical Contradiction Matrix lookup across all 39 engineering parameters & 40 Inventive Principles, Physical Contradiction separation (`TIME`, `SPACE`, `SCALE`, `CONDITION`), and Ideal Final Result (**IFR**) compiler.
2. **Metis Protocol Driver**: 5-stage BWI Manifesto protocol (`DECONSTRUCT` -> `CONTRADICTION` -> `IFR` -> `PRINCIPLES` -> `MVE`).
3. **Embodiment Partner**: Greedy value/effort vertical-slice MVE reducer within a fixed effort budget.
4. **Atlas Linker**: Principle-to-module traceability verifier detecting unlinked principles or uncovered modules.

## Quickstart

```bash
triz-contradiction-metis-crucible selftest --json
triz-contradiction-metis-crucible decode --improving 9 --worsening 27 --json
triz-contradiction-metis-crucible version --json
triz-contradiction-metis-crucible-mcp
```
