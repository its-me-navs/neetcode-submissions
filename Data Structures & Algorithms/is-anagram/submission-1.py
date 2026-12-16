# Language - python
# Approach - dict comparison
# Complexity - T:O(N) , S:O(N) 
# Edge Case - unequal length, empty false
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        sd, td={},{}
        n=len(s)
        for i in range(n):
            sd[s[i]]=sd.get(s[i], 0)+1
            td[t[i]]=td.get(t[i], 0)+1
        return sd==td