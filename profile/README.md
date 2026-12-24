<p align="center"><img src="https://raw.githubusercontent.com/agentik-dev/.github/main/assets/agentik-dark-1024.png" width="112" alt="agentik: a pixel-art agent with a visor"></p>

<h1 align="center">agentik</h1>

<p align="center">Guardrails for long, unattended Claude Code work.</p>

<p align="center"><a href="https://agentik-dev.github.io/">The site</a> · <a href="https://agentik-dev.github.io/agentik-site/">The research behind it</a></p>

## Why

agentik keeps long Claude Code sessions reliable when nobody is watching. Five tools meter context, preserve project decisions, gate merges, route local side work, and write clear reports.

A Claude Code session runs inside a fixed context window, and quality drops as it fills. The session cannot see how much room remains. Auto-compaction summarizes the conversation and drops details like exact decisions and half-finished steps. Rolling usage limits can also stop a session mid-step.

Without guardrails, someone has to watch continuously. You type "continue", re-explain settled decisions, verify test claims, and decide when to merge. Unattended work has no safe merge point and no handoff record.

agentik handles these gaps so sessions run 24/7 with minimal oversight:

- **Meter and planned exit (`session`):** Each session sees its context and turn usage above the prompt. At 80% it warns. At 100% it writes a short charter (purpose, completed work, next step) and exits. A launcher starts a fresh session from that charter instead of compacting.
- **Persistent project rules (`decisions`):** Settled decisions live once in `DECISIONS.md`. Rules every session needs are rendered into `CLAUDE.md`. Open questions for the owner are batched once per session, each with a recommended answer.
- **Verified merges (`session` gate, `relay`):** Every check runs through one queue. A branch merges only after a green check on its exact commit. `relay` works through a queue of written tasks, using one branch and one session per task.
- **Readable reports (`respeak`) and live status (`agents`):** `respeak` formats agent output for human readers. `agents` lists every running session and helper in one table.

Your role shrinks to answering batched questions and reviewing merged changes.

## Try it

You need Claude Code and macOS with Command Line Tools (git and Python 3.9 are included). Setup installs no system packages.

```sh
git clone https://github.com/agentik-dev/agentik-harness
agentik-harness/setup    # shows its plan, asks once, lists every path it writes
claude                   # in any repo of yours
```

A status bar above the prompt shows the session budget, such as `session: opus 5.5 · 1M · ctx 4% (400K) · turns 1%`. It displays the model, window size, context ceiling share, and turn share.
If no line appears, type `/session:status` for the same figures.

## A short tour

You write each task as a packet that states what to build and how to verify it.
`relay` works through a queue of packets unattended.
Each packet gets its own branch, working copy, and Claude Code session.
A branch merges only when its checks pass, and nothing is pushed automatically.

`session` watches every session.
It tracks context and turns, warns at 80%, and signals exit at 100%.
Before exiting, the session updates a short charter with its goal, progress, and next step.
A fresh session starts from that charter instead of compacting old context.

`decisions` stores settled project rules in `DECISIONS.md`.
It renders the rules every session needs into `CLAUDE.md`.
Agents can draft open questions, and only you decide them.

`respeak` writes agent output as a human narrative in `eli5`, `bluf`, or `technical` mode.
Every report passes a banned-phrase and readability check.

`agents` runs routine side work, such as read-only code review, on a local model at no marginal cost.
`agentik agents status` shows what every active agent is doing right now.

## The repos

### [agentik-commons](https://github.com/agentik-dev/agentik-commons)

The shared base for all five tools.
It provides the `agentik` plugin marketplace, the `agentik` CLI entrypoint, and the CLI conventions for names, verbs, and exit codes.
Running `agentik-harness/setup` installs the CLI entrypoint: `agentik <tool> ...` runs `agentik-<tool>`, and `agentik` alone lists installed tools.

Each tool installs with `agentik setup <tool>`. It adds the marketplace if missing, installs `<tool>@agentik`, and places its command in `~/.local/bin`. Relay is the one exception: setup installs its plugin, and Go builds its binary (see below).
Pass `--dry-run` to inspect the plan without writing files.
To install a plugin alone without the CLI command, add the marketplace once and install the plugin:

```sh
claude plugin marketplace add agentik-dev/agentik-commons
claude plugin install session@agentik    # or relay, decisions, respeak, agents
```

### [agentik-session](https://github.com/agentik-dev/agentik-session)

Provides the `session` plugin and `agentik-session` CLI for session profiles, hard budget stops, and written charters.
Use it so sessions stop at a known threshold and leave a clear handoff.

```sh
agentik setup session
```

Run `agentik session doctor` to verify the setup.
For details and measurements, read the [five context primers](https://github.com/agentik-dev/.github/blob/main/profile/context/README.md).

### [agentik-relay](https://github.com/agentik-dev/agentik-relay)

Provides the `agentik-relay` Go binary and `relay` plugin for unattended packet queues.
Each task merges into `main` only when its gate passes. Run `agentik relay resume <row>` to reopen a stopped task.

Relay requires Go. `agentik setup relay` installs the plugin, and the second command builds `agentik-relay` into `~/.local/bin` ([relay install notes](https://github.com/agentik-dev/agentik-relay#install)):

```sh
agentik setup relay
GOBIN="$HOME/.local/bin" go install github.com/agentik-dev/agentik-relay/cmd/agentik-relay@latest
```

Run `agentik relay doctor` to verify the machine before starting a run.

### [agentik-decisions](https://github.com/agentik-dev/agentik-decisions)

Provides the `decisions` plugin and `agentik-decisions` CLI to store settled project rules in `DECISIONS.md`.
Use it so every session loads active rules without reading long logs.

```sh
agentik setup decisions
```

Run `agentik decisions doctor` to verify the setup.

### [agentik-respeak](https://github.com/agentik-dev/agentik-respeak)

Provides the `respeak` plugin for formatting agent output for human readers.
Use it to read agent work in `eli5`, `bluf`, or `technical` mode without parsing raw logs.

```sh
agentik setup respeak
```

It requires Claude Code 2.1.196 or newer and Python 3 with PyYAML. Setup warns when no Python 3 installation has PyYAML.
It needs no per-project setup and installs no hooks. Nothing runs until you call `/respeak:respeak`.

### [agentik-agents](https://github.com/agentik-dev/agentik-agents)

Provides the `agentik-agents` CLI and `agents` plugin for fleet status and local model routing.
Use it to see every session, helper, and local agent in one view, and to run side work locally at no marginal cost.

```sh
agentik setup agents
```

Local model routing requires Ollama and a local model. Run `agentik agents route --check` to list anything missing.
Run `agentik agents doctor` to verify the setup.

## How they fit

| Plugin | Role | Integration |
|---|---|---|
| `session` | Tracks budgets, enforces stops, and writes handoff charters | Writes one resolved configuration that `relay`, `decisions`, and `respeak` read |
| `relay` | Runs an unattended queue with one branch per task and gated merges | Starts each task as a `builder` session and renders run reports through `respeak` |
| `decisions` | Stores settled project rules in `DECISIONS.md` | Renders open questions through `respeak` |
| `respeak` | Writes human-readable narratives in the requested mode | Reads tone settings from `session` |
| `agents` | Lists active agents and routes side work to a local model | Displays the sessions tracked by `session` |

Each plugin installs and works independently. Cross-tool links activate automatically when the paired plugin is installed.

## Status

agentik is early software built for daily personal use, so expect breaking changes between versions.
Issues are welcome on each repository, and every repository uses the MIT license.

agentik is unofficial and not affiliated with Anthropic.
Claude and Claude Code are Anthropic products.

See [Leaving](https://github.com/agentik-dev/.github/blob/main/profile/leaving.md) to uninstall agentik and see which files remain.
