# triz-crucible Technical Specification

**Version:** `1.0.1`  
**License:** `Apache-2.0`  
**Package:** `triz_crucible`

## 1. Problem & Scope

Break engineering deadlocks where improving one metric degrades another: Altshuller 39x39 TRIZ contradiction resolver, Ideal Final Result (IFR) ideality scorer, 5-stage Metis protocol, MVE slicer, and Atlas traceability gate.

## 2. Module Architecture

- **`engine.py`**: Core solvers (`decode_contradiction`, `compile_ifr`, `run_metis_protocol`, `reduce_to_mve`, `verify_atlas_links`).
- **`models.py`**: Typed models (`SeparationAxis`, `InventivePrinciple`, `ContradictionResolution`, `IfrResult`, `MetisProtocolResult`, `MveSliceResult`, `AtlasLinkReport`).
- **`cli.py` & `mcp_server.py`**: CLI (`decode`, `ifr`, `metis`, `mve`, `atlas`, `selftest`, `version`) and MCP server.

## 3. CLI & MCP Interface

- **CLI binary:** `triz-crucible` (subcommands: `decode`, `ifr`, `metis`, `mve`, `atlas`, `selftest`, `version`)
- **MCP server:** `triz-crucible-mcp` (stdio JSON-RPC 2.0, protocol `2026-07-28`)

## 4. Invariants

- Zero third-party runtime dependencies (`dependencies = []`).
- Deterministic outputs for identical inputs.
- Strict type checking (`mypy --strict`) and zero-warning test suite (`pytest -q`).
