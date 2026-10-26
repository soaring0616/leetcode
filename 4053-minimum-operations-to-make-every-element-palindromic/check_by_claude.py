# 4053 checker written by Claude in an earlier session. It used to sit at the bottom of
# attempt1.py, where its second `class Solution` replaced the attempt.
#   brute(x):   the fewest +-2 steps from x to a positive palindrome, trying k = 0, 1, 2, ...
#   min_ops(x): the same answer from palindrome candidates near x
#               (mirrored left half, d0...0d and d9...9d)
#   user(x):    a rough copy of attempt1's per-number logic; as written it only works for x < 100
# Fixed when it moved here: brute never increased k, so it looped forever; min_ops kept only
# odd palindromes, which is wrong for even x (it gave 0 for 10 instead of 1).
# Run: python3 4053-minimum-operations-to-make-every-element-palindromic/check_by_claude.py

import random, time
def is_pal(v): s=str(v); return s==s[::-1]

def brute(x):
    k=0
    while True:
        if x-2*k > 0 and is_pal(x-2*k): return k
        if is_pal(x+2*k): return k
        k += 1

def user(x):
    if x < 10:return 0
    if x < 100:
        if x %2 ==0:
            if 10 <= x <= 15: return (x-8)/2
            elif 16 <= x <=23: return abs(x-22)/2
            else:
                t = x/10; return min(abs(x-t*11), abs(x-(t+1)*11))/2
        else:
            t=x/10; return min(abs(x-t*11), abs(x-(t-1)*11))/2
    s = str(x); l, r = len(s)-1; diff=[]
    while l>r:
        diff.append(abs(int(s[l])) - int(s[r])); l-=1; r+=1
    return sum(d*10**i/2 for i, d in enumerate(diff))

def min_ops(x: int) -> int:
    s = str(x); L=len(s); t = x&1
    h = (L+1) //2
    p = int(s[:h])
    cands = []

    # 1. same length, same prefic --> mirror(p-1), mirror(p), mirror(p+1)

    for q in (p-1, p, p+1):
        qs = str(q)
        if len(qs) == h and q>0:
            cands.append(int(qs+qs[:L//2][::-1]))

    # 2. L-1, L, L+1; first-d has the same parity with x; 
    #    d0..0d & d9..9d

    for length in (L-1, L, L+1):
        if length < 1: continue

        for d in range(1+(1-t), 10, 2):
            ds = str(d)
            if length == 1:
                cands.append(d)
            else:
                mid = length - 2
                cands.append(int(ds+'0'*mid+ds))
                cands.append(int(ds+'9'*mid+ds))
    return min( abs(x-c) for c in cands if c>0 and (c&1) == t)//2


class Solution:
    def minOperations(self, nums):
        return sum(map(min_ops, nums))


if __name__ == '__main__':
    print("[65] test", user(65), "Correct", min_ops(65), "Brute-force", brute(65))

    for x in range(1, 5000):
        assert min_ops(x) == brute(x), f"{x}: min_ops {min_ops(x)}, brute {brute(x)}"
    print("min_ops matches the brute force for 1..4999")
