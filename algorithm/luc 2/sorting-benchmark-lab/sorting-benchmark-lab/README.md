# Sorting Benchmark Lab

Course mini project (CS314, Divide and Conquer).
Compares insertion sort, merge sort, quicksort and Python's built-in `sorted()` on sorted, reversed and random data.

## Files
- `sorts.py`: the four algorithms
- `test_sorts.py`: unit tests
- `benchmark.py`: runs the experiments, writes `results.csv` and `results.png`

## How to run
```
pip install -r requirements.txt
python -m unittest test_sorts.py
python benchmark.py
```

## Setup
- Input sizes: 10^3 to 10^5 (insertion sort stops at 10^4 because it is O(n^2) and too slow in Python)
- Each measurement is the best of 3 runs, using `time.perf_counter`
- Quicksort uses a random pivot and a three-way split

## Expected behavior
| Algorithm | Best | Average | Worst |
|---|---|---|---|
| Insertion | O(n) | O(n^2) | O(n^2) |
| Merge | O(n log n) | O(n log n) | O(n log n) |
| Quick (random pivot) | O(n log n) | O(n log n) | O(n^2), unlikely |
| sorted() (Timsort) | O(n) | O(n log n) | O(n log n) |

## Results
Add your own results here after running `benchmark.py` (see `results.png`), and write what you observed.
