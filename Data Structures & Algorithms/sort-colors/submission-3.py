# Language - python
# Approach - counting sort 
# Complexity - T: O(n), S: O(1)
# Edge Case - single, no 0 1 or 2
class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        arr=[0,0,0]
        for num in nums:
            arr[num]+=1
        n=len(nums)
        j=0
        for i in range(n):
            while arr[j]==0:
                j+=1
            nums[i]=j   
            arr[j]-=1     