# Arrays

## Dynamic Array

A dynamic array starts with a fixed capacity and doubles in size when full. Unlike Python's built-in `list`, this implementation makes the resizing mechanics explicit so you can see exactly what happens under the hood.

```
capacity = 3          capacity = 6 (after resize)
┌───┬───┬───┐         ┌───┬───┬───┬───┬───┬───┐
│ 1 │ 2 │ 3 │  →push→ │ 1 │ 2 │ 3 │ 4 │-1 │-1 │
└───┴───┴───┘         └───┴───┴───┴───┴───┴───┘
```

**Source:** [`src/main/arrays/dynamic_array.py`](../src/main/arrays/dynamic_array.py)

### Operations

| Operation | Time | Notes |
|---|---|---|
| `get(i)` | O(1) | Returns `None` if index out of bounds |
| `set(i, n)` | O(1) | No-op if index out of bounds |
| `append(n)` | O(1) amortised | Triggers O(n) resize when capacity is full |
| `pop()` | O(1) | Returns `None` if empty |
| `get_size()` | O(1) | Number of elements |
| `get_capacity()` | O(1) | Current allocated capacity |

---

## Stack

A fixed-size stack backed by an array. Raises `IndexError` when you try to pop or peek an empty stack.

```
push(1) push(2) push(3)
         top
          ↓
┌───┬───┬───┐
│ 1 │ 2 │ 3 │
└───┴───┴───┘
```

**Source:** [`src/main/arrays/stack.py`](../src/main/arrays/stack.py)

### Operations

| Operation | Time | Notes |
|---|---|---|
| `push(val)` | O(1) | Returns `None` silently if full |
| `pop()` | O(1) | Raises `IndexError` if empty |
| `top()` | O(1) | Raises `IndexError` if empty |
| `is_empty()` | O(1) | |
| `is_full()` | O(1) | |
| `len(stack)` | O(1) | Via `__len__` |

---

## Problems

### Valid Parentheses

**Source:** [`src/main/arrays/valid_parentheses.py`](../src/main/arrays/valid_parentheses.py)

Checks whether a string of brackets is correctly matched and nested. Uses a stack: push opening brackets, pop and verify when a closing bracket is seen.

```python
is_valid("([])")  # True
is_valid("([)]")  # False
is_valid("{[]}")  # True
```

### Remove Duplicates (In-Place)

**Source:** [`src/main/arrays/remove_duplicates.py`](../src/main/arrays/remove_duplicates.py)

Removes duplicates from a sorted array in-place using two pointers. O(1) extra space, O(n) time.

### Remove Element (In-Place)

**Source:** [`src/main/arrays/remove_element.py`](../src/main/arrays/remove_element.py)

Removes all occurrences of a target value from an array in-place. Returns the new length.
