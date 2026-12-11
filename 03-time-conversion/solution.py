#!/usr/bin/env python3
"""
Problem 3: Time Conversion (HackerRank)
Topic: Strings & Logic
Time Complexity: O(1) - fixed-length 10-character string parsing and formatting
Space Complexity: O(1) - fixed-length 8-character output string
"""

import os


def timeConversion(s: str) -> str:
    """Convert 12-hour AM/PM time (hh:mm:ssAM/PM) to 24-hour military format (HH:MM:SS)."""
    period = s[-2:]
    hour = int(s[:2])
    rest = s[2:-2]

    if period == "AM" and hour == 12:
        hour = 0
    elif period == "PM" and hour != 12:
        hour += 12

    return f"{hour:02d}{rest}"


if __name__ == "__main__":
    fptr = open(os.environ["OUTPUT_PATH"], "w") if "OUTPUT_PATH" in os.environ else None
    s = input().strip()
    result = timeConversion(s)
    if fptr:
        fptr.write(result + "\n")
        fptr.close()
    else:
        print(result)
