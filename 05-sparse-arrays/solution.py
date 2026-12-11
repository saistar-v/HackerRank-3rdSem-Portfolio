#!/usr/bin/env python3
"""
Problem 5: Sparse Arrays (HackerRank)
Topic: Hash Maps / Strings
Time Complexity: O(N + Q) - O(N) hash map construction + O(Q) O(1) average lookups
Space Complexity: O(N) - frequency dictionary storing at most N distinct strings
"""

from collections import Counter
import os


def matchingStrings(stringList: list[str], queries: list[str]) -> list[int]:
    """Return occurrence counts for each query string using an O(N) frequency map."""
    freq = Counter(stringList)
    return [freq.get(query, 0) for query in queries]


if __name__ == "__main__":
    fptr = open(os.environ["OUTPUT_PATH"], "w") if "OUTPUT_PATH" in os.environ else None
    stringList_count = int(input().strip())
    stringList = [input() for _ in range(stringList_count)]
    queries_count = int(input().strip())
    queries = [input() for _ in range(queries_count)]
    result = matchingStrings(stringList, queries)
    if fptr:
        fptr.write("\n".join(map(str, result)) + "\n")
        fptr.close()
    else:
        print("\n".join(map(str, result)))
