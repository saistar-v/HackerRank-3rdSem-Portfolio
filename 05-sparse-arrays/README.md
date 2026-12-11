# 05 — Sparse Arrays

- **HackerRank Link:** https://www.hackerrank.com/challenges/sparse-arrays
- **Topic:** Hash Maps / Strings
- **Key Concept:** Frequency mapping, string matching efficiency

## Problem Summary
Given an array `stringList` of `N` strings and an array `queries` of `Q` query strings, determine how many times each query string occurs in `stringList`.

## Approach & Optimization
Precompute string frequencies in a hash map (`collections.Counter(stringList)`) in a single linear pass, then answer each of the `Q` queries in `O(1)` average lookup time. This avoids the naive `O(N * Q)` nested linear scan.

## Complexity Analysis
- **Time Complexity:** `O(N + Q)` — `O(N)` hash table build plus `O(Q)` average-case lookups.
- **Space Complexity:** `O(N)` — frequency dictionary storing at most `N` unique strings.
