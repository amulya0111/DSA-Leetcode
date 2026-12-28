class Solution(object):
    def minInsertions(self, s):
        """
        :type s: str
        :rtype: int
        """
        p=s[::][::-1]
        # def sp(i,j,s,p):
        #     if i==-1 or j==-1:
        #         return 0
        #     if s[i]==p[j]:
        #         return sp(i-1,j-1,s,p)
        #     return 1+sp(i-1,j-1,s,p)
        n=len(s)
        # return sp(n-1,n-1,s,p)

        # # recursive
        # def lcs(i,j,s,p):
        #     if i==-1 or j==-1:
        #         return 0
        #     if s[i]==p[j]:
        #         return 1+lcs(i-1,j-1,s,p)
        #     return max(lcs(i-1,j,s,p),lcs(i,j-1,s,p))
        # return n-lcs(n-1,n-1,s,p)

        # # tabulate
        # dp=[[0]*(n+1) for i in range(n+1)]
        # for i in range(n-1,-1,-1):
        #     for j in range(n-1,-1,-1):
        #         if s[i]==p[j]:
        #             dp[i][j]=1+dp[i+1][j+1]
        #         else:
        #             dp[i][j]=max(dp[i+1][j],dp[i][j+1])
        # return n-dp[0][0]

        # singleeeeeeeeeee arrrrrayyyyyyyyyy wooooohoooooooo
        dp=[0]*(n+1)
        prev=[0]*(n+1)

        for i in range(n-1,-1,-1):
            for j in range(n-1,-1,-1):
                if s[i]==p[j]:
                    dp[j]=1+prev[j+1]
                else:
                    dp[j]=max(prev[j],dp[j+1])
            prev=dp[:]
        return n-prev[0]