// 1. Two Sum (Easy)
// https://leetcode.com/problems/two-sum/
// Tags: Array, Hash Table
// Status: local tests pass
// Approach: one pass with a hash map from value to index; look up target - nums[i] before storing nums[i]
// Complexity: O(n) time, O(n) space
// Build: g++ -std=c++11 -Wall -o build/0001_cpp 0001-two-sum/solution.cpp && ./build/0001_cpp

#include <cassert>
#include <iostream>
#include <vector>
#include <unordered_map>

using namespace std;

class Solution{
public:
    vector<int> twoSum(vector<int>& nums, int target) {
        unordered_map<int, int> seen;

        for (int i = 0; i < nums.size(); i++) {
            int complement = target - nums[i];

            // Method 2: count()
            if (seen.count(complement)) {
                   // 1 -> true
                   return {seen[complement], i};
            }

            seen[nums[i]] = i;
        }
        return {};
    }
};

int main(){
    Solution solution;

    struct Case { vector<int> nums; int target; vector<int> expected; };
    vector<Case> cases = {
        {{2, 7, 11, 15}, 9, {0, 1}},
        {{3, 2, 4}, 6, {1, 2}},
        {{3, 3}, 6, {0, 1}},                // the same value twice
        {{-1, -2, -3, -4, -5}, -8, {2, 4}}, // negative numbers
    };
    for (Case& c : cases) {
        assert(solution.twoSum(c.nums, c.target) == c.expected);
    }

    cout << "all tests passed\n";
    return 0;
}
