# 04 — Compare the Triplets

- **HackerRank Link:** https://www.hackerrank.com/challenges/compare-the-triplets
- **Topic:** Basic Implementation
- **Key Concept:** Element-wise comparison & score tracking

## Problem Summary
Given two 3-element integer arrays `a` (Alice's ratings) and `b` (Bob's ratings), award 1 point to Alice if `a[i] > b[i]`, 1 point to Bob if `b[i] > a[i]`, and 0 points on ties.

## Approach & Optimization
Iterate over paired elements using `zip(a, b)` and increment scalar score counters in a single pass.

## Complexity Analysis
- **Time Complexity:** `O(1)` — always compares exactly 3 element pairs.
- **Space Complexity:** `O(1)` — uses two scalar counters and returns a 2-element list.
