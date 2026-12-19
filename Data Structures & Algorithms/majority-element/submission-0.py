# Language - python
# Approach - sort, middle element as it appears more than n/2 times
# Complexity - T: O(Nlog N), S: O(1)
# Edge Case - empty, single
class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        nums.sort()
        return nums[len(nums)//2]
        