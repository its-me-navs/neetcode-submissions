# Language - python
# Approach - dict, middle element as it appears more than n/2 times
# Complexity - T: O(N), S: O(N)
# Edge Case - empty, single
class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        d={}
        half=len(nums)//2
        for num in nums:
            d[num]=d.get(num, 0)+1
            if d[num]>half:
                return num