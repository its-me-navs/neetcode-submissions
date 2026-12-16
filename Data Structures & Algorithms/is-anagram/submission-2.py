# Language - python
# Approach - sort and compare
# Complexity - T:O(N) , S:O(N) 
# Edge Case - unequal length, empty false
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        return sorted(s)==sorted(t)