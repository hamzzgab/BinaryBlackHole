# Recursion

Recursion is when a function calls itself with a smaller input until it hits a **base case** — a condition where the answer is known directly without further recursion.

Every recursive function needs:
1. **Base case** — stops the recursion
2. **Recursive case** — breaks the problem into a smaller version of itself

---

## Factorial

**Source:** [`src/main/recursion/factorial.py`](../src/main/recursion/factorial.py)

`n!` is the product of all integers from 1 to n. By definition `0! = 1`.

```
fact(4)
  = 4 × fact(3)
        = 3 × fact(2)
                = 2 × fact(1)
                        = 1 × fact(0)
                                = 1   ← base case
```

**Call stack (unwinding):**
```
fact(0) → 1
fact(1) → 1 × 1 = 1
fact(2) → 2 × 1 = 2
fact(3) → 3 × 2 = 6
fact(4) → 4 × 6 = 24
```

| n | n! |
|---|---|
| 0 | 1 |
| 1 | 1 |
| 5 | 120 |
| 10 | 3 628 800 |

Time: O(n) — one call per integer  
Space: O(n) — call stack depth

---

## Fibonacci

**Source:** [`src/main/recursion/fibonacci_series.py`](../src/main/recursion/fibonacci_series.py)

Each Fibonacci number is the sum of the two before it: `fib(n) = fib(n-1) + fib(n-2)`. Base cases: `fib(0) = 0`, `fib(1) = 1`.

```
fib(5)
├── fib(4)
│   ├── fib(3)
│   │   ├── fib(2)
│   │   │   ├── fib(1) → 1
│   │   │   └── fib(0) → 0
│   │   └── fib(1) → 1
│   └── fib(2)
│       ├── fib(1) → 1
│       └── fib(0) → 0
└── fib(3)
    ├── fib(2)
    │   ├── fib(1) → 1
    │   └── fib(0) → 0
    └── fib(1) → 1
```

This naïve recursive implementation recalculates the same sub-problems many times (e.g. `fib(2)` is computed three times above).

| n | fib(n) |
|---|---|
| 0 | 0 |
| 1 | 1 |
| 5 | 5 |
| 10 | 55 |

Time: O(2ⁿ) — exponential due to repeated subproblems  
Space: O(n) — maximum call stack depth

!!! note "Memoisation"
    Caching results with `@functools.lru_cache` or a dictionary reduces time to O(n).
