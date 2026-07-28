# AI Native Toolkit for Codex

The AI Native Toolkit plugin lets Codex query the private information published
in your independent AI Native Toolkit projects. It bundles:

- the read-only AI Native Toolkit MCP connection;
- instructions that help Codex query complete datasets and trace results back
  to their sources.

The plugin contains no customer credentials. Access is granted through
AI Native Toolkit's sign-in flow and can be revoked independently of the plugin.

The MCP server is the single authority for OAuth resource discovery. It
publishes protected-resource metadata and an OAuth challenge; the plugin does
not override that resource locally.

## Install

You need Codex desktop or Codex CLI and an approved AI Native Toolkit account
with access to at least one project.

```sh
codex plugin marketplace add Louis-Dupont/ai-native-toolkit-plugin
codex plugin add ai-native-toolkit@ai-native-toolkit
```

Start a new Codex task after installation. When prompted, connect AI Native Toolkit,
sign in with your approved account, and accept the requested read-only access.

Then ask a normal question, for example:

> List my AI Native Toolkit projects, then tell me what information is
> available in the project I choose.

You do not need to mention MCP, SQL, or tool names. To select the plugin
explicitly, type `@AI Native Toolkit` in the prompt.

The OAuth connection signs in to your account once. Codex chooses one project
explicitly for each operation; it does not inherit the project currently open
on the website and does not combine projects in one tool call.

## Update

```sh
codex plugin marketplace upgrade ai-native-toolkit
codex plugin add ai-native-toolkit@ai-native-toolkit
```

Start a new task to use the updated plugin.

## Remove

```sh
codex plugin remove ai-native-toolkit@ai-native-toolkit
codex plugin marketplace remove ai-native-toolkit
```

Removing the plugin does not delete information from AI Native Toolkit.

## If access is not ready

Sign in at [AI Native Toolkit](https://ai-native-toolkit.vercel.app) with the same
email address. If your request is awaiting approval, contact the person who
invited you. After approval, reconnect AI Native Toolkit or start a new task.

For support, visit
[ai-native-toolkit.vercel.app/support](https://ai-native-toolkit.vercel.app/support).
