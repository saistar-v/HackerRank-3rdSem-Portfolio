# 03 — Time Conversion

- **HackerRank Link:** https://www.hackerrank.com/challenges/time-conversion
- **Topic:** Strings & Logic
- **Key Concept:** 12-hour AM/PM to 24-hour military time formatting

## Problem Summary
Given a 12-hour time string in `hh:mm:ssAM` or `hh:mm:ssPM` format, convert it to 24-hour military time (`HH:MM:SS`).

## Approach & Optimization
Slice the fixed-position substrings directly (`s[:2]` for hours, `s[2:-2]` for `:mm:ss`, `s[-2:]` for `AM`/`PM`) and handle midnight (`12:xx:xxAM -> 00:xx:xx`) and afternoon hours (`01..11PM -> 13..23`) without regex or datetime parsing overhead.

## Complexity Analysis
- **Time Complexity:** `O(1)` — fixed 10-character input string.
- **Space Complexity:** `O(1)` — fixed 8-character output string.
