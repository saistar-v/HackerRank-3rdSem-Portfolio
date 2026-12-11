#!/usr/bin/env python3
"""
Bonus 3-Star Badge Challenge: Queue using Two Stacks (HackerRank)
Time Complexity: O(1) amortized per query, O(Q) total
Space Complexity: O(Q) - two stacks storing queued elements
"""

import sys


def main() -> None:
    data = sys.stdin.read().split()
    if not data:
        return
    q = int(data[0])
    in_stack: list[str] = []
    out_stack: list[str] = []
    idx = 1
    out: list[str] = []

    for _ in range(q):
        t = data[idx]
        idx += 1
        if t == "1":
            in_stack.append(data[idx])
            idx += 1
        elif t == "2":
            if not out_stack:
                while in_stack:
                    out_stack.append(in_stack.pop())
            if out_stack:
                out_stack.pop()
        elif t == "3":
            if not out_stack:
                while in_stack:
                    out_stack.append(in_stack.pop())
            out.append(out_stack[-1])

    if out:
        sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
