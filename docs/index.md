# Binary Black Hole

A personal learning repo for data structures and algorithms, written in Python.

## Topics

| Topic | What's covered |
|---|---|
| [Arrays](arrays.md) | Dynamic arrays, stacks, parentheses validation, duplicate removal |
| [Linked Lists](linked_lists.md) | Singly, doubly, deque, browser history |
| [Trees](trees.md) | Binary search tree — insert, search, delete, traversals |
| [Sorting](sorting.md) | Insertion sort, merge sort, quick sort |
| [Recursion](recursion.md) | Factorial, Fibonacci |

## Repo Structure

```
src/
├── main/          # implementations
│   ├── arrays/
│   ├── linked_list/
│   ├── recursion/
│   ├── sorting/
│   └── trees/
└── test/          # mirrors main/
    ├── arrays/
    ├── linked_list/
    ├── recursion/
    ├── sorting/
    └── trees/
```

## Running Locally

```bash
pip install -r requirements.txt
python -m pytest
```

## Docs Locally

```bash
pip install mkdocs-material
mkdocs serve
```
