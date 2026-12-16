// Language - java
// Approach - sort
// Complexity - T: O(NlogN+ MlogM), S: O(m+n)
// Edge Case - unequal length false
class Solution {
    public boolean isAnagram(String s, String t) {
        if (s.length()!=t.length())
            return false;
        char[] sA=s.toCharArray();
        char[] tA=t.toCharArray();

        Arrays.sort(sA);
        Arrays.sort(tA);

        return Arrays.equals(sA,tA);
    }
}
