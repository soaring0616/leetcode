# 1. Two Sum (Easy)
# https://leetcode.com/problems/two-sum/
# Tags: Array, Hash Table
# Status: local tests pass
# Approach: one pass with a dict from value to index; look up target - num before storing num
# Complexity: O(n) time, O(n) space
# Run: python3 0001-two-sum/solution.py

from typing import List


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i, num in enumerate(nums):
            if target-num in seen:
                return [seen[target-num], i]
            seen[num] = i


if __name__ == '__main__':
    solution = Solution()

    cases = [
        ([2, 7, 11, 15], 9, [0, 1]),
        ([3, 2, 4], 6, [1, 2]),
        ([3, 3], 6, [0, 1]),                 # the same value twice
        ([-1, -2, -3, -4, -5], -8, [2, 4]),  # negative numbers
    ]
    for nums, target, expected in cases:
        got = solution.twoSum(nums, target)
        assert got == expected, f"{nums}, target {target}: got {got}, expected {expected}"

    print("all tests passed")
