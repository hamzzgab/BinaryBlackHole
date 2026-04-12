# Trees

## TreeNode

A binary tree node with `left`, `val`, and `right` fields. Includes `insert_bst()` for building a BST recursively, and a `display()` method that prints the tree using the `treelib` library.

**Source:** [`src/main/trees/tree_node.py`](../src/main/trees/tree_node.py)

```
        4
       / \
      2   6
     / \ / \
    1  3 5  7
```

---

## TreeMap (BST)

A key-value binary search tree. For any node, all keys in the left subtree are smaller and all keys in the right subtree are larger. Values are arbitrary data associated with each key.

**Source:** [`src/main/trees/tree_map.py`](../src/main/trees/tree_map.py)

### Operations

| Operation | Time (avg) | Time (worst) | Notes |
|---|---|---|---|
| `insert(key, val)` | O(log n) | O(n) | Overwrites value if key exists |
| `get(key)` | O(log n) | O(n) | Returns `None` if key not found |
| `get_min()` | O(log n) | O(n) | Leftmost node |
| `get_max()` | O(log n) | O(n) | Rightmost node |
| `remove(key)` | O(log n) | O(n) | Uses in-order successor for two-child case |
| `inorder_traversal()` | O(n) | O(n) | Returns sorted list of values |

Worst-case O(n) occurs when the tree is unbalanced (e.g. inserting already-sorted keys).

### Delete: Two-Child Case

When deleting a node with two children, replacing it with its in-order successor (smallest value in the right subtree) maintains the BST property.

```
Delete 4:        Find successor (5):    Result:
    4                  4                  5
   / \                / \               / \
  2   6    →         2   6    →        2   6
     / \                / \               \
    5   7              5   7               7
                        ↑
                    successor
```

---

## Problems

### Inorder Traversal

**Source:** [`src/main/trees/inorder_traversal.py`](../src/main/trees/inorder_traversal.py)

Traverses a binary tree in left→root→right order. For a BST this produces values in sorted order. Implemented recursively.

```python
inorder_traversal(root)  # [1, 2, 3, 4, 5, 6, 7]
```

### Search in BST

**Source:** [`src/main/trees/search_bst.py`](../src/main/trees/search_bst.py)

Finds the subtree rooted at the node with the given value. Returns `None` if not found.
