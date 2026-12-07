"""Integration tests for CLI commands and MCP 2026-07-28 stdio JSON-RPC 2.0 server."""

from __future__ import annotations

import io
import json
from pathlib import Path

from triz_contradiction_metis_crucible.cli import main as cli_main
from triz_contradiction_metis_crucible.mcp_server import MCP_PROTOCOL_VERSION, serve_stdio


def test_cli_end_to_end(tmp_path: Path, capsys: object) -> None:
    feats_path = tmp_path / "features.json"
    feats_path.write_text(json.dumps([{"name": "core", "value": 10, "effort": 2}]), encoding="utf-8")
    atlas_path = tmp_path / "atlas.json"
    atlas_path.write_text(
        json.dumps({"principle_ids": [11], "modules": ["engine.py"], "links": {"engine.py": [11]}}),
        encoding="utf-8",
    )

    assert cli_main(["selftest", "--json"]) == 0
    assert cli_main(["version", "--json"]) == 0
    assert cli_main(["decode", "--improving", "9", "--worsening", "27", "--json"]) == 0
    assert cli_main(["ifr", "--system", "Build", "--benefit", "speed", "--json"]) == 0
    assert cli_main(["metis", "--problem", "Slow CI", "--json"]) == 0
    assert cli_main(["mve", str(feats_path), "--budget", "5", "--json"]) == 0
    assert cli_main(["atlas", str(atlas_path), "--json"]) == 0

    captured = capsys.readouterr()  # type: ignore[attr-defined]
    assert '"ok": true' in captured.out
    assert '"traceable": true' in captured.out


def test_mcp_stdio_protocol_and_all_tools() -> None:
    requests = [
        {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": MCP_PROTOCOL_VERSION}},
        {"jsonrpc": "2.0", "method": "notifications/initialized"},
        {"jsonrpc": "2.0", "id": 2, "method": "tools/list"},
        {
            "jsonrpc": "2.0",
            "id": 3,
            "method": "tools/call",
            "params": {"name": "triz_decode_contradiction", "arguments": {"improving_param": 9, "worsening_param": 27}},
        },
        {
            "jsonrpc": "2.0",
            "id": 4,
            "method": "tools/call",
            "params": {"name": "triz_compile_ifr", "arguments": {"system": "CI", "desired_benefit": "instant"}},
        },
        {
            "jsonrpc": "2.0",
            "id": 5,
            "method": "tools/call",
            "params": {"name": "metis_drive_protocol", "arguments": {"problem": "Slow tests"}},
        },
        {
            "jsonrpc": "2.0",
            "id": 6,
            "method": "tools/call",
            "params": {
                "name": "embodiment_reduce_mve",
                "arguments": {"features": [{"name": "core", "value": 10, "effort": 2}], "effort_budget": 3},
            },
        },
        {
            "jsonrpc": "2.0",
            "id": 7,
            "method": "tools/call",
            "params": {
                "name": "atlas_link_principles",
                "arguments": {"principle_ids": [11], "modules": ["engine.py"], "links": {"engine.py": [11]}},
            },
        },
    ]
    stdin_buf = io.BytesIO(b"".join((json.dumps(r) + "\n").encode("utf-8") for r in requests))
    stdout_buf = io.BytesIO()

    assert serve_stdio(stdin=stdin_buf, stdout=stdout_buf) == 0

    responses = [json.loads(line) for line in stdout_buf.getvalue().decode("utf-8").splitlines() if line.strip()]
    assert len(responses) == 7
    assert responses[0]["result"]["protocolVersion"] == MCP_PROTOCOL_VERSION
    assert len(responses[1]["result"]["tools"]) >= 5
    for tool_resp in responses[2:]:
        assert tool_resp["result"]["isError"] is False
