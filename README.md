# LeetCode

My LeetCode solutions in C, C++ and Python, moved here from the `leetcodes/`
folder of my cs-practice repository. Each file is a standalone program with a
`main` (or `if __name__ == '__main__':`) block that runs the examples.

## Problems

| # | Problem | C | C++ | Python |
|---|---------|---|-----|--------|
| 0001 | Two Sum | [c](c/leetcode_0001_two_sum.c) | [cpp](cpp/leetcode_0001_two_sum.cpp) | [py](python3/leetcode_0001_two_sum.py) |
| 0070 | Climbing Stairs | | | [py](python3/leetcode_0070_climbing_stairs.py) |
| 0121 | Best Time to Buy and Sell Stock | | [cpp](cpp/leetcode121_to_123/leetcode_0121_buy_and_sell.cpp) | |
| 0123 | Best Time to Buy and Sell Stock III | |  | [py](python3/leetcode121_to_123/leetcode_0123_buy_and_sell.py) |
| 0198 | House Robber | | [cpp](cpp/leetcode_0198_house_robber.cpp) | [py](python3/leetcode_0198_house_robber.py) |
| 4053 | Minimum Operations to Make Every Element Palindromic (`minOperations`, first attempt, not passing yet) | | | [py](python3/leetcode4053/attempt1.py) |

## Running

### c
```sh
gcc -std=c99 -Wall -o leetcode_0001_two_sum c/leetcode_0001_two_sum.c && ./leetcode_0001_two_sum
```

### c++
```sh
g++ -std=c++11 -o leetcode_0198_house_robber cpp/leetcode_0198_house_robber.cpp && ./leetcode_0198_house_robber
```

### python
```sh
python3 python3/leetcode_0198_house_robber.py
```

Compiled programs are ignored by `.gitignore`, so they can be built next to the
sources without being committed.
