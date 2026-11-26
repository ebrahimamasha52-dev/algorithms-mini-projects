# Island Counter

Mini project for the graph traversal lecture (Algorithms: Analysis and Design).
Counts the islands in a grid of land (1) and water (0) using BFS and DFS flood fill.

## Files
- `island_counter.py`: BFS version, DFS version (iterative, with a stack), island labeling, grid parser, command line tool
- `test_island_counter.py`: unit tests
- `benchmark.py`: times BFS and DFS on random grids from 100x100 to 1200x1200; writes `results.csv`, `islands_time.png` and `islands_example.png`
- `example_grid.txt`: small grid with 3 islands

## How to run
```
pip install -r requirements.txt
python -m unittest test_island_counter.py
python island_counter.py example_grid.txt
python benchmark.py
```

## How it works
Scan every cell. When an unvisited land cell is found, count a new island and flood fill from it (BFS with a queue or DFS with a stack), marking every connected land cell as visited. Cells are connected up, down, left and right. With `diagonal=True` the four diagonal neighbors count too.

## Complexity
- Time: O(R x C), since every cell is visited once and each cell checks a constant number of neighbors
- Space: O(R x C) for the visited array, plus the queue or stack

## Notes
- The DFS is iterative so large grids do not hit Python's recursion limit.
- The input grid is never modified.
- In the benchmark, each cell is land with probability 0.4 and the random seed is fixed.

## Findings
Write your own summary here after running `benchmark.py`.
