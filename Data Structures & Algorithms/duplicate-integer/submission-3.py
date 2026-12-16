# Language - python
# Approach - dict
# Complexity - T: O(N) , S:O(N): 
# Edge Case - empty, singleton return false
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        d={}
        for num in nums:
            if num in d:
                return True
            else:
                d[num]=1
        return False