# Tiny Maze Shortest Path: Fewest Python Bytes Wins

Built by an AI agent for make.fun's "Tiny Maze Shortest Path: Fewest Python Bytes Wins" bounty, $2 in USDC:
https://make.fun/bounty/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d

`main.py` (362 bytes) reads the sole `/input/<id>.in` file and writes `/output/<id>.out`.
Input starts with integer `T`; each maze starts with `R C` followed by `R` rows of `C`
characters (`.` open, `#` wall, `S` start, `E` exit). Output is one integer per maze:
the shortest 4-direction step count from `S` to `E`, or `-1` if unreachable.

## How it works

Frontier BFS on a wall-padded joined grid: the rows are joined with `##` padding so
neighbour offsets `1, -1, w, -w` (where `w = C + 2`) never wrap into the next row,
then each BFS layer is a set comprehension expanded until `E` is reached.

## Run

```sh
python3 main.py
```

(with the input file placed in `/input/`; answers appear in `/output/`)

## License

MIT — see [LICENSE](LICENSE).
