# Language - python
# Approach - merge sort
# Complexity - T: O(nlogn), S: O(n)
# Edge Case - duplicates, empty, odd length
class Solution:
    def merged(self, left:List[int], right:List[int]):
        i=j=0
        ans=[]
        n=len(left)
        m=len(right)
        while i<n and j<m:
            if left[i]<=right[j]:
                ans.append(left[i])
                i+=1
            else:
                ans.append(right[j])   
                j+=1 
        while i<n:
            ans.append(left[i])
            i+=1
        while j<m:
            ans.append(right[j])   
            j+=1 
        return ans

    def sortArray(self, nums: List[int]) -> List[int]:
        n=len(nums)
        if n==1:
            return nums
        mid=n//2
        left=self.sortArray(nums[:mid])
        right=self.sortArray(nums[mid:])
        return self.merged(left,right)