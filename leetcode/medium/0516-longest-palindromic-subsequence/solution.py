class Solution(object):
    def longestPalindromeSubseq(self, s):
        """
        :type s: str
        :rtype: int
        """
        p=s[::][::-1]
        n=len(s)
        m=len(p)
        # # recursive
        # def check(i,j,s,p):
        #     if i==-1 or j==-1:
        #         return 0
        #     if s[i]==p[j]:
        #         return 1+check(i-1,j-1,s,p)
        #     return max(check(i-1,j-1,s,p),check(i-1,j,s,p),check(i,j-1,s,p))
        # return check(n-1,m-1,s,p)

        # # tabulated
        # dp=[[0]*(m+1) for i in range(n+1)]
        # for i in range(n-1,-1,-1):
        #     for j in range(m-1,-1,-1):
        #         if s[i]==p[j]:
        #             dp[i][j]=1+dp[i+1][j+1]
        #         else:
        #             dp[i][j]=max(dp[i+1][j+1],dp[i+1][j],dp[i][j+1])
        # return dp[0][0]

        # single array 
        dp=[0]*(n+1)
        prev=[0]*(n+1)
        for i in range(n-1,-1,-1):
            for j in range(m-1,-1,-1):
                if s[i]==p[j]:
                    dp[j]=1+prev[j+1]
                else:
                    dp[j]=max(prev[j+1],prev[j],dp[j+1])
            prev=dp[:]
        return prev[0]