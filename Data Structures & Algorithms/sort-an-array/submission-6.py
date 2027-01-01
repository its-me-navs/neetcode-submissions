# Language - python
# Approach - heap sort, took help
# Complexity - T: O(nlogn), S: O(1)
# Edge Case - empty, single element, duplicate
class Solution:
    def siftDown(self, nums, n, root):
        while True:
            largest=root
            left=2*root+1
            right=2*root+2
            
            if left<n and nums[left]>nums[largest]:
                largest=left
            if right<n and nums[right]>nums[largest]:
                largest=right
            
            if largest==root:
                break
            
            nums[root], nums[largest]=nums[largest], nums[root]
            root=largest

    def sortArray(self, nums: List[int]) -> List[int]:
        n=len(nums)
        if n<=1:
            return nums

        for i in range(n//2-1,-1,-1):
            self.siftDown(nums, n, i)

        for end in range(n-1, 0, -1):
            nums[0], nums[end] = nums[end], nums[0]
            self.siftDown(nums, end, 0)
        
        return nums