# AI Native Toolkit package

This directory is the single runtime package installed by Claude Code and
Codex. It contains one shared data-query skill and platform-specific MCP
configuration for the same read-only hosted endpoint.

Do not add credentials, client data, or platform-specific copies of the skill.
The MCP server owns the resource permission. Client-lifecycle behavior remains
in the relevant platform configuration: Codex explicitly requests
`offline_access` through the registered public PKCE client described by AI
Native Toolkit's hosted Client ID Metadata Document, while Claude Code uses
native OAuth discovery and refresh. The HTTPS client ID is public
configuration, not a credential; never add a client secret.
