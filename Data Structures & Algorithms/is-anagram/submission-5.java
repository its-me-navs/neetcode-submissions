// Language - java
// Approach - sort
// Complexity - T: O(NlogN+ MlogM), S: O(m+n)
// Edge Case - unequal length false
class Solution {
    public boolean isAnagram(String s, String t) {
        if (s.length()!=t.length())
            return false;
        char[] sA=s.toCharArray();
        java.util.Arrays.sort(sA);
        char[] tA=t.toCharArray();
        java.util.Arrays.sort(tA);
        int n=s.length();
        for (int i=0;i<n;i++)
            if (sA[i]!=tA[i])
                return false;
        return true;
    }
}
