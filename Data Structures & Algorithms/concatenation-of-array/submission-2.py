# Language - Python
# Approach - brute force, appending twice
# Complexity - T: O(N), S: O(N)
# Edge Case - empty array
class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        ans=[]
        for num in nums:
            ans.append(num)
        for num in nums:
            ans.append(num)
        return ans