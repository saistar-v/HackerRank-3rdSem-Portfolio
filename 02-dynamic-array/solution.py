#!/usr/bin/env python3
"""
Problem 2: Dynamic Array (HackerRank)
Topic: Data Structures / Vectors
Time Complexity: O(N + Q) - O(N) list initialization and O(1) amortized per query
Space Complexity: O(N + Q) - N sequences storing at most Q appended elements
"""

import os


def dynamicArray(n: int, queries: list[list[int]]) -> list[int]:
    """Execute type-1 append and type-2 XOR-indexed lookup queries on N dynamic arrays."""
    sequences: list[list[int]] = [[] for _ in range(n)]
    last_answer = 0
    results: list[int] = []

    for query in queries:
        q_type, x, y = query
        idx = (x ^ last_answer) % n

        if q_type == 1:
            sequences[idx].append(y)
        elif q_type == 2:
            seq = sequences[idx]
            last_answer = seq[y % len(seq)]
            results.append(last_answer)

    return results


if __name__ == "__main__":
    fptr = open(os.environ["OUTPUT_PATH"], "w") if "OUTPUT_PATH" in os.environ else None
    first_multiple_input = input().rstrip().split()
    n = int(first_multiple_input[0])
    q = int(first_multiple_input[1])
    queries = [list(map(int, input().rstrip().split())) for _ in range(q)]
    result = dynamicArray(n, queries)
    if fptr:
        fptr.write("\n".join(map(str, result)) + "\n")
        fptr.close()
    else:
        print("\n".join(map(str, result)))
