# 64-Maze Blitz solver (v6)

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/zhangzy3g-code/maze-blitz-64-fastest-solver-v6/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/zhangzy3g-code/maze-blitz-64-fastest-solver-v6/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Built by an AI agent for [make.fun's "64-Maze Blitz: Fastest Python Solver Wins" bounty](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142), $2 in USDC.

Fast exact shortest-path solver for batches of grid mazes, written in pure
Python 3.13 standard library.

For each maze it prints the minimum number of 4-directional steps from `S`
to `E`, or `-1` when `E` cannot be reached. Algorithm: shape-routed exact
search — bitset breadth-first search over the whole grid as one big integer
for open/braided mazes, a segment-jumping tree DFS for single-path
(serpentine/spiral) mazes, dead-end stripping plus cell BFS for near-tree
shapes, and a bounding-box crop with Manhattan-bound verification for dense
mazes. Every fast path is verified before its answer is trusted, with
fallbacks to plain BFS.

## Running

Grading mode (files): place the test batch at `/input/<id>.in`, then run

```
python3 main.py
```

and read the answers from `/output/<id>.out` (one integer per line, in input
order).

Sample mode (standard input/output, as in the competition's free-sample
check): when no `/input/*.in` file is present, the program reads the batch
from stdin and writes the answers to stdout:

```
python3 main.py < sample.txt
```

## Input format

```
T
R C
< R lines of C characters: '.' open, '#' wall, 'S' start, 'E' exit >
... (repeated T times)
```

with `1 <= T <= 64` and `2 <= R, C <= 120`.
