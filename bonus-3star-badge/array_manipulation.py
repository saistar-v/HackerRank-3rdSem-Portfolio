#!/usr/bin/env python3
"""
Bonus 3-Star Badge Challenge: Array Manipulation (HackerRank)
Time Complexity: O(N + M) - prefix difference array accumulation
Space Complexity: O(N) - difference array of length N + 2
"""

def arrayManipulation(n: int, queries: list[list[int]]) -> int:
    diff = [0] * (n + 2)
    for a, b, k in queries:
        diff[a] += k
        diff[b + 1] -= k

    max_val = 0
    curr = 0
    for i in range(1, n + 1):
        curr += diff[i]
        if curr > max_val:
            max_val = curr
    return max_val
