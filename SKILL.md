---
name: triz-contradiction-metis-crucible
description: Zero-dependency Altshuller 39x39 TRIZ Contradiction Decoder, 40 Inventive Principles, Physical Separation & IFR Compiler, Metis BWI Protocol Driver, Embodiment MVE Reducer, and Atlas Linker with CLI and MCP 2026-07-28 stdio server.
---

# `triz-contradiction-metis-crucible`

Core BWI/TRIZ invention engine (OSS Apache-2.0) combining Contradiction Decoder (39x39 + 40 Principles + Physical Separation + IFR), Metis protocol driver, Embodiment MVE reducer, and Atlas principle-to-module linker.

## CLI Usage

```bash
triz-contradiction-metis-crucible decode --improving 9 --worsening 27 --json
triz-contradiction-metis-crucible ifr --system "CI pipeline" --benefit "zero-latency checks" --cost "compute" --json
triz-contradiction-metis-crucible metis --problem "..." --json
triz-contradiction-metis-crucible mve path/to/features.json --budget 10 --json
triz-contradiction-metis-crucible atlas path/to/links.json --json
triz-contradiction-metis-crucible selftest --json
triz-contradiction-metis-crucible version --json
```

## MCP Server (`2026-07-28` stdio JSON-RPC 2.0)

Start via `triz-contradiction-metis-crucible-mcp` (4 MiB frame guard). Exposed tools:
- `triz_decode_contradiction`: Resolve 39x39 Technical Contradiction or Physical Separation strategy.
- `triz_compile_ifr`: Compile an Ideal Final Result (IFR) statement and ideality ratio.
- `metis_drive_protocol`: Execute the 5-stage Metis BWI invention protocol.
- `embodiment_reduce_mve`: Select the highest-value vertical-slice MVE within an effort budget.
- `atlas_link_principles`: Verify principle-to-module traceability and detect orphan principles.
