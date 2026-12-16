# Language - Python
# Approach - brute force, build array of length 2n and copy
# Complexity - T: O(N), S: O(N)
# Edge Case - empty array
class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        n=len(nums)
        ans=[0]*(2*n)
        for i in range(n):
            ans[i]=ans[i+n]=nums[i]
        return ans