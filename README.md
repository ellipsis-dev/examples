<p align="center">
  <a href="https://www.ellipsis.dev/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://www.ellipsis.dev/brand/lockup-dark-transparent.png">
      <img src="https://www.ellipsis.dev/brand/lockup-light-transparent.png" alt="Ellipsis" width="360">
    </picture>
  </a>
</p>

<p align="center">
  <a href="https://www.ellipsis.dev/">Ellipsis</a> &nbsp;·&nbsp; <a href="https://www.ellipsis.dev/docs/sdk/quick-start">Quick start</a> &nbsp;·&nbsp; <a href="https://www.ellipsis.dev/docs">Documentation</a>
</p>

**Ellipsis is a managed platform for running coding agents in the cloud.** Use Python, TypeScript, or YAML to define an agent with Claude Code, Codex, or Antigravity (Gemini).

You choose which repositories and tools the agent can access and how much it can spend. Ellipsis sets up a separate workspace for each task, so you can run agents in parallel without managing servers.

## What you can build

- **[Automated code review](https://www.ellipsis.dev/docs/code-review)** — Check every push for bugs and run a second reviewer only when a database migration changes.
- **[Linear issue to pull request](https://www.ellipsis.dev/docs/integrations/linear)** — Mention Ellipsis on an issue to reproduce the bug, add a regression test, and open a pull request with the fix.
- **[A coding agent in your app](https://www.ellipsis.dev/docs/sessions)** — Start a session from your backend and stream the agent’s progress and results to your users.

## Start a session

Ask Claude Code, Codex, or Gemini to write and test a function that redacts email addresses from logs. Each example prints a link to the [session](https://www.ellipsis.dev/docs/sessions) and streams the agent's reply to your terminal.

| Coding agent | Python SDK | TypeScript SDK | YAML for the CLI |
| --- | --- | --- | --- |
| Claude Code | [main.py](sessions_start/claude_code/main.py) | [main.ts](sessions_start/claude_code/main.ts) | [session.yaml](sessions_start/claude_code/session.yaml) |
| Codex | [main.py](sessions_start/codex/main.py) | [main.ts](sessions_start/codex/main.ts) | [session.yaml](sessions_start/codex/session.yaml) |
| Gemini (Antigravity) | [main.py](sessions_start/gemini/main.py) | [main.ts](sessions_start/gemini/main.ts) | [session.yaml](sessions_start/gemini/session.yaml) |

**Every example is standalone.** Save one file in an empty directory outside a Git checkout. Inside a checkout, the CLI adds that repository to the session.

[Create an API key](https://www.ellipsis.dev/docs/sdk/authentication), set `ELLIPSIS_API_TOKEN` in your shell, and run the commands for your file.

| Format | Setup | Run |
| --- | --- | --- |
| Python 3.10+ | `python -m pip install -U ellipsis-dev` | `python main.py` |
| TypeScript (Node.js 22.18+) | `npm install --no-save @ellipsis-dev/sdk` | `node main.ts` |
| YAML | [Install the Ellipsis CLI 2.63.0+](https://github.com/ellipsis-dev/cli#installation) | `el -f session.yaml --watch` |

Each run uses credits, has a [$1 session budget](https://www.ellipsis.dev/docs/budgets), and closes after the reply.
