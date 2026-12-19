// Language - java
// Approach - 
// Complexity - T: O(), S: O()
// Edge Case - 
class Solution {
    public String longestCommonPrefix(String[] strs) {
        int n=strs.length;
        if (n==0)
            return "";
        String shortest="";
        int sl=Integer.MAX_VALUE;
        for(int i=0;i<n;i++)
        {
            int l=strs[i].length();
            if (l<sl)
            {
                shortest=strs[i];
                sl=l;
            }
        }
        String ans="";
        for(int i=0;i<sl;i++)
        {
            for (String s:strs)
            {
                if (s.charAt(i)!=shortest.charAt(i))
                    return ans;
            }
            ans+=shortest.charAt(i);
        }
        return ans;
    }
}