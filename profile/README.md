<p align="center"><img src="https://raw.githubusercontent.com/agentik-dev/.github/main/assets/agentik-dark-1024.png" width="112" alt="agentik: a pixel-art agent with a visor"></p>

<h1 align="center">agentik</h1>

<p align="center">Guardrails for long, unattended Claude Code work.</p>

<p align="center"><a href="https://agentik-dev.github.io/">The site</a> · <a href="https://agentik-dev.github.io/agentik-site/">The research behind it</a></p>

## Why

A Claude Code session has a fixed context window, and the work gets worse as it fills, before it stops. The session cannot see how much room it has left. Auto-compaction then summarizes the conversation and drops detail: what was decided, what was half-done, and why. Usage limits (a rolling few-hour window and a weekly one) can also stop a session mid-step.

So someone has to watch: type "continue", answer the same prompts, re-explain settled decisions in each new session, check whether a helper's "tests pass" is true, and decide when to merge. Work left running unattended has no safe point to merge and no record of where it stopped.

agentik is a set of tools that handle this, so sessions run 24/7 with little involvement:

- **Meter and planned exit (session):** each session sees its context and turns above the prompt. At 80% it warns; at 100% it writes a short charter (purpose, what is done, what is next) and exits. A launcher starts a fresh session from that charter instead of compacting.
- **Settled things stay settled (decisions):** each decision lives once in `DECISIONS.md`; the rules every session needs are copied into `CLAUDE.md`. Questions for the owner are batched once per session, each with a recommended answer.
- **Proof before merge (session's gate, relay):** every check goes through one queue, and a branch merges or pushes only on a green result for the exact tree it ran on. relay works through a queue of written tasks, one branch and one session each.
- **Readable reports (respeak) and one table of everything running (agents).**

Your part shrinks to answering a few questions and reviewing what landed. This is a shared approach more than a product to install.

## Try it

You need Claude Code and macOS with the Command Line Tools (git and Python 3.9 come with them). Setup installs no package.

```sh
git clone https://github.com/agentik-dev/agentik-harness
agentik-harness/setup    # shows its plan, asks once, lists every path it writes
claude                   # in any repo of yours
```

A line above the prompt now shows the session's budget, such as `session: opus 5.5 · 1M · ctx 4% (400K) · turns 1%`: the model, its window, the share used of the context ceiling in brackets, and the share of turns used.
If no line shows, type `/session:status` for the same figures.

## A short tour

You write each task as a packet: a short file that says what to build and how to check it.
relay works through a queue of packets unattended.
Each packet gets its own branch, its own copy of the repo and its own Claude Code session.
A branch merges only when its checks pass, and nothing is pushed.

session watches each of those sessions.
It counts context and turns, warns at 80%, and at 100% tells the session to finish its current step and exit.
Before it exits, the session brings a short charter up to date: what it was for, how it ended, what comes next.
A fresh session starts from that charter, so long work continues without compacting the old context.

decisions keeps what a project has already settled in one file, `DECISIONS.md`.
It copies the few rules every session needs into `CLAUDE.md`.
Agents may draft questions, but only you settle them.

respeak writes your agents' work for you as a narrative in one of three modes: `eli5`, `bluf` or `technical`.
Everything it writes for people passes a check against a list of banned phrases.

agents runs side work, such as a read-only code review, on a local model at no marginal cost.
`agentik agents status` shows what every agent is doing right now.

## The repos

### [agentik-commons](https://github.com/agentik-dev/agentik-commons)

The ground the five tools share; it builds no tool of its own.
It holds the `agentik` marketplace that every plugin installs from, the `agentik` front door, and the guide the tools follow for names, verbs and exit codes.
The `setup` of [agentik-harness](https://github.com/agentik-dev/agentik-harness), run in Try it above, installs the front door: `agentik <tool> …` runs `agentik-<tool>`, and `agentik` alone lists the tools it finds.

Each tool below then installs with one line, `agentik setup <tool>`: it adds the marketplace if it is missing, installs the tool's plugin, `<tool>@agentik`, and puts its command in `~/.local/bin`. Relay is the one exception: setup installs its plugin, and Go builds its command (see its section).
Add `--dry-run` to see the plan first; nothing is written.
To install a plugin alone, without the terminal command, add the marketplace once, then install the plugin:

```sh
claude plugin marketplace add agentik-dev/agentik-commons
claude plugin install session@agentik    # or relay, decisions, respeak, agents
```

### [agentik-session](https://github.com/agentik-dev/agentik-session)

A plugin, `session`, and a tool, `agentik-session`, that give each Claude Code session a profile, a budget with a hard stop, and a written charter.
Use it so a session winds down at a known point and leaves a record you can read.

```sh
agentik setup session
```

Then run `agentik session doctor` to check the setup.
How we use it to manage a context window, with figures: [five short primers](https://github.com/agentik-dev/.github/blob/main/profile/context/README.md).

### [agentik-relay](https://github.com/agentik-dev/agentik-relay)

A Go binary, `agentik-relay`, and a plugin, `relay`, that run a queue of packets with no one at the keyboard.
Each queue row merges into `main` only when its gate passes, and `agentik relay resume <row>` reopens any row that stopped.

It needs Go. `agentik setup relay` installs the plugin but not the command, so the second line builds `agentik-relay` into `~/.local/bin` ([relay's install notes](https://github.com/agentik-dev/agentik-relay#install)):

```sh
agentik setup relay
GOBIN="$HOME/.local/bin" go install github.com/agentik-dev/agentik-relay/cmd/agentik-relay@latest
```

Then run `agentik relay doctor` to check the machine before a run.

### [agentik-decisions](https://github.com/agentik-dev/agentik-decisions)

A plugin, `decisions`, and a tool, `agentik-decisions`, that keep a repository's settled decisions in one short `DECISIONS.md`.
Use it so every session finds the rules it must follow without reading a long file whole.

```sh
agentik setup decisions
```

Then run `agentik decisions doctor` to check the setup.

### [agentik-respeak](https://github.com/agentik-dev/agentik-respeak)

A plugin, `respeak`, where each person reads a narrative of the agents' work written for them.
Use it to read your agents' work in `eli5`, `bluf` or `technical` mode without learning their dialect.

```sh
agentik setup respeak
```

It needs Claude Code 2.1.196 or newer and a python3 with PyYAML; setup warns when no python3 it finds has PyYAML.
It needs no setup per project, and it ships no hooks: nothing runs until you call `/respeak:respeak`.

### [agentik-agents](https://github.com/agentik-dev/agentik-agents)

A tool, `agentik-agents`, and a plugin, `agents`, that show what every agent is doing and run a session's mechanical subagents on a local model.
Use it to see every seat, helper and local agent in one view, and to run side work at no marginal cost.

```sh
agentik setup agents
```

The local lane needs Ollama and a local model, and `agentik agents route --check` names whatever is missing.
Then run `agentik agents doctor` to check the setup.

## How they fit

| Plugin | Its job | With the others |
|---|---|---|
| session | A budget, a hard stop and a charter for each session | Writes one resolved configuration that relay, decisions and respeak read |
| relay | An unattended queue, one branch per packet, a gated merge | Starts each packet as a `builder` session; renders its run's report through respeak |
| decisions | One ledger of settled decisions | Renders its open questions through respeak |
| respeak | A narrative of agent work, in the reader's mode | Takes the session's tone from session |
| agents | A status view of every agent, and a local model for side work | Its status view lists the sessions that session tracks |

Each one installs and works alone; a link in the last column turns on when the other plugin is installed.

## Status

agentik is early and built for the author's own daily use, so expect breaking changes between versions.
Issues are welcome on each repo, and each repo is MIT-licensed.

agentik is unofficial and not affiliated with Anthropic.
Claude and Claude Code are Anthropic's products.

[Leaving](https://github.com/agentik-dev/.github/blob/main/profile/leaving.md) says how to take agentik out, and what stays.
