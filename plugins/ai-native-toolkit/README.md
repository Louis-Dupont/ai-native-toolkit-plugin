# AI Native Toolkit package

This directory is the single runtime package installed by Claude Code and
Codex. It contains one shared read-only MCP connection and one shared data-query
skill. Each client's native manifest points to those shared components.

Do not add credentials, client data, platform-specific copies of the skill, or
OAuth policy overrides here. The MCP server owns resource and scope discovery.
