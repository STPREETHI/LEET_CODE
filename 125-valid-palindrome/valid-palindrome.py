class Solution(object):
    def isPalindrome(self, s):
        """
        :type s: str
        :rtype: bool
        """
        if s==" ":
            return True
        else:
            s2=""
            s1=""
            s1="".join(ch.lower() for ch in s if ch.isalnum())
            s2=s1[::-1]
            s2[::-1]
            print(s1,s2)
            return s1==s2