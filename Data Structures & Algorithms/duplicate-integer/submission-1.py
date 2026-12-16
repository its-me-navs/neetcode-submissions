# Language - python
# Approach - set
# Complexity - T: O(N) , S=O(N): 
# Edge Case - empty, single element
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        s=set()
        for num in nums:
            if num in s:
                return True
            else:
                s.add(num)
        return False