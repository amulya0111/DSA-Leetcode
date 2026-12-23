class Solution(object):
    def appealSum(self, s):
        n=len(s)
        last=[-1]*26
        ans=0
        curr=0

        for i in range(n):
            ind=ord(s[i])-ord('a')
            curr+=i-last[ind]
            ans+=curr
            last[ind]=i

        return ans