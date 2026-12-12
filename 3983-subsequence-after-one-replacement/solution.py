# 3983. Subsequence After One Replacement (Medium)
# https://leetcode.com/problems/subsequence-after-one-replacement
# Tags: Two Pointers, 
# Status: local tests pass
# Approach: 
#      method 1: regex, stemming from online (losing src)
#      method 2: prefix + suffix greedy matching
#      method 3: O(1): As you iterate through each character of `t`, maintain two pointers:
#                       `f`: The current position in `s` that can be matched without having used the replacement opportunity.
#                       `g`: The current position in `s` that can be matched if the replacement opportunity has been used (or is used now).
# Complexity:
# Run: python3 3983-subsequence-after-one-replacement/solution.py




class Solution:
    def canMakeSubsequence_method1(self, s: str, t: str) -> bool:
        f = g= 0
        n = len(s)
        for ch in t:
            if g < n:
                if s[g] == ch or(f==g and f<n):
                    g += 1
            if f < n and s[f] == ch:
                f += 1
        return g == n

    def canMakeSubsequence_method2(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)

        # Hint1: if s.length>t.length: return false
        if n>m:
            return False

        # Hint2: First check whether `s` is already a subsequence of `t`
        idx_s = 0
        for ch in t:
            if idx_s < n and s[idx_s] == ch:
                idx_s +=1
        if idx_s == n:
            return True

        # Hint3: For each index `i` in `s`, compute the earliest position in `t`
        #        after matching `s[0..i-1]`, and the latest position in `t` before
        #        matching s[i+1 .. s.length-1]

        # earliest[i]: earliest index in `t` after matching  s[0..i-1]
        #              assume `m` is unreachable
        earliest = [m] *n
        j =0
        for i in range(n):
            earliest[i] = j
            while j < m and t[j] != s[i]:
                j+=1
            if j <m:
                j+=1
            else:
                j=m

        # latest[i]: latest index in `t` after matching  s[i+1..n-1]
        #            assume -1 is unreachable
        latest = [-1]*n
        j = m - 1
        for i in range(n-1, -1, -1):
            latest[i] = j
            while j>=0 and t[j] != s[i]:
                j-=1
            if j>=0:
                j-=1
            else:
                j = -1

        # Hint4: Try each index `i` of `s` as the character to replace
        #        The characters before `i` and after `i` must still be matchable in order
        #        inside `t`, with at least one unused position between them for the replaced
        #        character.

        for i in range(n):
            left_pos = earliest[i]
            right_pos = latest[i]
            if left_pos <= right_pos:
                return True
        return False

    def canMakeSubsequence_method3(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False
        if n==0:
            return True

        suff = [0] * (m+1)
        j = n-1
        for i in range(m-1, -1, -1):
            if j>=0 and t[i] == s[j]:
                j -= 1
            suff[i] = n-1-j

        if suff[0] ==n:
            return True


        left = 0 
        for i in range(m):
            if left + 1 + suff[i+1]>=n:
                return True

            if left < n and t[i] == s[left]:
                left += 1
        return False

if __name__ == '__main__':
    solution = Solution()

    cases = [
        ("cat", "chat", True),
        ("plane", "apple", False),
    ]
    for s, t,  expected in cases:
        got1 = solution.canMakeSubsequence_method1(s, t)
        got2 = solution.canMakeSubsequence_method2(s, t)
        got3 = solution.canMakeSubsequence_method3(s, t)
        assert got1 == expected, f"s={s}, t={t}: got {got1}, expected {expected}"
        assert got2 == expected, f"s={s}, t={t}: got {got2}, expected {expected}"
        assert got3 == expected, f"s={s}, t={t}: got {got3}, expected {expected}"

    print("all tests passed")
