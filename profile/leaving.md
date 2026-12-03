# Leaving agentik

Everything out, in a terminal. First see the plan; nothing is written:

```sh
agentik remove --all --dry-run
```

Then take it out: every tool's plugin and command, relay's command aside, then the marketplace, the suite, the `agentik` command and its cache. It asks once before it writes.

```sh
agentik remove --all
```

Relay's command stays, since Go built it and setup did not place it. These lines take it, and its old `relay` name only where that is a link:

```sh
rm -f ~/.local/bin/agentik-relay
if [ -L ~/.local/bin/relay ]; then rm ~/.local/bin/relay; fi
```

One tool alone: `agentik remove <plugin>`, such as `agentik remove decisions`, takes that plugin and its command; `agentik remove relay` takes relay's plugin, and the two lines above take its command.

One plugin off, for every new session, with nothing removed: `claude plugin disable session@agentik`. `claude plugin enable session@agentik` brings it back.

## Plugins only

If you installed the plugins alone, with no `agentik` command, take them out from Claude Code:

```sh
for p in session decisions agents; do claude plugin uninstall $p@agentik; done
claude plugin marketplace remove agentik
```

If you added relay or respeak, uninstall those two the same way.

Where the `agentik` command is gone but its files are not, these lines clear what it leaves:

```sh
rm -f ~/.local/bin/agentik ~/.local/bin/agentik-*
rm -rf ~/.local/share/agentik-* ~/.cache/agentik
for n in claude-session decisions agentroute claude-agents claude-local localrig; do if [ -L ~/.local/bin/$n ]; then rm ~/.local/bin/$n; fi; done
```

The last line removes six links for the tools' old names, and only where each is a link.

## What stays

Nothing above deletes these. Each is yours to keep or delete.

| where | what | to delete it |
|---|---|---|
| `~/.local/state/agentik-*` | each tool's records: ended sessions, setup's journal | `rm -r ~/.local/state/agentik-*` |
| `~/.config/agentik/`, `~/.claude/agentik/` | your settings, where you made any | `rm -r` each |
| your shell profile | the `PATH` line, if you added it | delete the line |
| a repo's `DECISIONS.md`, `OPEN-QUESTIONS.md` | what you settled there | they are plain files |
| a repo's `.claude/agentik/` | that repo's settings | `rm -r .claude/agentik` |
| a repo's `.claude/edit-gates` | the list of files a session may not edit | `rm .claude/edit-gates` |
| a repo's `CLAUDE.md` | the block between `<!-- BEGIN GENERATED: decisions -->` and `<!-- END GENERATED: decisions -->` | delete those lines |

The last one still acts after you leave: Claude Code loads `CLAUDE.md` on every turn, so the rules in that block bind each session until you delete the lines.

[Back to agentik](https://github.com/agentik-dev)
