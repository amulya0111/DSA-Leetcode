class Solution(object):
    def longestCommonSubsequence(self, text1, text2):
        """
        :type text1: str
        :type text2: str
        :rtype: int
        """
        n=len(text1)
        m=len(text2)
        # # RECURSION
        # def find(i,j,s1,s2):
        #     if i==-1 or j==-1:
        #         return 0
        #     if s1[i]==s2[j]:
        #         return 1+find(i-1,j-1,s1,s2)
        #     return 0+max(find(i-1,j,s1,s2),find(i,j-1,s1,s2))
        # return find(n-1,m-1,text1,text2)

        # # TABULIZATION :

        # dp=[[0]*(m+1) for i in range(n+1)]
        # for i in range(n-1,-1,-1):
        #     for j in range(m-1,-1,-1):
        #         if text1[i]==text2[j]:
        #             dp[i][j]= 1+dp[i+1][j+1]
        #         else:
        #             dp[i][j]= max(dp[i+1][j],dp[i][j+1])
        # return dp[0][0]

        # # SINGLE ARRAY APPROACH :
        # # treat m as a column like target(okay bachha?)
        # prev=[0]*(m+1)
        # dp=[0]*(m+1)
        # for i in range(n-1,-1,-1):
        #     for j in range(m-1,-1,-1):
        #         if text1[i]==text2[j]:
        #             dp[j]= 1+prev[j+1]
        #         else:
        #             dp[j]= max(prev[j],dp[j+1])
        #     prev=dp[:]
        # return prev[0]
        # # ab jao soo jao :3
        prev=[0]*(m+1)
        dp=[0]*(m+1)
        result=[]
        for i in range(n-1,-1,-1):
            for j in range(m-1,-1,-1):
                if text1[i]==text2[j]:
                    result.append(text1[i])
                    dp[j]= 1+prev[j+1]
                else:
                    dp[j]= max(prev[j],dp[j+1])
            prev=dp[:]
        result=result[::-1]
        print(result)
        return prev[0]