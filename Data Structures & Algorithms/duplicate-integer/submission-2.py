# Language - python
# Approach - brute, sort and compare with prev
# Complexity - T: O(NlogN) , S:O(N): 
# Edge Case - singleton
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        nums.sort()
        n=len(nums)
        for i in range(n-1):
            if nums[i]==nums[i+1]:
                return True
        return False