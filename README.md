# triz-contradiction-metis-crucible

[![CI](https://github.com/skupriienko/triz-contradiction-metis-crucible/actions/workflows/ci.yml/badge.svg)](https://github.com/skupriienko/triz-contradiction-metis-crucible/actions/workflows/ci.yml) ![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg) ![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-green.svg)

Zero-dependency Altshuller 39x39 TRIZ contradiction decoder, physical separation & IFR compiler, and MVE reducer.

## Why It Exists & Architecture

Engineering trade-offs often stall in compromise thinking instead of resolving underlying physical or technical contradictions. `triz-contradiction-metis-crucible` encodes the 39x39 Altshuller contradiction matrix, compiles Ideal Final Result (IFR) specifications, drives structured problem-solving protocols, and reduces designs to Minimum Viable Embodiments (MVE).

### Module Layout

- `triz.py` — 39x39 TRIZ contradiction decoder and 40 inventive principles lookup.
- `ifr.py` — Physical separation and Ideal Final Result (IFR) compiler.
- `metis.py` — Structured protocol driver and MVE reducer.
- `atlas.py` — Principle cross-linking and atlas mapping.
- `cli.py` & `mcp_server.py` — CLI (`decode`, `ifr`, `metis`, `mve`, `atlas`, `selftest`) and MCP server.

## Installation

```bash
pip install "git+https://github.com/skupriienko/triz-contradiction-metis-crucible.git"
```

## Quickstart

### CLI

```bash
triz-contradiction-metis-crucible decode --improving 9 --worsening 2
triz-contradiction-metis-crucible ifr --goal "Zero-latency validation"
triz-contradiction-metis-crucible selftest
```

Available CLI subcommands: `decode`, `ifr`, `metis`, `mve`, `atlas`, `selftest`, `version`.

### Python API

```python
from triz_contradiction_metis_crucible.triz import decode_contradiction

principles = decode_contradiction(improving=9, worsening=2)
print(principles)
```

### MCP Server (Stdio JSON-RPC 2.0)

```json
{
  "mcpServers": {
    "triz-contradiction-metis-crucible": {
      "command": "triz-contradiction-metis-crucible-mcp",
      "args": []
    }
  }
}
```

Exposed MCP tools: `triz_decode_contradiction`, `triz_compile_ifr`, `metis_drive_protocol`, `embodiment_reduce_mve`, `atlas_link_principles`.

All MCP tools communicate over newline-delimited JSON-RPC 2.0 on `stdio` with deterministic outputs and zero external network calls.

## Development & Verification

```bash
pytest -q
```

See [SECURITY.md](SECURITY.md) for vulnerability reporting.

## License

Licensed under **Apache-2.0**. See [LICENSE](LICENSE) for details.
