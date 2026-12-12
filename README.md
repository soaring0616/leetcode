# LeetCode

My LeetCode solutions in C, C++ and Python, moved here from the `leetcodes/`
folder of my cs-practice repository. Each problem has its own folder, and each
file in it is a standalone program whose `main` (or `if __name__ == '__main__':`)
block checks the examples with `assert`.

## Problems

| # | Problem | Difficulty | C | C++ | Python | Rust | 
|---|---------|------------|---|-----|--------| ---- |
| 0001 | [Two Sum](https://leetcode.com/problems/two-sum/) | Easy | [c](0001-two-sum/solution.c) | [cpp](0001-two-sum/solution.cpp) | [py](0001-two-sum/solution.py) | |
| 0002 | [Add Two Numbers](https://leetcode.com/problems/add-two-numbers/) |Medium | [c](0002-add-two-numbers/solution.c) | [cpp](0002-add-two-numbers/solution.cpp) | [c](0002-add-two-numbers/solution.py) | |
| 0070 | [Climbing Stairs](https://leetcode.com/problems/climbing-stairs/)  |Easy | | | [py](0070-climbing-stairs/solution.py) | |
| 0121 | [Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/) | Easy | | [cpp](0121-best-time-to-buy-and-sell-stock/solution.cpp) | [py](0121-best-time-to-buy-and-sell-stock/solution.py) | |
<<<<<<< HEAD
| 0198 | [House Robber](https://leetcode.com/problems/house-robber/) | Medium | | [cpp](0198-house-robber/solution.cpp) | [py](0198-house-robber/solution.py) |
| 1267 | [Count Servers that Communicate]()) |  | | | |
| 1882 | [Process Tasks Using Servers]([https://leetcode.com/problems/house-robber/](https://leetcode.com/problems/process-tasks-using-servers/)) |  | | | |
| 2301 | [Match Substring After Replacement](https://leetcode.com/problems/match-substring-after-replacement/) | Hard | | | [py](2301-match-substring-after-replacement/solution.py) |
=======
| 0198 | [House Robber](https://leetcode.com/problems/house-robber/) | Medium | | [cpp](0198-house-robber/solution.cpp) | [py](0198-house-robber/solution.py) | |
| 1882 | [Process Tasks Using Servers](https://leetcode.com/problems/process-tasks-using-servers) | Medium | [c](1882-process-tasks-using-servers/solution.c) | [cpp](1882-process-tasks-using-servers/solution.cpp) | [py](1882-process-tasks-using-servers/solution.py) | [rs](1882-process-tasks-using-servers/solution.rs) |
>>>>>>> a2c411e (add 1882 process tasks using servers)
| 2747 | [Count Zero Request Servers](https://leetcode.com/problems/count-zero-request-servers)| Medium| [c](2747-count-zero-request-server/solution.c) | [cpp](2747-count-zero-request-server/solution.cpp) | [py](2747-count-zero-request-server/solution.py) | [rust](2747-count-zero-request-server/solution.rs) |
| 2256 | [Minimum Average Difference](https://leetcode.com/problems/count-zero-request-servers)| Medium | | | [py](2256-minimum-average-difference/solution.py) |  |
| 3884 | [First Matching Character From Both Ends](https://leetcode.com/problems/count-zero-request-servers)| Easy | | | [py](3884-first-matching-character-from-both-ends) |  |
| 4053 | [Minimum Operations to Make Every Element Palindromic](https://leetcode.com/problems/minimum-operations-to-make-every-element-palindromic/) (first attempt, not passing yet) | Medium | | | [py](4053-minimum-operations-to-make-every-element-palindromic/attempt1.py) | |

## Running

Run everything from the repository root. C and C++ programs are built into
`build/`, which `.gitignore` keeps out of commits; create it once with
`mkdir -p build`. The exact command is also on the `Build:` line at the top of
each C/C++ file.

### c
```sh
gcc -std=c99 -Wall -o build/0001_c 0001-two-sum/solution.c && ./build/0001_c
```

### c++
```sh
g++ -std=c++11 -Wall -o build/0198_cpp 0198-house-robber/solution.cpp && ./build/0198_cpp
```

### python
```sh
python3 0198-house-robber/solution.py
```

### rust
```sh
rustc -o build/2747_rs 2747-count-zero-request-server/solution.rs
```

## Adding a problem

1. Make a folder named after the 4-digit number and the problem's URL slug, e.g.
   `0121-best-time-to-buy-and-sell-stock/`, with `solution.c`, `solution.cpp`
   and/or `solution.py` inside (`attemptN.py` for work that does not pass yet).
2. Start each file with this header (`//` in C/C++, and `Build:` instead of `Run:`):
   ```python
   # 121. Best Time to Buy and Sell Stock (Easy)
   # https://leetcode.com/problems/best-time-to-buy-and-sell-stock/
   # Tags: Array, Dynamic Programming
   # Status: AC 2026-10-26              <- or WA on [65] / TLE / local tests pass
   # Approach: one pass; keep the lowest price so far and the best price - lowest
   # Complexity: O(n) time, O(1) space
   # Pitfall: (optional) what went wrong on the way
   # Run: python3 0121-best-time-to-buy-and-sell-stock/solution.py
   ```
3. End with a test block that checks the examples and a few edge cases (empty or
   single element, all equal, negatives) with `assert`, then prints
   `all tests passed`. Large inputs go in a data file next to the solution, like
   `0121-best-time-to-buy-and-sell-stock/tle_case.json`.
4. Add a row to the table above, and commit one problem at a time, e.g.
   `Add 0121 Best Time to Buy and Sell Stock (C++, Python)`.
