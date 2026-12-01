# Tiny checkers engine — 4 KB of Python

Bitboard alpha-beta checkers engine (English draughts, OpenSpiel
dialect) for `tiny-checkers-01-run-20261201`. `main.py` (4.079 byte)
is the whole engine: negamax with principal variation search,
iterative deepening to a fixed node budget (25.000/move, 12.000
after move 40 of a game), transposition table, killer moves +
history ordering, and quiescence through every forced capture.
Evaluation: man 100, king 150, piece-square terms, back-rank
bonus, trade term. No clock, no randomness, no model calls —
every move is a deterministic function of the position, so a
trial replays move for move.

It talks to the env at `MAKEFUN_ENV_URL` only: `POST /game {}`,
`POST /move {"game": n, "move": "c3d4"}`, `POST /resign`.
10 s/move, 360 s/trial, up to 24 games against the house ladder.

## Grade it locally

From the competition kit (level 80):

    node cli/makefun.mjs grade-local --kit . --bot <this repo> --driver process

Practice (7 trials, kit level 80, `--driver process`): mean Elo
1172 (trial-0 1181–1222 across runs), 29W/107D/32L over 168 games;
think ~267 s/trial of the 360 s clock, ~200 ms/move average.
Size: main.py 4.079 byte, repo 7.961 byte (MIT).
