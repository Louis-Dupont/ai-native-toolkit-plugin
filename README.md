# AI Native Toolkit plugin

AI Native Toolkit lets Claude Code and Codex query the private information
published in your independent AI Native Toolkit projects. One plugin package
provides:

- the read-only AI Native Toolkit MCP connection;
- a shared skill for complete, evidence-led analysis;
- native marketplace metadata for Claude Code and Codex.

The plugin contains no customer credentials or data. AI Native Toolkit's hosted
OAuth flow grants access to an approved account, and the service rechecks
account entitlement and project membership on every operation.

## Requirements

- a current Claude Code or Codex installation;
- an approved AI Native Toolkit account with access to at least one project.

## Install for Claude Code

```sh
claude plugin marketplace add Louis-Dupont/ai-native-toolkit-plugin
claude plugin install ai-native-toolkit@ai-native-toolkit
```

Start Claude Code and run `/reload-plugins` if the current session was already
open. Run `/mcp`, select AI Native Toolkit, and complete sign-in in the browser.

## Install for Codex

```sh
codex plugin marketplace add Louis-Dupont/ai-native-toolkit-plugin
codex plugin add ai-native-toolkit@ai-native-toolkit
```

Start a new Codex task. When prompted, connect AI Native Toolkit, sign in with
your approved account, and accept the requested read-only access.

## Use

Ask a normal question, for example:

> List my AI Native Toolkit projects, then tell me what information is
> available in the project I choose.

The connection authenticates your account once and uses standard OAuth refresh
tokens to keep the connection active. The plugin calls
`list_projects`, selects exactly one project, and passes its immutable
`project_id` to every data, evidence, and export operation. It never inherits a
project from the website and never combines projects in one operation.

The MCP server remains authoritative for the protected resource and read-only
query permission. Claude Code uses its native OAuth discovery and refresh
behavior. The Codex package additionally declares the read-only query scope and
the standard client-owned `offline_access` scope because current Codex releases
do not add that refresh scope automatically.
It also identifies AI Native Toolkit's hosted Client ID Metadata Document
(CIMD), which Auth0 registers once as a public PKCE client. Every installation
therefore reuses one domain-verified client identity instead of creating an
Auth0 application per user. The HTTPS client ID and its metadata are public;
no client secret is distributed. `offline_access` does not grant another AI
Native Toolkit permission.

## Update

Claude Code:

```sh
claude plugin marketplace update ai-native-toolkit
claude plugin update ai-native-toolkit@ai-native-toolkit
```

Restart Claude Code after the update.

Codex:

```sh
codex plugin marketplace upgrade ai-native-toolkit
codex plugin add ai-native-toolkit@ai-native-toolkit
```

Start a new task after updating.

## Remove

Claude Code:

```sh
claude plugin uninstall ai-native-toolkit@ai-native-toolkit
claude plugin marketplace remove ai-native-toolkit
```

Codex:

```sh
codex plugin remove ai-native-toolkit@ai-native-toolkit
codex plugin marketplace remove ai-native-toolkit
```

Removing the plugin does not delete information from AI Native Toolkit. Use the
client's MCP settings to clear its OAuth credentials when you also want to
disconnect the account.

## Access and support

Sign in at [AI Native Toolkit](https://ai-native-toolkit.vercel.app) with the
same email address. If your request is awaiting approval, contact the person
who invited you. After approval, reconnect AI Native Toolkit.

For support, visit
[ai-native-toolkit.vercel.app/support](https://ai-native-toolkit.vercel.app/support).
The [privacy policy](https://ai-native-toolkit.vercel.app/privacy) and
[terms of service](https://ai-native-toolkit.vercel.app/terms) apply to the
hosted service.

## Development

The `skills/` directory is shared by both clients. Each platform manifest
points to its own small MCP configuration so Codex and Claude Code can follow
their native OAuth behavior without requiring user configuration.

Validate a release with:

```sh
python3 scripts/validate_release.py
claude plugin validate .
claude plugin validate plugins/ai-native-toolkit
```

The repository is available under the [MIT License](LICENSE).
