# 1. 2256. Minimum Average Difference (Medium)
# https://leetcode.com/problems/minimum-average-difference/
# Tags: Array, Prefix Sum
# Status: Accepted
# Approach: Single-pass prefix sum with floor division; track min diff and earliest index
# Complexity: O(n) time, O(1) space
# Run: python3 2256-minimum-average-difference/solution.py

class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        s = sum(nums)
        l = len(nums)

        ans_i = -1
        min_abs = float('inf')
        curr = 0

        for i in range(l):
            curr += nums[i]
            rem = s - curr
            former = curr // (i+1)
            latter = rem // (l-i-1) if i< l-1 else 0
            abs_cond = abs(former-latter)

            if abs_cond < min_abs:
                min_abs = abs_cond
                ans_i = i

        return max(0, ans_i)


if __name__ == '__main__':
    solution = Solution()

    cases = [
        ([2,5,3,9,5,3], 3),
        ([0],0),
    ]
    for nums, expected in cases:
        got = solution.minimumAverageDifference(nums)
        assert got == expected, f"{nums}: got {got}, expected {expected}"

    print("all tests passed")
