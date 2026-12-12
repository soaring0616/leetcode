# 1882. Process Tasks Using Servers (Medium)
# https://leetcode.com/problems/process-tasks-using-servers/
# Tags: Array, Heap(priority-queue)
# Approach: 
#       An idel heap stores (`weight`, `index`); a busy heap stores (`free time`, `weight`, `index`)
#       At task `j` mode finished servers back, or if none are idle take the earliest busy
#       server and chain the new task onto it.
#       A chained free time is a sum of task lengths and reaches `4 x 10^10`
# Complexity: 
#       Time: O((n+m)log n)) #n: the number of servers; m: the number of tasks
#       Space: O(n)
# Run: python3 solution.py
# -----------------------------------

from heapq import heapify, heappop, heappush
from typing import List

class Solution:
    def assignTasks(self, servers: List[int], tasks: List[int]) -> List[int]:
        idle = [(x, i) for i, x in enumerate(servers)]
        heapify(idle)
        busy = []
        ans = []

        for j, t in enumerate(tasks):
            while busy and busy[0][0] <= j:
                _, s, i = heappop(busy)
                heappush(idle, (s,i))
            
            if idle:
                s, i = heappop(idle)
                heappush(busy, (j + t, s, i))
            else:
                w, s, i = heappop(busy)
                heappush(busy, (w+t, s, i))
            ans.append(i)
        return ans


if __name__ == '__main__':
    solution = Solution()

    cases = [
        ([3, 3, 2], [1, 2, 3, 2, 1, 2], [2, 2, 0, 2, 1, 2]),
        ([5, 1, 4, 3, 2], [2, 1, 2, 4, 5, 2, 1], [1,4,1,4,1,3,2]),
    ]

    for servers, tasks, expected in cases:
        result = solution.assignTasks(servers, tasks)
        assert result == expected, f"Expected {expected}, got {result}"
        print(f"servers={servers}, tasks={tasks} -> Output: {result}")