# Curiosity Lab

A public sandbox for small, original puzzles, simulations, and toys. Fun comes
first; educational value or public write-ups are optional bonuses.

**Status:** Guess the Rule has a first playable version that still needs
play-testing. Nothing else is implemented, and no framework is used.

## Backlog

1. **Guess the Rule** (recommended first). A hidden elementary cellular
   automaton rule (one of 256) draws a pattern. Edit the starting row and re-run
   it to probe the rule, then guess its 8-entry lookup table. Fewer probes means
   a better score.
   - Scope: one rule family, a random rule each round, run/reset, guess, and
     reveal. No accounts, network access, or leaderboard.
   - Done when a round plays end to end offline, guesses are checked against
     the full table, the instructions fit on one screen, and two or three people
     can play it without help.
   - Play: <https://wavde.github.io/curiosity-lab/guess-the-rule/>, or open
     [`guess-the-rule/index.html`](guess-the-rule/index.html) in a browser. It
     is one file with no dependencies and works offline.
2. **Rumor Garden.** Choose a few seed nodes in a generated network to make a
   rumor spread as far as possible.
3. **Noisy Dilemma Pocket Tournament.** Run a repeated prisoner's dilemma
   round-robin with a noise slider and user-written strategies.

## Ground rules

- Work on one experiment at a time, each in its own self-contained folder.
- Prefer a small runnable artifact over infrastructure.
- Use only original work, synthetic data, or appropriately licensed public
  inputs. Career documents and private source material do not belong here.
- Keep this separate from the [games](https://github.com/wavde/games)
  collection.

## When to spin out

Move an experiment into its own repository only if it needs its own
dependencies, build, or deployment; attracts its own users or contributors;
needs an independent release cadence; or grows beyond a single-sitting
project.
