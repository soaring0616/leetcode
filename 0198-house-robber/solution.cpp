// 198. House Robber (Medium)
// https://leetcode.com/problems/house-robber/
// Tags: Array, Dynamic Programming
// Status: local tests pass
// Approach: bottom-up DP from the last house; memo[i] = max(nums[i] + memo[i+2], memo[i+1])
// Complexity: O(n) time, O(n) space
// Build: g++ -std=c++11 -Wall -o build/0198_cpp 0198-house-robber/solution.cpp && ./build/0198_cpp

#include <cassert>
#include<iostream>
#include<vector>

using namespace std;

class Solution{
public:
    int rob(vector<int>& nums){
        int n = nums.size();
	vector<int> memo(n+2, 0);
	for (int i=n-1; i>=0; --i){
	    memo[i] = max(nums[i]+memo[i+2], memo[i+1]);
	}

	return memo[0];

    }
};

int main(){
    Solution solution;

    struct Case { vector<int> nums; int expected; };
    vector<Case> cases = {
        {{1, 2, 3, 1}, 4},
        {{2, 7, 9, 3, 1}, 12},
        {{5}, 5},          // a single house
        {{2, 1, 1, 2}, 4}, // best is the first and the last, skipping two in a row
        {{0, 0}, 0},
    };
    for (Case& c : cases) {
        assert(solution.rob(c.nums) == c.expected);
    }

    cout << "all tests passed\n";
    return 0;
}
