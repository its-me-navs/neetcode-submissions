# Language - python
# Approach - dict
# Complexity - T: O(N), S: O(N)
# Edge Case - duplicate values, and x being target/2
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        d={}
        for i, num in enumerate(nums):
            d[num]=i
        for i, num in enumerate(nums):
            x=target-nums[i]
            if x in d and i!=d[x]:
                return [i, d[x]]