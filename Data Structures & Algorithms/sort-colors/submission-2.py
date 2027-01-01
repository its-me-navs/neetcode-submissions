# Language - python
# Approach - dictionary
# Complexity - T: O(n), S: O(1)
# Edge Case - single, missing 0 1 or 2, sorted
class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        d={}
        for num in nums:
            d[num]=d.get(num, 0)+1
        j=0
        for i in range(3):
            while d.get(i,0)>0:
                nums[j]=i
                j+=1
                d[i]-=1