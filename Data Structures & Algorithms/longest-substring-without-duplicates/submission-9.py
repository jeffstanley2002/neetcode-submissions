class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        l=0
        long=0
        sub=set()

        for r in range(len(s)):
            while s[r] in sub:
                sub.remove(s[l])
                l+=1
            sub.add(s[r])
            long = max(long,r-l+1)
        return long
