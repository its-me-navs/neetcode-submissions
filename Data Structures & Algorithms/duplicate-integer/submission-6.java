// Language - java
// Approach - HashSet
// Complexity - T: O(N) , S: O(N) 
// Edge Case - empty, single returns False
class Solution {
    public boolean hasDuplicate(int[] nums) {
        java.util.HashSet<Integer> s=new java.util.HashSet<>();
        for(int num:nums)
            if (!s.add(num))
                return true;
        return false;
    }
}