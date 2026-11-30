# Curiosity Lab

A public sandbox for small, original puzzles, simulations, and toys. Fun comes
first; educational value or public write-ups are optional bonuses.

**Status:** all three experiments have a first playable version that still
needs play-testing. Each one is a single HTML file with no dependencies or
framework.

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
2. **Rumor Garden.** Pick 3 people in a generated friendship network to start a
   rumor that spreads by chance from friend to friend. Score is the expected
   reach over 1,000 simulated spreads. Some groups are dense and some are only
   joined by thin bridges, so the most-connected people are often a trap.
   - Scope: generated networks only, one spread model, 3 picks, a replayable
     puzzle number, and a comparison with the "three most-connected people"
     strategy.
   - Done when several puzzles are playable and some picks beat the hub
     strategy. (A greedy search beats it on all of puzzles 1 to 20.)
   - Play: <https://wavde.github.io/curiosity-lab/rumor-garden/>, or open
     [`rumor-garden/index.html`](rumor-garden/index.html).
3. **Noisy Dilemma.** Write a strategy in a few lines of JavaScript and enter
   it in a repeated prisoner's dilemma round-robin against seven built-in
   strategies. A noise slider flips some moves by accident; watch the rankings
   reshuffle.
   - Scope: built-in strategies, a simple strategy format, a noise setting, a
     results table, and your rank at several noise levels.
   - Done when a user-written strategy can enter a tournament and the results
     change visibly as the noise changes.
   - Play: <https://wavde.github.io/curiosity-lab/noisy-dilemma/>, or open
     [`noisy-dilemma/index.html`](noisy-dilemma/index.html).

## Ground rules

- Keep each experiment small and self-contained in its own folder.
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

## License

MIT. See [LICENSE](LICENSE).
