# AI Native Toolkit for Codex

The AI Native Toolkit plugin lets Codex query the private information published in
your AI Native Toolkit environment. It bundles:

- the read-only AI Native Toolkit MCP connection;
- instructions that help Codex query complete datasets and trace results back
  to their sources.

The plugin contains no customer credentials. Access is granted through
AI Native Toolkit's sign-in flow and can be revoked independently of the plugin.

The MCP server is the single authority for OAuth resource discovery. It
publishes protected-resource metadata and an OAuth challenge; the plugin does
not override that resource locally.

## Install

You need Codex desktop or Codex CLI and an email address approved for a
AI Native Toolkit environment.

```sh
codex plugin marketplace add Louis-Dupont/ai-native-toolkit-plugin
codex plugin add ai-native-toolkit@ai-native-toolkit
```

Start a new Codex task after installation. When prompted, connect AI Native Toolkit,
sign in with your approved account, and accept the requested read-only access.

Then ask a normal question, for example:

> What information is available in my AI Native Toolkit environment?

You do not need to mention MCP, SQL, or tool names. To select the plugin
explicitly, type `@AI Native Toolkit` in the prompt.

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
