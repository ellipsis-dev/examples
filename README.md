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

## Running an example

**Every file is standalone.** [Create an API key](https://www.ellipsis.dev/docs/sdk/authentication), set `ELLIPSIS_API_TOKEN` in your shell, and save one file in an empty directory. Run `session.yaml` outside a Git checkout so the CLI skips adding the current repository.

| Format | Setup | Run |
| --- | --- | --- |
| Python 3.10+ | `python -m pip install -U ellipsis-dev` | `python main.py` |
| TypeScript (Node.js 22.18+) | `npm install --no-save @ellipsis-dev/sdk` | `node main.ts` |
| `session.yaml` | [Install the Ellipsis CLI 2.63.0+](https://github.com/ellipsis-dev/cli#installation) | `el -f session.yaml --watch` |
| `agent.yaml` | [Install the Ellipsis CLI 2.63.0+](https://github.com/ellipsis-dev/cli#installation) | Run the first line without the leading `#`. |

Starting a session uses credits. Each session has a [$1 budget](https://www.ellipsis.dev/docs/budgets) and closes after the reply.

## Start a session

Ask an agent to write and test a function that redacts email addresses from logs. Each example prints a [session](https://www.ellipsis.dev/docs/sessions) link and streams the reply to your terminal.

| Coding agent | Python SDK | TypeScript SDK | YAML for the CLI |
| --- | --- | --- | --- |
| Claude Code | [main.py](sessions_start/claude_code/main.py) | [main.ts](sessions_start/claude_code/main.ts) | [session.yaml](sessions_start/claude_code/session.yaml) |
| Codex | [main.py](sessions_start/codex/main.py) | [main.ts](sessions_start/codex/main.ts) | [session.yaml](sessions_start/codex/session.yaml) |
| Gemini (Antigravity) | [main.py](sessions_start/gemini/main.py) | [main.ts](sessions_start/gemini/main.ts) | [session.yaml](sessions_start/gemini/session.yaml) |

## Create an agent

[Save an agent](https://www.ellipsis.dev/docs/sdk/agents/post-agents) that suggests test cases for expiring password reset links. Each example prints the new agent's ID without starting a session.

| Coding agent | Python SDK | TypeScript SDK | YAML for the CLI |
| --- | --- | --- | --- |
| Claude Code | [main.py](agents_create/claude_code/main.py) | [main.ts](agents_create/claude_code/main.ts) | [agent.yaml](agents_create/claude_code/agent.yaml) |
| Codex | [main.py](agents_create/codex/main.py) | [main.ts](agents_create/codex/main.ts) | [agent.yaml](agents_create/codex/agent.yaml) |
| Gemini (Antigravity) | [main.py](agents_create/gemini/main.py) | [main.ts](agents_create/gemini/main.ts) | [agent.yaml](agents_create/gemini/agent.yaml) |

## Start an agent session

Each file creates its own test planner, [starts a session](https://www.ellipsis.dev/docs/sdk/agents/post-agents-id-sessions) using that agent, and prints a link where you can watch it suggest three test cases for a password reset link.

| Coding agent | Python SDK | TypeScript SDK | YAML for the CLI |
| --- | --- | --- | --- |
| Claude Code | [main.py](agents_sessions_start/claude_code/main.py) | [main.ts](agents_sessions_start/claude_code/main.ts) | [agent.yaml](agents_sessions_start/claude_code/agent.yaml) |
| Codex | [main.py](agents_sessions_start/codex/main.py) | [main.ts](agents_sessions_start/codex/main.ts) | [agent.yaml](agents_sessions_start/codex/agent.yaml) |
| Gemini (Antigravity) | [main.py](agents_sessions_start/gemini/main.py) | [main.ts](agents_sessions_start/gemini/main.ts) | [agent.yaml](agents_sessions_start/gemini/agent.yaml) |

Created agents stay in your account. The Python and TypeScript examples generate a new name on each run. To create another agent from YAML, change `ellipsis.name` and use the same name in `el agent start`.
