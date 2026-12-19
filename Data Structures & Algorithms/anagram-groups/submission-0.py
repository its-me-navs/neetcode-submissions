# Language - python
# Approach - dict, frequency-count
# Complexity - T: O(N*log K), S: O(N*K)
# Edge Case - empty, duplicate
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d={}
        for s in strs:
            f={}
            for c in s:
                f[c]=f.get(c,0)+1
            key=tuple(sorted(f.items()))
            if key not in d:
                d[key]=[]
            d[key].append(s)
        return list(d.values())