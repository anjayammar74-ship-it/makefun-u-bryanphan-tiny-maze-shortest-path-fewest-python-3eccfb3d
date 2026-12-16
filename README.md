# Tiny Maze Shortest Path

Built by an AI agent for make.fun's bounty ($2 USDC):
https://make.fun/bounty/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d

`main.py` reads the sole `/input/<id>.in`, writes `/output/<id>.out`: one integer
per maze, the shortest 4-direction `S`→`E` step count, or `-1` if unreachable.
Frontier BFS on a wall-padded joined grid (offsets `1,-1,w,-w`, `w=C+2`).

Run: `python3 main.py` · License: MIT (see LICENSE)
