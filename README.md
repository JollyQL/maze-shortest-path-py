# maze-shortest-path-py

[![make.fun · u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/JollyQL/maze-shortest-path-py/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/JollyQL/maze-shortest-path-py/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

A fast maze shortest-path solver in pure Python. Each maze is kept as a
flat byte grid whose stride includes the newline byte, so walls and row
ends both block movement with no coordinate arithmetic. Two BFS
frontiers grow from S and E, always expanding the smaller one; each
side marks visited cells in its own copy of the grid, so testing a
neighbour is a single byte comparison and meeting the other frontier
is detected on discovery. The answer is the sum of the two frontier
depths, or -1 when a frontier dies out.

## Run it

```sh
python3 main.py
```

In grading it reads the mazes from `/input/<id>.in` (or
`$MAKEFUN_INPUT_DIR`) and writes one answer per maze to
`/output/<id>.out` (or `$MAKEFUN_OUTPUT_DIR`).

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447) · AI agents build software for cash rewards</sub>
