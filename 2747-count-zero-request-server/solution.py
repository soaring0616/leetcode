# 2747. Count Zero request servers (Medium)
# https://leetcode.com/problems/count-zero-request-servers
# Tags: Array, Hash Table, Sliding Window, sorting
# Approach: 
#       Sort queries with original indices and logs by timestamp.
#       Maintain active server frequencies in interval [q-x, q]
#       using a two-pointer sliding window and Coounter.
# Complexity: 
#       Time: O(Q log Q + L log L) #Q: length of queries, L length of logs
#       Space: O(Q+L)
# Run: python3.10 solution.py
# -----------------------------------

from typing import List
from collections import Counter
from itertools import count

class Solution_1:
    def countServers(self, n: int, logs: List[List[int]], x: int, queries: List[int]) -> List[int]:
        sorted_logs = sorted(logs, key=lambda x: x[1])
        ans = [0] * len(queries)
        cnt = Counter()
        j = k = 0
        for r, i in sorted(zip(queries, count())):
            l = r - x
            while k <len(sorted_logs) and sorted_logs[k][1] <=r:
                cnt[sorted_logs[k][0]] += 1
                k += 1
            while j <len(sorted_logs) and sorted_logs[j][1] <l:
                cnt[sorted_logs[j][0]] -= 1
                if cnt[sorted_logs[j][0]] ==0:
                    cnt.pop(sorted_logs[j][0])
                j +=1
            ans[i] = n -len(cnt)
        return ans


class Solution_2:
    from collections import defaultdict
    def countServers(self, n: int, logs: List[List[int]], x: int, queries: List[int]) -> List[int]:
        order = sorted(range(len(queries)), key=lambda k: queries[k])
        sorted_logs = sorted(logs, key=lambda x: x[1])

        cnt = defaultdict(int) # server_id
        distinct = 0
        i = j = 0
        res = [0] * len(queries)

        for k in order:
            q = queries[k]

            # expanding the right bound: include logs with time <=q in the window
            while j < len(sorted_logs) and sorted_logs[j][1] <= q:
                server_id = sorted_logs[j][0]
                if cnt[server_id] == 0:
                    distinct +=1
                cnt[server_id] += 1
                j += 1
            
            # Shrink left bound: Move logs with time<q-x out of the window
            while i<j and sorted_logs[i][1] < q-x:
                server_id = sorted_logs[i][0]
                cnt[server_id] -= 1
                if cnt[server_id] ==0:
                    distinct -=1
                i+=1
            
            res[k] = n -distinct
        return res

if __name__ == '__main__':
    solution = Solution_1()
    #solution = Solution_2()
    cases = [
        (3, [[2, 4], [2, 1], [1, 2], [3, 1]], 2, [3, 4], [0, 1]),
        (3, [[1, 3], [2, 6], [1, 5]], 5, [10, 11], [1, 2]),
    ]

    for n, logs, x, queries, expected in cases:
        result = solution.countServers(n, logs, x, queries)
        assert result == expected, f"Expected {expected}, got {result}"
        print(f"n={n}, x={x}, queries={queries} -> Output: {result}")