// 121. Best Time to Buy and Sell Stock (Easy)
// https://leetcode.com/problems/best-time-to-buy-and-sell-stock/
// Tags: Array, Dynamic Programming
// Status: local tests pass
// Approach: one pass; keep the lowest price so far (mi) and the best v - mi
// Complexity: O(n) time, O(1) space
// Pitfall: ans must start at 0 (not trading is allowed), and mi needs min, not max
// Build: g++ -std=c++11 -Wall -o build/0121_cpp 0121-best-time-to-buy-and-sell-stock/solution.cpp && ./build/0121_cpp

#include <cassert>
#include <iostream>
#include <vector>
using namespace std;

class Solution{
public:
    int maxProfit(vector<int>& prices){
        int ans=0, mi=prices[0];
        for(int& v:prices){
            ans=max(ans, v-mi);
            mi=min(mi,v);
        }
        return ans;
    }
};

int main(){
    Solution solution;

    struct Case { vector<int> prices; int expected; };
    vector<Case> cases = {
        {{7, 1, 5, 3, 6, 4}, 5},
        {{7, 6, 4, 3, 1}, 0}, // falling prices: don't trade
        {{5}, 0},             // a single day
        {{2, 4, 1}, 2},       // the lowest price comes after the best sale
        {{3, 3, 3}, 0},
    };
    for (Case& c : cases) {
        assert(solution.maxProfit(c.prices) == c.expected);
    }

    cout << "all tests passed\n";
    return 0;
}
