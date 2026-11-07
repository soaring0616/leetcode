// 2747. Count Zero request servers (Medium)
// https://leetcode.com/problems/count-zero-request-servers
// Tags: Array, Hash Table, Sliding Window, sorting
// Approach: 
//       Sort queries with original indices and logs by timestamp.
//       Maintain active server frequencies in interval [q-x, q]
//       using a two-pointer sliding window and Coounter.
// Complexity: 
//      Time: O(Q log Q + L log L) #Q: length of queries, L length of logs
//      Space: O(Q+L)
// Build: g++ -std=c++11 -Wall -o 2747_cpp solution.cpp && ./2747_cpp
// -----------------------------------

#include <iostream>
#include <vector>
#include <algorithm>
#include <cassert>

using namespace std;


class Solution{
public:
    vector<int> countServers(int n, vector<vector<int>>& logs, int x, vector<int>& queries){
        int q_len = queries.size();
        int logs_len = logs.size();

        vector<pair<int, int>> sorted_queries(q_len);
        for(int i=0; i<q_len; ++i){
            sorted_queries[i] = {queries[i],i};
        }
        sort(sorted_queries.begin(), sorted_queries.end());

        sort(logs.begin(), logs.end(), [](const vector<int>& a, const vector<int>& b){
            return a[1] < b[1];
        });

        vector<int> ans(q_len);
        vector<int> cnt(n+1, 0); // for # of queries in current window
        int active_servers = 0;
        int j=0, k=0;

        for (const auto& [r, i]: sorted_queries){
            int l = r-x;

            while(k < logs_len && logs[k][1] <= r){
                int server_id = logs[k][0];
                if(cnt[server_id] == 0){
                    active_servers++;
                }
                cnt[server_id]++;
                k++;
            }

            while(j < logs_len && logs[j][1] < l){
                int server_id = logs[j][0];
                cnt[server_id]--;
                if(cnt[server_id] == 0){
                    active_servers--;
                }
                j++;
            }

            ans[i] = n - active_servers;
        }

        return ans;

    }
};

int main(){
    Solution sol;

    // Case 1
    vector<vector<int>> logs1 = {{2, 4}, {2, 1}, {1, 2}, {3, 1}};
    vector<int> queries1 = {3, 4};
    vector<int> res1 = sol.countServers(3, logs1, 2, queries1);
    assert((res1 == vector<int>{0, 1}));

    // Case 2
    vector<vector<int>> logs2 = {{1, 3}, {2, 6}, {1, 5}};
    vector<int> queries2 = {10, 11};
    vector<int> res2 = sol.countServers(3, logs2, 5, queries2);
    assert((res2 == vector<int>{1, 2}));

    cout << "All test cases passed!" << endl;
    return 0;
}