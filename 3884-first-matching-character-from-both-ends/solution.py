# 3884. First Matching Character From Both Ends (Easy)
# https://leetcode.com/problems/first-matching-character-from-both-ends
# Tags:Two Pointers, String
# Approach: 
#       Two pointers to judge the corresponding value if matches or not 
# Complexity: 
#       Time: O(n)
#       Space: O(1)
# Run: python3 solution.py
# -----------------------------------

class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        n=len(s)
        i=0
        j=n-1

        while i <= j:
            if s[i]==s[j]:
                return i
            i+=1 
            j-=1 
        return -1
