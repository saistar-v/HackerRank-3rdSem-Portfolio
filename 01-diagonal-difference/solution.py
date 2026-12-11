#!/usr/bin/env python3
"""
Problem 1: Diagonal Difference (HackerRank)
Topic: 2D Arrays / Matrices
Time Complexity: O(N) - single pass over the N diagonal index pairs
Space Complexity: O(1) - constant auxiliary memory
"""

import os


def diagonalDifference(arr: list[list[int]]) -> int:
    """Compute the absolute difference between primary and secondary diagonal sums."""
    n = len(arr)
    primary_sum = 0
    secondary_sum = 0

    for i in range(n):
        primary_sum += arr[i][i]
        secondary_sum += arr[i][n - 1 - i]

    return abs(primary_sum - secondary_sum)


if __name__ == "__main__":
    fptr = open(os.environ["OUTPUT_PATH"], "w") if "OUTPUT_PATH" in os.environ else None
    n = int(input().strip())
    arr = [list(map(int, input().rstrip().split())) for _ in range(n)]
    result = diagonalDifference(arr)
    if fptr:
        fptr.write(str(result) + "\n")
        fptr.close()
    else:
        print(result)
