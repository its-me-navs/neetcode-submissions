// Language - java
// Approach - brute force/optimal, build array of length 2n and copy
// Complexity - T: O(N), S: O(N)
// Edge Case - empty array
class Solution {
    public int[] getConcatenation(int[] nums) {
        int n=nums.length;
        int[] ans=new int[2*n];
        for(int i=0;i<n;i++)
            ans[i]=ans[i+n]=nums[i];
        return ans;
    }
}