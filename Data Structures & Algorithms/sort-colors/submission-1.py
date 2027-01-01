# Language - python
# Approach - insertion sort
# Complexity - T: O(n^2), S: O(1)
# Edge Case - already sorted, empty, single
class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n=len(nums)
        if n<=1:
            return nums
        for i in range(1, n):
            key=nums[i]
            j=i-1
            while j>=0 and key<nums[j]:
                nums[j+1]=nums[j]
                j-=1
            nums[j+1]=key