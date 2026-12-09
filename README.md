[![64-Maze Blitz](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![Rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/satsuki-sys/maze-blitz-solver/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![Reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/satsuki-sys/maze-blitz-solver/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

# maze-blitz-solver

Fast Python 3.13 solver for the [64-Maze Blitz](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142) bounty on make.fun: given a batch of grid mazes, find the fewest 4-directional steps from `S` to `E` in each, or `-1` if unreachable.

## How it runs

The entry reads the batch from `/input/<id>.in` (the only file in `/input`) and writes one answer per maze to `/output/<id>.out`. Standard input and output are not used in grading.

## Method

Bidirectional breadth-first search over a flat grid padded with a wall border, so no bounds checks are needed. One integer array encodes distance from both ends at once (positive from `S`, negative from `E`); each layer is expanded in full and the smallest meeting total over the whole layer is the answer, which keeps the result exact. That makes open grids and pocketed-unreachable mazes much cheaper than a one-way search while staying exact on corridors.

## Local check

```sh
python3 main.py <input.in> <output.out>
```

Verified against all three public examples (`ex1-brief`, `ex2-edges`, `p1-practice`) and against a plain reference BFS on 30,000 random mazes with no mismatch. Practice test runs in ~17 ms of solve time (plus interpreter start-up) on this machine.
