# 🐍 Blind 75 — Python DSA Mastery (From a JS Dev's Perspective)

> You know JS well. You understand Python syntax. Now let's **master DSA** the right way.

---

## 📋 What Is Blind 75?

Blind 75 is a curated list of 75 LeetCode problems that cover **every major DSA pattern**
used in technical interviews at top companies (Google, Meta, Amazon, etc.).

Mastering these 75 problems = mastering ~90% of interview patterns.

---

## 🗺️ Study Roadmap (in order)

| # | Topic | Problems | Estimated Time |
|---|-------|----------|----------------|
| 00 | Python for JS Devs (MUST READ FIRST) | - | 1 day |
| 01 | Arrays & Hashing | 9 problems | 3-4 days |
| 02 | Two Pointers | 5 problems | 2 days |
| 03 | Sliding Window | 4 problems | 2 days |
| 04 | Stack | 7 problems | 3 days |
| 05 | Binary Search | 5 problems | 2 days |
| 06 | Linked List | 6 problems | 3 days |
| 07 | Trees | 11 problems | 5 days |
| 08 | Tries | 3 problems | 2 days |
| 09 | Heap / Priority Queue | 4 problems | 2 days |
| 10 | Backtracking | 9 problems | 4 days |
| 11 | Graphs | 6 problems | 3 days |
| 12 | Advanced Graphs | 5 problems | 3 days |
| 13 | 1D Dynamic Programming | 12 problems | 5 days |
| 14 | 2D Dynamic Programming | 11 problems | 5 days |
| 15 | Greedy | 8 problems | 3 days |
| 16 | Intervals | 5 problems | 2 days |
| 17 | Math & Geometry | 8 problems | 3 days |
| 18 | Bit Manipulation | 7 problems | 3 days |

**Total: ~75 problems over ~8-10 weeks**

---

## 📁 Folder Structure

Each problem file follows this format:

```
PROBLEM_NAME.py
├── # Problem statement (what it asks)
├── # JS vs Python comparison (what's different)
├── # Intuition (how to THINK about it)
├── # Approach 1: Brute Force (with complexity)
├── # Approach 2: Optimized (with complexity)
├── # Line-by-line explanation
├── # Test cases with expected output
└── # Key insight summary
```

---

## ⚡ How to Use This Folder

1. **Read** `00_python_for_js_devs/` FIRST — it bridges your JS knowledge to Python
2. **For each problem:**
   - Try to solve it yourself for 20-30 mins
   - Open the solution file
   - Read EVERY comment — they are teaching tools, not just notes
   - Run the test cases
   - Re-implement from scratch without looking
3. **Spaced repetition:** Revisit problems after 3 days, 1 week, 2 weeks

---

## 🔑 Python vs JS Quick Reference

| Concept | JavaScript | Python |
|---------|-----------|--------|
| Array | `[]` | `[]` (list) |
| Object/Map | `{}` or `new Map()` | `{}` (dict) or `{}` (set) |
| Set | `new Set()` | `set()` |
| Length | `.length` | `len()` |
| Array append | `.push(x)` | `.append(x)` |
| Array remove last | `.pop()` | `.pop()` |
| For loop | `for (let i=0; i<n; i++)` | `for i in range(n):` |
| For of | `for (const x of arr)` | `for x in arr:` |
| Ternary | `a ? b : c` | `b if a else c` |
| Null check | `=== null` or `=== undefined` | `is None` |
| String to int | `parseInt(s)` | `int(s)` |
| Int to string | `String(n)` or `` `${n}` `` | `str(n)` |
| Infinity | `Infinity` | `float('inf')` |
| Math.max | `Math.max(a, b)` | `max(a, b)` |
| Sort | `.sort((a,b) => a-b)` | `.sort()` or `sorted()` |
| Slice | `.slice(i, j)` | `[i:j]` |
| Destructure | `const [a, b] = arr` | `a, b = arr` |

---

## 💡 Big O Quick Reference

| Notation | Name | Example |
|----------|------|---------|
| O(1) | Constant | Hash map lookup |
| O(log n) | Logarithmic | Binary search |
| O(n) | Linear | Single loop |
| O(n log n) | Log-linear | Merge sort |
| O(n²) | Quadratic | Nested loops |
| O(2ⁿ) | Exponential | Recursion/backtracking |
| O(n!) | Factorial | All permutations |

---

## 🎯 The Golden Rules of DSA

1. **Sorted array?** → Think Binary Search or Two Pointers
2. **Substring/subarray?** → Think Sliding Window
3. **Tree/graph traversal?** → Think DFS (recursion/stack) or BFS (queue)
4. **Optimal substructure?** → Think Dynamic Programming
5. **Find duplicates/count?** → Think Hash Map
6. **Need min/max efficiently?** → Think Heap
7. **Try ALL possibilities?** → Think Backtracking
8. **Overlapping subproblems?** → Think Memoization

---

Good luck! The goal isn't to memorize — it's to **recognize patterns**. 🚀
