class Solution(object):
    def kthDistinct(self, arr, k):
        """
        :type arr: List[str]
        :type k: int
        :rtype: str
        """
        h={}
        count=0
        for i in arr:
            if i in h:
                h[i]+=1
            else:
                h[i]=1
        for s in arr:
            if h[s] ==1:
                count+=1
                if count==k:
                    return s
        return ""
    
