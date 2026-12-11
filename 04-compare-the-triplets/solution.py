#!/usr/bin/env python3
"""
Problem 4: Compare the Triplets (HackerRank)
Topic: Basic Implementation
Time Complexity: O(1) - constant 3-element comparison
Space Complexity: O(1) - constant 2-element score output
"""

import os


def compareTriplets(a: list[int], b: list[int]) -> list[int]:
    """Compare two 3-element rating triplets and return [alice_score, bob_score]."""
    alice_score = 0
    bob_score = 0

    for alice_val, bob_val in zip(a, b):
        if alice_val > bob_val:
            alice_score += 1
        elif bob_val > alice_val:
            bob_score += 1

    return [alice_score, bob_score]


if __name__ == "__main__":
    fptr = open(os.environ["OUTPUT_PATH"], "w") if "OUTPUT_PATH" in os.environ else None
    a = list(map(int, input().rstrip().split()))
    b = list(map(int, input().rstrip().split()))
    result = compareTriplets(a, b)
    if fptr:
        fptr.write(" ".join(map(str, result)) + "\n")
        fptr.close()
    else:
        print(" ".join(map(str, result)))
