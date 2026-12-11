#!/usr/bin/env python3
"""
Bonus 3-Star Badge Challenge: Balanced Brackets (HackerRank)
Time Complexity: O(N) - single pass with stack push/pop
Space Complexity: O(N) - auxiliary stack for unmatched opening brackets
"""

def isBalanced(s: str) -> str:
    pairs = {")": "(", "]": "[", "}": "{"}
    stack: list[str] = []
    for ch in s:
        if ch in "([{":
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return "NO"
    return "YES" if not stack else "NO"
