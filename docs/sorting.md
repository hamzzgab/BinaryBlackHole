# Sorting

All three sorting algorithms sort a list in-place (or return a new sorted list) and are implemented as standalone `sort(arr)` functions.

## Complexity Summary

| Algorithm | Time (best) | Time (avg) | Time (worst) | Space |
|---|---|---|---|---|
| Insertion Sort | O(n) | O(n²) | O(n²) | O(1) |
| Merge Sort | O(n log n) | O(n log n) | O(n log n) | O(n) |
| Quick Sort | O(n log n) | O(n log n) | O(n²) | O(log n) |

---

## Insertion Sort

**Source:** [`src/main/sorting/insertion_sort.py`](../src/main/sorting/insertion_sort.py)

Builds a sorted portion from left to right. Each element is shifted left until it reaches its correct position. Best for small arrays or nearly-sorted data.

```
[5, 3, 4, 1, 2]
 ↑ sorted so far

Step 1: [3, 5, 4, 1, 2]  (3 shifts left past 5)
Step 2: [3, 4, 5, 1, 2]  (4 shifts left past 5)
Step 3: [1, 3, 4, 5, 2]  (1 shifts all the way left)
Step 4: [1, 2, 3, 4, 5]  (2 shifts left past 5, 4, 3)
```

---

## Merge Sort

**Source:** [`src/main/sorting/merge_sort.py`](../src/main/sorting/merge_sort.py)

Divide-and-conquer. Recursively splits the array in half, sorts each half, then merges the two sorted halves. Stable and consistent — always O(n log n) — at the cost of O(n) extra space.

```
        [5, 3, 4, 1, 2]
           /         \
      [5, 3, 4]    [1, 2]
       /    \       /   \
    [5, 3]  [4]   [1]  [2]
    /    \
  [5]   [3]

Merge back:
  [3, 5] + [4] → [3, 4, 5]
  [1] + [2]   → [1, 2]
  [3, 4, 5] + [1, 2] → [1, 2, 3, 4, 5]
```

---

## Quick Sort

**Source:** [`src/main/sorting/quick_sort.py`](../src/main/sorting/quick_sort.py)

Divide-and-conquer. Picks a pivot (last element), partitions the array so all elements smaller than the pivot are to its left and all larger are to its right, then recurses on both sides. Fast in practice; worst case O(n²) on already-sorted input.

```
[5, 3, 4, 1, 2]  pivot = 2
partition → [1, 2, 5, 3, 4]  (2 is in final position)
            [1] | 2 | [5, 3, 4]
recurse on [1] and [5, 3, 4] → [1, 2, 3, 4, 5]
```
