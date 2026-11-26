# Empirical Analysis of Insertion Sort

Mini project for Algorithms: Analysis and Design.

## What it does
1. Implements insertion sort and counts comparisons and shifts.
2. Times it for n = 100 to 5,000 on sorted, reversed and random inputs.
3. Plots running time against n and against reference curves c*n and c*n^2.
4. Compares it with merge sort on random input.

## Files
- `insertion_sort.py`: insertion sort (returns the sorted list, comparisons, shifts) and merge sort
- `experiment.py`: runs the experiments and writes `results.csv`, `insertion_vs_curves.png`, `insertion_vs_merge.png`
- `test_insertion_sort.py`: unit tests

## How to run
```
pip install -r requirements.txt
python -m unittest test_insertion_sort.py
python experiment.py
```

## Notes
- Each time is the best of 3 runs (`time.perf_counter`).
- For [4,3,2,1] the code gives 6 comparisons and 6 shifts. For [1,2,3,4] it gives 3 comparisons and 0 shifts.
- Reference curves are scaled to match the measured time at n = 5,000.

## Findings
Write your own summary here after running `experiment.py`.
