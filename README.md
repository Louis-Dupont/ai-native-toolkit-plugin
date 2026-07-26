# Jadventure for Codex

The Jadventure plugin lets Codex query the private information published in
your Jadventure environment. It bundles:

- the read-only Jadventure MCP connection;
- instructions that help Codex query complete datasets and trace results back
  to their sources.

The plugin contains no customer credentials. Access is granted through
Jadventure's sign-in flow and can be revoked independently of the plugin.

The MCP server is the single authority for OAuth resource discovery. It
publishes protected-resource metadata and an OAuth challenge; the plugin does
not override that resource locally.

## Install

You need Codex desktop or Codex CLI and an email address approved for a
Jadventure environment.

```sh
codex plugin marketplace add Louis-Dupont/ai-toolkit
codex plugin add jadventure@jadventure
```

Start a new Codex task after installation. When prompted, connect Jadventure,
sign in with your approved account, and accept the requested read-only access.

Then ask a normal question, for example:

> What information is available in my Jadventure environment?

You do not need to mention MCP, SQL, or tool names. To select the plugin
explicitly, type `@Jadventure` in the prompt.

## Update

```sh
codex plugin marketplace upgrade jadventure
codex plugin add jadventure@jadventure
```

Start a new task to use the updated plugin.

## Remove

```sh
codex plugin remove jadventure@jadventure
codex plugin marketplace remove jadventure
```

Removing the plugin does not delete information from Jadventure.

## If access is not ready

Sign in at [Jadventure](https://jadventure-prototype.vercel.app) with the same
email address. If your request is awaiting approval, contact the person who
invited you. After approval, reconnect Jadventure or start a new task.

For support, visit
[jadventure-prototype.vercel.app/support](https://jadventure-prototype.vercel.app/support).
