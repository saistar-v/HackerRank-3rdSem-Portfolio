# HackerRank Algorithmic Problem-Solving Portfolio (B25CS0311)

**Course:** 3rd Semester B.Tech — Computer Science & Engineering  
**Activity 8:** HackerRank Algorithmic Problem-Solving & Portfolio Integration  
**Public HackerRank Profile:** [https://www.hackerrank.com/profile/saihospet5](https://www.hackerrank.com/profile/saihospet5) (`@saihospet5`)  
**Earned Badge:** **Problem Solving ★★★ (3-Star Silver Badge — 210 Points)**  
**Language:** Python 3  

---

## Repository Structure

```text
HackerRank-3rdSem-Portfolio/
├── 01-diagonal-difference/
│   ├── README.md
│   └── solution.py
├── 02-dynamic-array/
│   ├── README.md
│   └── solution.py
├── 03-time-conversion/
│   ├── README.md
│   └── solution.py
├── 04-compare-the-triplets/
│   ├── README.md
│   └── solution.py
├── 05-sparse-arrays/
│   ├── README.md
│   └── solution.py
├── bonus-3star-badge/
│   ├── array_manipulation.py
│   ├── balanced_brackets.py
│   ├── left_rotation.py
│   └── queue_using_two_stacks.py
├── screenshots/
│   ├── hackerrank-3star-badge-profile.png
│   └── hackerrank-accepted-submissions.png
├── tests/
│   └── test_solutions.py
└── README.md
```

---

## Mandatory Problem Set — Time & Space Complexity Summary

| # | Problem Name | Topic / Category | Key Concept Evaluated | Time Complexity | Space Complexity | Status | Solution |
| :-: | :--- | :--- | :--- | :-: | :-: | :-: | :--- |
| 1 | [Diagonal Difference](https://www.hackerrank.com/challenges/diagonal-difference) | 2D Arrays / Matrices | Single-pass primary & secondary diagonal traversal | `O(N)` | `O(1)` | Accepted (11/11, 10.0 pts) | [`01-diagonal-difference/solution.py`](01-diagonal-difference/solution.py) |
| 2 | [Dynamic Array](https://www.hackerrank.com/challenges/dynamic-array) | Data Structures / Vectors | 2D nested dynamic sequences, bitwise XOR indexing | `O(N + Q)` | `O(N + Q)` | Accepted (11/11, 15.0 pts) | [`02-dynamic-array/solution.py`](02-dynamic-array/solution.py) |
| 3 | [Time Conversion](https://www.hackerrank.com/challenges/time-conversion) | Strings & Logic | 12-hour AM/PM to 24-hour military formatting | `O(1)` | `O(1)` | Accepted (10/10, 15.0 pts) | [`03-time-conversion/solution.py`](03-time-conversion/solution.py) |
| 4 | [Compare the Triplets](https://www.hackerrank.com/challenges/compare-the-triplets) | Basic Implementation | Element-wise comparison & score tracking | `O(1)` | `O(1)` | Accepted (8/8, 10.0 pts) | [`04-compare-the-triplets/solution.py`](04-compare-the-triplets/solution.py) |
| 5 | [Sparse Arrays](https://www.hackerrank.com/challenges/sparse-arrays) | Hash Maps / Strings | Frequency hash mapping for fast query lookup | `O(N + Q)` | `O(N)` | Accepted (13/13, 25.0 pts) | [`05-sparse-arrays/solution.py`](05-sparse-arrays/solution.py) |

### Additional Challenges Completed for 3-Star Silver Badge (`+135.0` pts → `210` pts total)

| Problem Name | Key Technique | Time Complexity | Space Complexity | Score | Solution |
| :--- | :--- | :-: | :-: | :-: | :--- |
| [Array Manipulation](https://www.hackerrank.com/challenges/crush) | Difference array + prefix sum | `O(N + M)` | `O(N)` | 60.0 pts (16/16) | [`bonus-3star-badge/array_manipulation.py`](bonus-3star-badge/array_manipulation.py) |
| [Queue using Two Stacks](https://www.hackerrank.com/challenges/queue-using-two-stacks) | Amortized two-stack FIFO queue | `O(1)` amortized/query | `O(Q)` | 30.0 pts (16/16) | [`bonus-3star-badge/queue_using_two_stacks.py`](bonus-3star-badge/queue_using_two_stacks.py) |
| [Balanced Brackets](https://www.hackerrank.com/challenges/balanced-brackets) | LIFO stack bracket matching | `O(N)` | `O(N)` | 25.0 pts (21/21) | [`bonus-3star-badge/balanced_brackets.py`](bonus-3star-badge/balanced_brackets.py) |
| [Left Rotation](https://www.hackerrank.com/challenges/array-left-rotation) | Modulo slice concatenation | `O(N)` | `O(N)` | 20.0 pts (10/10) | [`bonus-3star-badge/left_rotation.py`](bonus-3star-badge/left_rotation.py) |

---

## Verified HackerRank Badges & Accepted Submissions

### 1. Public Profile & 3-Star Silver Problem Solving Badge
![HackerRank 3-Star Problem Solving Badge](screenshots/hackerrank-3star-badge-profile.png)

### 2. Accepted Submissions (All 9 Challenges — 210.0 Points)
![HackerRank Accepted Submissions](screenshots/hackerrank-accepted-submissions.png)

---

## Local Verification

Run the unit test suite for all 5 mandatory problems:

```bash
python -m unittest discover -s tests -v
```
