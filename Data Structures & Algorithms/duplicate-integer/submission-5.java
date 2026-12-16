// Language - java
// Approach - sort() and compare
// Complexity - T: O(NlogN) , S: O(logN) (coz of dual-pivot quicksort)
// Edge Case - empty, single returns False
class Solution {
    public boolean hasDuplicate(int[] nums) {
        int n=nums.length;
        java.util.Arrays.sort(nums);
        for(int i=0;i<n-1;i++)
            if (nums[i]==nums[i+1])
                return true;
        return false;
    }
}