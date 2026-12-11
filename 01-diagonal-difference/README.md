# 01 — Diagonal Difference

- **HackerRank Link:** https://www.hackerrank.com/challenges/diagonal-difference
- **Topic:** 2D Arrays / Matrices
- **Key Concept:** Matrix traversal, primary and secondary diagonal sums

## Problem Summary
Given a square $N \times N$ integer matrix `arr`, calculate the absolute difference between the sums of its primary diagonal (`arr[i][i]`) and secondary diagonal (`arr[i][N - 1 - i]`).

## Approach & Optimization
Instead of scanning every $N^2$ element with nested loops (`if i == j` and `if i + j == n - 1`), traverse only the diagonal indices in a single loop `for i in range(n)`.

## Complexity Analysis
- **Time Complexity:** `O(N)` — visits each of the $N$ rows once.
- **Space Complexity:** `O(1)` — uses only constant scalar accumulators (`primary_sum`, `secondary_sum`).
