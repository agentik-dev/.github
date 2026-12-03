# Packet ux6-public-pages: the public pages give one install route, a clean way out, and time-neutral words

| item | value |
|---|---|
| from | the owner's ask of 2026-12-03, a review of the suite's friction for other users (§1); rulings R1 to R3 (§2) |
| pin | `main` at `b7ac937`; branch and worktree `ux6-public-pages`, off main; a hand-run builder |
| wall | this repo only, and it is public: no hostname, address, email, person's name, account detail or private repo's name in any file or commit message. No push, `--amend`, rebase or merge; no install; temp HOMEs only; a `make` only through the gate queue |
| may touch | `profile/README.md`, `profile/leaving.md`, `tools/page_check.py` (new), `Makefile` (one line), this packet. Not `assets/`, `site/`, `profile/context/` or the vendored scripts |
| acceptance | §4; pin: R1's and R2's and R3's checks red, `make check` exit 0 |
| budget | one sitting, under 90 tool calls; a commit per ruling; checkpoint at 80% |
| verify | `make check` |

## 1. What the source says

The owner (2026-12-03): "Look for any UX friction or places that might annoy other users of the tooling ... Anything you are 70% confident on you can design and implement unattended."

The review found three faults on the organisation's pages. Each repo section of the profile tells its reader to clone and `make install`, where `agentik setup <tool>` is the route, and it says respeak has no command line tool, which it has (`agentik help` lists respeak 0.15.0). `profile/leaving.md` gives a hand-written `rm` list and never names `agentik remove --all --dry-run`. The profile says "overnight" and "a night" five times, against the owner's time-neutral words (unattended, a run).

## 2. Rulings

- R1, one install route. Each repo section of `profile/README.md` installs by `agentik setup <tool>`; no section gives a clone-and-`make install` route; the sentence that respeak has no command line tool goes. Test: no `make install` in `profile/` or `site/`.
- R2, the way out. `profile/leaving.md` leads with `agentik remove --all --dry-run`, then `agentik remove --all`, then the plugin-only route; its "What stays" table stays. Test: `agentik remove --all --dry-run` comes before the first `rm`, and the table's heading stays.
- R3, run words. "overnight", "a night" and "the night" become run words (unattended, a run) in `profile/` and `site/`. A design record or packet under `design/` is history and keeps its words. Test: no `night` in `profile/` or `site/`, in any case.

## 3. Interfaces

| item | contract |
|---|---|
| `tools/page_check.py` | stdlib, `/usr/bin/python3`; reads `profile/` and `site/` text files under the repo root, writes nothing; one line per finding, `path:line: R<n>: detail`; exit 1 on any finding, else 0 with no output |
| `make check` | gains one line, `tools/page_check.py`, after the primers' figures; exit 0 |
| `profile/leaving.md` | its `agentik remove` lines are those `agentik help remove` lists; its hand lines are main's, under the plugin-only route, with `rm -f` for a command already gone |

## 4. Findings that name this row

Each from the worktree's root.

| # | line | reads |
|---|---|---|
| 1 | `tools/page_check.py \| grep -c R1` | `0` (pin: the five sections' `make install` lines) |
| 2 | `tools/page_check.py \| grep -c R2` | `0` (pin: no `agentik remove --all --dry-run` in leaving.md) |
| 3 | `tools/page_check.py \| grep -c R3` | `0` (pin: five `night` lines in `profile/README.md`) |
| 4 | `scripts/hygiene \| tail -1` | `hits outside allowlist: 0` |
| 5 | `scripts/hygiene --require-private --commits main..HEAD; echo $?` | `0` |

## 5. Forbidden reads

Read only this repo, `agentik help setup` and `agentik help remove`, and a setup dry run in a temp HOME. Never live state under `~/.local/state`, a transcript, or another repo's records.

## 6. Report

### 6.1 Charter (the builder's, kept current at each commit)

The may-touch row names no `history/` path, so the charter lives here.

- **Goal.** The org profile installs each tool one way, the leaving page leads with the command that removes the suite, and no public page names work by the clock.
- **Budget.** Under 90 tool calls, one sitting; checkpoint at 80%.
- **Pin.** Branch `ux6-public-pages` off `main` at `b7ac937`.
- **Acts.**
  1. This packet. Done: committed first.
  2. R1. Done: `tools/page_check.py` red at the pin on six `make install` lines and the respeak sentence, green after; each section installs by `agentik setup <tool>`, and the commons section keeps the marketplace line as the plugin-only route.
  3. R2. Done: the check red at the pin (no dry run, no `remove --all`), green after; the page leads with the dry run, then `agentik remove --all`, then `## Plugins only`, which keeps the hand lines for a machine whose `agentik` command is gone; `## What stays` is unchanged.
  4. R3. Done: the check red at the pin on five lines of `profile/README.md`, green after; `site/` and `profile/context/` held none. The Why section's "running overnight" becomes "running unattended", against fh1b's byte-for-byte motivation, since R3 names `profile/`; the table's "morning report" becomes "run's report" in the same cell.
  5. The check through the gate, once. Queued, held by load; dropped unrun, so the fix round's check is the one.
  6. Fix F1 of review 1. Done: `agentik setup relay --dry-run` in a temp HOME with no Go and no relay binary on PATH plans the plugin and notes `agentik-relay: not placed`, linking relay's `#install`. The relay section now says it needs Go and adds the `GOBIN=... go install` line beside `agentik setup relay`; the general setup line names relay as the exception. `page_check` R1 fails a relay section with no `go install` or `#install`: red at `6173aa5`, green after.
  7. Fix F2 of review 1. Done: `agentik remove --all --dry-run` in a temp HOME holding a stand-in `agentik-relay` and a `relay` link lists both as `kept`. The leaving page excepts relay's command from `remove --all` and `remove relay`, and after the remove step gives `rm -f ~/.local/bin/agentik-relay` and a `relay` removal only where it is a link; run in that HOME, the two lines leave the dry run with nothing kept. `page_check` R2 fails a leaving page that never names `agentik-relay` after `agentik remove --all`: red at `6173aa5`, green after.
  8. The check through the gate, once, after this commit. Next.
- **Handover.** none.
- **Exit.** Done: F1 and F2 committed, `page_check` and hygiene green; `make check` queued through the gate, the push the coordinator's.
