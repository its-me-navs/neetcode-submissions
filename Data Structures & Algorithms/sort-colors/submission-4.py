# Language - python
# Approach - dutch flag
# Complexity - T: O(n), S: O(1)
# Edge Case - single, null, no 0 1 or 2
class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n=len(nums)
        if n<=1:
            return nums
        low=mid=0
        high=n-1
        while mid<=high:
            if nums[mid]==0:
                nums[low], nums[mid]=nums[mid], nums[low]
                low+=1
                mid+=1
            elif nums[mid]==1:
                mid+=1
            else:
                nums[mid], nums[high]=nums[high], nums[mid]
                high-=1