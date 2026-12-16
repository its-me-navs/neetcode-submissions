# Language - python
# Approach - set
# Complexity - T: O(N) , S:O(N): 
# Edge Case - empty, singleton return false
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        return len(nums)!=len(set(nums))