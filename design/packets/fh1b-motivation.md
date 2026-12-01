# Packet fh1b-motivation: the organisation's page opens with why, then Try it, then the tour it has; a page beside it says how to leave

| item | value |
|---|---|
| from | the owner's words of 2026-12-01 (§1); rulings R1 to R7 (§2); the earlier build, branch `fh1-landing` at `c2ca259`, read only, which replaced the page with three commands and is not landed |
| pin | `main` at `7c8ebfd`; agentik-commons `main` at `a06a64c`; agentik-session `main` at `f0c9b8bb`; branch and worktree `fh1b-motivation`, off main; a hand-run builder |
| wall | this repo only, and it is public: no hostname, address, email, person's name, account detail or private repo's name in any file or commit message. agentik-commons, agentik-session and `c2ca259` are read only. No push, `--amend`, rebase or merge; no `claude` process; a `make` only through the gate queue |
| may touch | `profile/README.md`, `profile/leaving.md` (new), `.hygiene-allow` (two lines, R5), this packet. Not `assets/`, `site/`, `tools/`, `profile/context/` or the vendored scripts |
| acceptance | §4; pin: the page's `## ` headings are `A short tour`, `The repos`, `How they fit`, `Status`; `profile/leaving.md` is absent; `scripts/hygiene` ends `hits outside allowlist: 0` |
| budget | one sitting, under 90 tool calls; a commit per act; checkpoint at 80% |
| verify | `make check` |

## 1. What the source says

The owner (2026-12-01): "I don't know if we need try it as much as we need the motivation first. I doubt many people are going to use this so it is more of a matter of sharing my own approach for others who are interested. That said it is nice to open source things like this to keep us honest and not couple too tightly to my own preferences. So let's have the try it section, but below the motivation." Of the tour: they asked for it earlier, and it stays.

The motivation, worded through respeak for the owner, goes in byte for byte:

````markdown
## Why

A Claude Code session has a fixed context window, and the work gets worse as it fills, before it stops. The session cannot see how much room it has left. Auto-compaction then summarizes the conversation and drops detail: what was decided, what was half-done, and why. Usage limits (a rolling few-hour window and a weekly one) can also stop a session mid-step.

So someone has to watch: type "continue", answer the same prompts, re-explain settled decisions in each new session, check whether a helper's "tests pass" is true, and decide when to merge. Work left running overnight has no safe point to merge and no record of where it stopped.

agentik is a set of tools that handle this, so sessions run 24/7 with little involvement:

- **Meter and planned exit (session):** each session sees its context and turns above the prompt. At 80% it writes a short charter (purpose, what is done, what is next) and exits. A launcher starts a fresh session from that charter instead of compacting.
- **Settled things stay settled (decisions):** each decision lives once in `DECISIONS.md`; the rules every session needs are copied into `CLAUDE.md`. Questions for the owner are batched once per session, each with a recommended answer.
- **Proof before merge (session's gate, relay):** every check goes through one queue, and a branch merges or pushes only on a green result for the exact tree it ran on. relay works through a queue of written tasks, one branch and one session each.
- **Readable reports (respeak) and one table of everything running (agents).**

Your part shrinks to answering a few questions and reviewing what landed. This is a shared approach more than a product to install.
````

## 2. Rulings

- R1, the order. `profile/README.md` keeps its head as on main (the image, the `<h1>`, the tagline, the line of two site links). Under it: the motivation (R2), Try it (R3), then main's page from `## A short tour` to its end, byte for byte but for R4's line. Main's three-sentence paragraph above `## A short tour` goes: the motivation takes its place.
- R2, the motivation: §1's text, byte for byte; nothing in it is mended.
- R3, Try it: `c2ca259`'s `## Try it` section, its heading through the line before `## What you get`, with each fact checked against today's tools and a sentence changed only where a check shows it untrue.
- R4, leaving. `profile/leaving.md` is `c2ca259`'s, byte for byte. `## Status` gains one line at its end, linking to it.
- R5, the allow file gains `c2ca259`'s two lines for `profile/leaving.md`; nothing else is excused.
- R6, commits by explicit path: this packet first, then `profile/README.md`, `profile/leaving.md` and `.hygiene-allow` together.
- R7, the check: `make check` once through the gate queue, after the commits.

## 3. Interfaces

| item | contract |
|---|---|
| `profile/README.md` | R1 to R4; every link stays an `https://github.com/agentik-dev/...` address, a `https://agentik-dev.github.io/...` address main's page holds, or main's raw image address |
| `profile/leaving.md` | R4; its fenced lines are `c2ca259`'s by every byte |
| `make check` | unchanged; exit 0 |

## 4. Findings that name this row

Each from the worktree's root.

| # | line | reads |
|---|---|---|
| 1 | `grep -n '^## ' profile/README.md` | `## Why`, `## Try it`, `## A short tour`, `## The repos`, `## How they fit`, `## Status` (pin: no `Why`, no `Try it`) |
| 2 | `diff <(git show 7c8ebfd:profile/README.md \| sed -n '/^## A short tour/,$p') <(sed -n '/^## A short tour/,$p' profile/README.md)` | R4's one added line |
| 3 | the page's `## Why` section against §1's text, by `diff` | nothing |
| 4 | `git diff c2ca259 -- profile/leaving.md` | nothing (pin: the whole file) |
| 5 | `scripts/hygiene \| tail -1` | `hits outside allowlist: 0` |
| 6 | `scripts/hygiene --require-private --commits main..HEAD; echo $?` | `0` |

## 5. Forbidden reads

Read only: `c2ca259`'s `profile/README.md`, `profile/leaving.md` and `.hygiene-allow`; agentik-commons' `setup` and what it runs; agentik-session's band code and tests. Never read live state under `~/.local/state`, a transcript, or another repo's records.

## 6. Report

### 6.1 Charter (the builder's, kept current at each commit)

The may-touch row names no `history/` path, so the charter lives here.

- **Goal.** The page opens with why, then Try it, then the tour as on main; `profile/leaving.md` says how to leave.
- **Budget.** Under 90 tool calls, one sitting; checkpoint at 80%.
- **Pin.** Branch `fh1b-motivation` off `main` at `7c8ebfd`.
- **Acts.**
  1. This packet. Done: committed first.
  2. The page, the leaving page and the allow file (R1 to R5). Done: §4 lines 1 to 5 read as the table asks. R3's checks changed one sentence: the band's sample line, since a session with no model named runs Opus on its 1M window with a 400K context ceiling, which the band shows in brackets (agentik-session's `plugin/hooks/session.test.ts`, the sd1 tests). The R4 line joins the Status paragraph's last line, so the diff of line 2 adds one line and no blank.
  3. The check through the gate (R7). Queued once on this commit's tree, the branch's last; its result reaches the coordinator.
- **Handover.** decide, owner: the coordinator, consumer: §4 line 1. The brief's acceptance 1 lists five headings, but main's `## The repos` sits between `## A short tour` and `## How they fit`, and acceptance 2 keeps main's page from the tour to its end byte for byte; the page keeps `## The repos`, so line 1 reads six headings.
- **Exit.** Done: three acts committed, §4 lines 1 to 6 as the table asks; `make check` queued through the gate, the push the coordinator's after the owner's look.
