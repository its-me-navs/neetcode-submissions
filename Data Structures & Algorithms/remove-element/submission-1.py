# Language - python
# Approach - two pointer
# Complexity - T: O(N), S: O(1)
# Edge Case - empty, 
class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        i=k=0
        n=len(nums)
        for i in range(n):
            if nums[i]==val:
                continue
            nums[k]=nums[i]
            k+=1
        return k