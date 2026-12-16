# Language - python
# Approach - sort and compare
# Complexity - T:O(nlogn +mlog m) , S:O(m+n) 
# Edge Case - unequal length, empty false
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        return sorted(s)==sorted(t)