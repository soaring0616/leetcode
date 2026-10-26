# 4053. Minimum Operations to Make Every Element Palindromic (Medium)
# https://leetcode.com/problems/minimum-operations-to-make-every-element-palindromic/
# Tags: TODO
# Status: WA (noted as "[65] cannot pass"); on [65] this attempt returns 2, expected 5
# Approach: for each number, estimate the distance to a nearby palindrome from its digits
#           (special cases below 100), halve it (one operation changes a number by 2), sum
# Complexity: O(n * d) time for n numbers of d digits, O(n) space
# Run: python3 4053-minimum-operations-to-make-every-element-palindromic/attempt1.py
# check_by_claude.py in this folder has a brute force and a reference answer to test against.


class Solution:
    def minOperations(self, nums: list[int]) -> int:
        n = len(nums)
        ops = [0]*n

        for i in range(len(nums)):
            if nums[i] <10:
                ops[i] = 0

            elif nums[i]<100:
                if nums[i]%2==0:
                    if 10 <=nums[i]<=15:
                        ops[i] = (nums[i]-8)/2
                    elif 16 <=nums[i]<=23:
                        ops[i] = abs(nums[i]-22)/2
                    else:
                        ten_digit = (nums[i])/10
                        ops[i] = min(abs(nums[i] - ten_digit*11), abs(nums[i] - (ten_digit+1)*11)) / 2
                else:
                    ten_digit = (nums[i])/10
                    ops[i] = min(abs(nums[i] - ten_digit*11), abs(nums[i] - (ten_digit-1)*11)) / 2

            else:
                str_nums = str(nums[i])
                left = len(str_nums)-1
                right = 0
                #print(str_nums[left])
                diff = []

                while left>right:
                    if str_nums[left] == str_nums[right]:
                        diff.append(0)
                    else:
                        diff_elem = abs(int(str_nums[left]) - int(str_nums[right]))
                        diff.append(diff_elem)
                    left-=1
                    right+=1

                ops_elem = 0
                for di in range(len(diff)):
                    ops_elem += diff[di]*10**(di)/2
                ops[i] = ops_elem
                # print(ops)
        ans = int(sum(ops))
        return ans


if __name__ == '__main__':
    solution = Solution()

    cases = [
        # examples, checked against the brute force in check_by_claude.py
        ([10, 12, 14, 16], 9),
        ([9, 10, 11, 10], 2),
        ([125], 2),
        # the case this attempt gets wrong: 65 -> 55 takes 5 operations
        ([65], 5),
    ]
    for nums, expected in cases:
        got = solution.minOperations(nums)
        assert got == expected, f"{nums}: got {got}, expected {expected}"

    print("all tests passed")
