# Language - python
# Approach - dict
# Complexity - T: O(N), S: O(N)
# Edge Case - duplicate values, and x being target/2
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        d={}
        n=len(nums)
        for i in range(n):
            d[nums[i]]=i
        for i in range(n):
            x=target-nums[i]
            if x in d and d[x]!=i:
                return [i, d[x]]
        