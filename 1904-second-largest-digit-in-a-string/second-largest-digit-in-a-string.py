class Solution(object):
    def secondHighest(self, s):
        """
        :type s: str
        :rtype: int
        """
        num=["1","2",'3','4','5','6','7','8','9','0']
        res=set()
        for i in s:
            if i in num:
                res.add(int(i))
        o=sorted(list(res))
        print(o)
        if o==[]:
            return -1
        for i in o:
            if len(o)==1 or len(o)==0 :
                return -1
            else:
                return o[-2]
            
                
                