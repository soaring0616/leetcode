# 70. Climbing Stairs (Easy)
# https://leetcode.com/problems/climbing-stairs/
# Tags: Math, Dynamic Programming, Memoization
# Status: local tests pass
# Approach: ways(n) = ways(n-1) + ways(n-2): the last move is either 1 step or 2 steps
#   climbStairs:    plain recursion
#   climbStairs_dp: bottom-up table
# Complexity: climbStairs exponential time (about 1.6^n, too slow for n = 45), O(n) stack;
#             climbStairs_dp O(n) time, O(n) space
# Run: python3 0070-climbing-stairs/solution.py

from typing import List
from functools import cache

class Solution:
    def climbStairs(self, n: int) -> int:
        if n <= 2:
            return n

        return self.climbStairs(n-1)+self.climbStairs(n-2)

    def climbStairs_dp(self, n: int) -> int:
        if n <=2:
            return n

        dp = [0]*(n+1)
        dp[1], dp[2] = 1, 2
        for i in range(3, n+1):
            dp[i] = dp[i-1] + dp[i-2]

        return dp[n]


if __name__ == '__main__':
    solution = Solution()

    cases = [(1, 1), (2, 2), (3, 3), (5, 8), (14, 610), (45, 1836311903)]
    for n, expected in cases:
        got = solution.climbStairs_dp(n)
        assert got == expected, f"climbStairs_dp({n}): got {got}, expected {expected}"
        if n <= 20:  # plain recursion is exponential, so only check it on small n
            got = solution.climbStairs(n)
            assert got == expected, f"climbStairs({n}): got {got}, expected {expected}"

    print("all tests passed")
