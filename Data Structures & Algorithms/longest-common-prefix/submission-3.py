# Language - python
# Approach - brute, 2 for loops, checking each letter of shortest word with others
# Complexity - T: O(M*N), S: O(M)
# Edge Case - all strings are diff, empty
class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        n=len(strs)
        if n==0:
            return ""
        shortest_len=len(min(strs, key=len))
        shortest=min(strs, key=len)
        ans=""
        for i in range(shortest_len):
            for s in strs:
                if shortest[i]!=s[i]:
                    return ans
            ans+=shortest[i]
        return ans