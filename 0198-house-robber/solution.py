# 198. House Robber (Medium)
# https://leetcode.com/problems/house-robber/
# Tags: Array, Dynamic Programming
# Status: local tests pass
# Approach: top-down recursion with @cache; dp(i) = max(nums[i] + dp(i+2), dp(i+1))
# Complexity: O(n) time, O(n) space (cache and recursion depth n; fine for n <= 100)
# Run: python3 0198-house-robber/solution.py

from typing import List
from functools import cache

class Solution:
    def rob(self, nums: List[int]) -> int:
        
        @cache
        def dp(i: int) -> int:
            if i>= len(nums): return 0

            return max(nums[i]+dp(i+2), dp(i+1))

        return dp(0)


if __name__ == '__main__':
    solution = Solution()

    cases = [
        ([1, 2, 3, 1], 4),
        ([2, 7, 9, 3, 1], 12),
        ([5], 5),          # a single house
        ([2, 1, 1, 2], 4), # best is the first and the last, skipping two in a row
        ([0, 0], 0),
    ]
    for nums, expected in cases:
        got = solution.rob(nums)
        assert got == expected, f"{nums}: got {got}, expected {expected}"

    print("all tests passed")
