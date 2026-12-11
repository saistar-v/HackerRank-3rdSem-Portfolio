# 02 — Dynamic Array

- **HackerRank Link:** https://www.hackerrank.com/challenges/dynamic-array
- **Topic:** Data Structures / Vectors
- **Key Concept:** 2D nested sequence manipulation, bitwise XOR indexing

## Problem Summary
Maintain `n` empty 0-indexed dynamic arrays (`sequences`) and an integer `last_answer = 0`. Process `q` queries:
1. `1 x y`: Compute `idx = (x ^ last_answer) % n` and append `y` to `sequences[idx]`.
2. `2 x y`: Compute `idx = (x ^ last_answer) % n`, update `last_answer = sequences[idx][y % len(sequences[idx])]`, and record `last_answer`.

## Approach & Optimization
Pre-allocate `n` empty lists and use Python dynamic array indexing (`list.append` and `O(1)` random access) along with bitwise XOR (`^`) and modulo arithmetic.

## Complexity Analysis
- **Time Complexity:** `O(N + Q)` — `O(N)` to initialize `N` lists and `O(1)` amortized per query across `Q` queries.
- **Space Complexity:** `O(N + Q)` (bounded by `O(N)` empty sequence headers plus at most `Q` appended elements).
