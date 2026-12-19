// Language - java
// Approach - dict
// Complexity - T: O(N), S: O(N)
// Edge Case - duplicate, x being result/2
class Solution {
    public int[] twoSum(int[] nums, int target) {
        java.util.HashMap<Integer, Integer> h=new HashMap<>();
        int n=nums.length;
        for(int i=0;i<n;i++)
        {
            int x=target-nums[i];
            if (h.containsKey(x) && h.get(x)!=i)
                return new int[]{h.get(x),i};
            h.put(nums[i], i);
        }
        return null;
    }
}
