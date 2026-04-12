# Linked Lists

## Node Types

**Source:** [`src/main/linked_list/node.py`](../src/main/linked_list/node.py)

Two node classes are defined here and shared across all linked list implementations:

```
SinglyNode          DoublyNode
┌──────────┐        ┌──────────────────────────┐
│ val │next│        │ prev │ val │ next         │
└──────────┘        └──────────────────────────┘
```

`make_sentinel_pair()` creates the head/tail sentinel nodes used by `DoublyLinkedList` and `Deque`.

---

## Singly Linked List

A singly linked list where each node holds a value and a pointer to the next node. Uses decorator guards (`@init_head`, `@no_head`) to handle the empty-list case cleanly.

**Source:** [`src/main/linked_list/linked_list.py`](../src/main/linked_list/linked_list.py)

```
head
 ↓
┌───┐   ┌───┐   ┌───┐
│ 1 │──▶│ 2 │──▶│ 3 │──▶ None
└───┘   └───┘   └───┘
```

### Operations

| Operation | Time | Notes |
|---|---|---|
| `insert_head(val)` | O(1) | |
| `insert_tail(val)` | O(n) | Traverses to end |
| `delete_head()` | O(1) | Returns deleted value |
| `delete_tail()` | O(n) | Traverses to second-to-last |
| `delete_value(val)` | O(n) | Deletes first match |
| `search(val)` | O(n) | Returns index or `None` |
| `len(ll)` | O(n) | Via `__len__` |

### Operations (Functions)

**Source:** [`src/main/linked_list/ll_operations.py`](../src/main/linked_list/ll_operations.py)

Standalone functions for common linked list transformations:

- `merge(l1, l2)` — merge two sorted linked lists
- `reverse(head)` — reverse a linked list in-place

---

## Doubly Linked List

Uses sentinel head and tail nodes to simplify edge cases — insertions and deletions never need to check for `None` neighbours.

**Source:** [`src/main/linked_list/doubly_linked_list.py`](../src/main/linked_list/doubly_linked_list.py)

```
sentinel                                sentinel
  head    ┌───────────┐   ┌───────────┐  tail
┌──────┐  │prev│v│next│   │prev│v│next│  ┌──────┐
│  ·   │──▶   1      │──▶│   2        │──▶  ·   │
└──────┘  └─────────-┘   └───────────┘  └──────┘
```

### Operations

| Operation | Time |
|---|---|
| `add_at_head(val)` | O(1) |
| `add_at_tail(val)` | O(1) |
| `add_at_index(index, val)` | O(n) |
| `delete_at_index(index)` | O(n) |

---

## Deque (Double-Ended Queue)

Append and pop from both ends in O(1). Built on the same doubly-linked sentinel pattern as `DoublyLinkedList`.

**Source:** [`src/main/linked_list/deque.py`](../src/main/linked_list/deque.py)

### Operations

| Operation | Time | Notes |
|---|---|---|
| `append(val)` | O(1) | Add to right end |
| `appendleft(val)` | O(1) | Add to left end |
| `pop()` | O(1) | Remove from right; returns `-1` if empty |
| `popleft()` | O(1) | Remove from left; returns `-1` if empty |
| `is_empty()` | O(1) | |

---

## Browser History

Models browser navigation (visit, back, forward) using a doubly linked list. Each node holds a URL; back/forward navigation moves the current pointer.

**Source:** [`src/main/linked_list/browser_history.py`](../src/main/linked_list/browser_history.py)

```python
bh = BrowserHistory("home")
bh.visit("page1")
bh.visit("page2")
bh.back(1)      # "page1"
bh.forward(1)   # "page2"
```
