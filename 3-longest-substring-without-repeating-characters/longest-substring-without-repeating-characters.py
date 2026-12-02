class Solution(object):
    def lengthOfLongestSubstring(self, s):
        longest = 0
        l=0
        window=set()
        for r in range(len(s)):
            while s[r] in window:
                window.remove(s[l])
                l+=1
            window.add(s[r])
            longest=max(longest,r-l+1)
        return longest
        