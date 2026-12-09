# 1. try the raw `sub`
# 2. use mappings one-by-one
# 3. Otherwise, False

from collections import defaultdict

class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        n, m = len(s), len(sub)
        if m>n:
            return False

        # 1. try the raw `sub`
        if sub in s:
            return True
        
        # 2. use mappings one-by-one
        can_replace = defaultdict(set)
        for old_c, new_c in mappings:
            can_replace[old_c].add(new_c)

        for i in range(n-m+1):
            ok = False
            for j in range(m):
                curr = sub[j]
                target = s[i+j]

                # raw or becoming target through mapping
                if curr != target and target not in can_replace[curr]:
                    break # if one char is unmatched, it will be rejected. (skip `else`）
            else:
                # for ... else ...: represents j= 0 ... m-1 w/o break
                ok = True
            if ok:
                return True
        
        # 3. otherwise
        return False

    def matchReplacement_2(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        n, m = len(s), len(sub)
        if m>n:
            return False

        # 1. try the raw `sub`
        if sub in s:
            return True
        
        # 2. use mappings one-by-one
        can_replace = defaultdict(set)
        for old_c, new_c in mappings:
            can_replace[old_c].add(new_c)

        for i in range(n-m+1):
            ok = True # assuming it's true
            for j in range(m):
                curr = sub[j]
                target = s[i+j]

                # raw or becoming target through mapping
                if curr != target and target not in can_replace[curr]:
                    ok = False
                    break
            if ok:
                return True
        
        # 3. otherwise
        return False

if __name__ == '__main__':
    solution = Solution()

    cases = [
        ("fool3e7bar", "leet", [["e", "3"], ["t", "7"], ["t", "8"]], True), 
        ("fooleetbar", "f00l", [["o", "0"]], False),
        ("Fool33tbaR", "leetd", [["e", "3"], ["t", "7"], ["t", "8"], ["d", "b"], ["p", "b"]], True),
    ]

    for s, sub, mappings, expected in cases:
        got = solution.matchReplacement(s, sub, mappings)
        assert got == expected, f"s: {s}, sub: {sub}, mappings: {mappings} \n got {got}, expected {expected}"

    print("all tests passed")
