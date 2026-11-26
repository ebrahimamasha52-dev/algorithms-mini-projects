# Top-K Frequent Words

Mini project for the Heap Sort lecture (Algorithms: Analysis and Design).
Reports the k most frequent words in a text using a min-heap of size k, without sorting every word.

## Milestones
1. Count words with a dictionary: `count_words`
2. Keep a min-heap of the k best (count, word) pairs: `_Entry` and `top_k_heap`
3. Push a word if the heap is not full or its count beats the root: `top_k_heap`
4. Print the heap contents sorted by count and time it: `main` in `top_k.py`

## Files
- `top_k.py`: tokenizer, word counter, heap-based top-k, full-sort version, command line tool
- `test_top_k.py`: unit tests
- `benchmark.py`: compares the heap, sorting all words and `heapq.nlargest`; writes `results.csv` and `topk_selection_time.png`
- `sample.txt`: small text for a quick demo

## How to run
```
pip install -r requirements.txt
python -m unittest test_top_k.py
python top_k.py sample.txt 5
python benchmark.py
```

## Complexity
- Counting: O(n) for n words
- Heap selection: O(u log k) for u unique words, with O(k) extra memory for the heap
- Sorting all unique words: O(u log u)

## Notes
- Ties in count are broken alphabetically, so the output is always the same.
- Words are lowercased and split with the pattern `[a-z0-9']+`.
- The extension (processing a stream in O(k) memory) is not implemented: the dictionary of counts still needs O(u) memory.

## Findings
Write your own summary here after running `benchmark.py`.
