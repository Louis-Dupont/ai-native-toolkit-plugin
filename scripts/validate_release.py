#!/usr/bin/env python3
"""Validate invariants shared by the Claude Code and Codex packages."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
PLUGIN_NAME = "ai-native-toolkit"
PLUGIN_ROOT = ROOT / "plugins" / PLUGIN_NAME
MCP_SERVER_NAME = "ai-native-toolkit"
MCP_URL = "https://ai-native-toolkit.vercel.app/mcp"
QUERY_SCOPE = "ai-native-toolkit:query"
OFFLINE_ACCESS_SCOPE = "offline_access"
CODEX_OAUTH_CLIENT_ID = (
    "https://ai-native-toolkit.vercel.app/auth/codex-client-metadata.json"
)
CODEX_MCP_CONFIG = "./.mcp.codex.json"
CLAUDE_MCP_CONFIG = "./.mcp.claude.json"
SEMVER = re.compile(
    r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)"
    r"(?:-[0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*)?"
    r"(?:\+[0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*)?$"
)


def load_json(path: Path) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        fail(f"missing required file: {path.relative_to(ROOT)}")
    except json.JSONDecodeError as error:
        fail(f"invalid JSON in {path.relative_to(ROOT)}: {error}")
    if not isinstance(value, dict):
        fail(f"{path.relative_to(ROOT)} must contain a JSON object")
    return value


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)


def require_equal(label: str, left: Any, right: Any) -> None:
    if left != right:
        fail(f"{label} differs between platform packages: {left!r} != {right!r}")


def validate_marketplaces() -> None:
    codex = load_json(ROOT / ".agents" / "plugins" / "marketplace.json")
    claude = load_json(ROOT / ".claude-plugin" / "marketplace.json")

    require_equal("marketplace name", codex.get("name"), claude.get("name"))
    if codex.get("name") != PLUGIN_NAME:
        fail(f"marketplace name must be {PLUGIN_NAME!r}")

    codex_plugins = codex.get("plugins")
    claude_plugins = claude.get("plugins")
    if not isinstance(codex_plugins, list) or len(codex_plugins) != 1:
        fail("Codex marketplace must contain exactly one plugin")
    if not isinstance(claude_plugins, list) or len(claude_plugins) != 1:
        fail("Claude Code marketplace must contain exactly one plugin")

    codex_entry = codex_plugins[0]
    claude_entry = claude_plugins[0]
    require_equal("plugin name", codex_entry.get("name"), claude_entry.get("name"))
    if codex_entry.get("name") != PLUGIN_NAME:
        fail(f"plugin name must be {PLUGIN_NAME!r}")

    codex_source = codex_entry.get("source")
    if codex_source != {
        "source": "local",
        "path": f"./plugins/{PLUGIN_NAME}",
    }:
        fail("Codex marketplace must use the standard local plugin source")
    if claude_entry.get("source") != f"./plugins/{PLUGIN_NAME}":
        fail("Claude Code marketplace must use the standard relative plugin source")


def validate_manifests() -> None:
    codex = load_json(PLUGIN_ROOT / ".codex-plugin" / "plugin.json")
    claude = load_json(PLUGIN_ROOT / ".claude-plugin" / "plugin.json")

    for field in ("name", "version", "description", "author", "homepage", "repository"):
        require_equal(field, codex.get(field), claude.get(field))

    if codex.get("name") != PLUGIN_NAME or PLUGIN_ROOT.name != PLUGIN_NAME:
        fail("plugin directory and both manifest names must match")
    version = codex.get("version")
    if not isinstance(version, str) or not SEMVER.fullmatch(version):
        fail(f"plugin version must be strict semantic versioning, got {version!r}")

    if codex.get("license") != "MIT" or claude.get("license") != "MIT":
        fail("both platform manifests must declare the MIT license")
    if not (ROOT / "LICENSE").is_file():
        fail("MIT LICENSE file is missing")

    for platform, manifest in (("Codex", codex), ("Claude Code", claude)):
        if manifest.get("skills") != "./skills/":
            fail(f"{platform} manifest must use the shared skills directory")
    if codex.get("mcpServers") != CODEX_MCP_CONFIG:
        fail("Codex manifest must use the Codex-specific MCP configuration")
    if claude.get("mcpServers") != CLAUDE_MCP_CONFIG:
        fail("Claude Code manifest must use the Claude-specific MCP configuration")


def validate_mcp() -> None:
    codex = load_json(PLUGIN_ROOT / CODEX_MCP_CONFIG.removeprefix("./"))
    claude = load_json(PLUGIN_ROOT / CLAUDE_MCP_CONFIG.removeprefix("./"))

    for platform, config in (("Codex", codex), ("Claude Code", claude)):
        servers = config.get("mcpServers")
        if not isinstance(servers, dict) or set(servers) != {MCP_SERVER_NAME}:
            fail(
                f"{platform} MCP configuration must define only "
                f"{MCP_SERVER_NAME!r}"
            )

    codex_server = codex["mcpServers"][MCP_SERVER_NAME]
    expected_codex_server = {
        "type": "http",
        "url": MCP_URL,
        "scopes": [QUERY_SCOPE, OFFLINE_ACCESS_SCOPE],
        "oauth": {"clientId": CODEX_OAUTH_CLIENT_ID},
    }
    if codex_server != expected_codex_server:
        fail(
            "Codex MCP configuration must request the query and client-owned "
            "offline-access scopes through the registered public PKCE client; "
            "the resource remains server-discovered"
        )

    claude_server = claude["mcpServers"][MCP_SERVER_NAME]
    if claude_server != {"type": "http", "url": MCP_URL}:
        fail(
            "Claude Code MCP configuration must contain only the canonical "
            "HTTP endpoint so Claude can use native OAuth discovery and refresh"
        )

    if (PLUGIN_ROOT / ".mcp.json").exists():
        fail("obsolete shared .mcp.json must not be present")


def validate_skill() -> None:
    skill = (
        PLUGIN_ROOT
        / "skills"
        / "query-ai-native-toolkit-data"
        / "SKILL.md"
    )
    contents = skill.read_text(encoding="utf-8")
    if "name: query-ai-native-toolkit-data" not in contents:
        fail("shared skill name is missing or changed")
    if "description:" not in contents:
        fail("shared skill must include an invocation description")

    codex_metadata = (skill.parent / "agents" / "openai.yaml").read_text(
        encoding="utf-8"
    )
    if f'value: "{MCP_SERVER_NAME}"' not in codex_metadata:
        fail("Codex skill metadata must reference the shared MCP server name")
    if f'url: "{MCP_URL}"' not in codex_metadata:
        fail("Codex skill metadata must use the canonical MCP endpoint")


def main() -> None:
    validate_marketplaces()
    validate_manifests()
    validate_mcp()
    validate_skill()
    print("AI Native Toolkit dual-platform release invariants are valid.")


if __name__ == "__main__":
    main()
