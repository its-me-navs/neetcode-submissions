# Language - python
# Approach - dict, frequency-count
# Complexity - T: O(N*Klog K), S: O(N*K)
# Edge Case - empty, duplicate
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d={}
        for s in strs:
            key=tuple(sorted(s))
            if key not in d:
                d[key]=[]
            d[key].append(s)
        return list(d.values())