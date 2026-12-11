#!/usr/bin/env python3
"""
Bonus 3-Star Badge Challenge: Left Rotation (HackerRank)
Time Complexity: O(N) - slice concatenation after modulo shift
Space Complexity: O(N) - rotated output array
"""

def rotateLeft(d: int, arr: list[int]) -> list[int]:
    d %= len(arr)
    return arr[d:] + arr[:d]
